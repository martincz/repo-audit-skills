from __future__ import annotations

import importlib.util
import json
import pathlib
import re
import sys
import unittest
import urllib.parse

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
VG_PATH = REPO_ROOT / "skills" / "repo-audit" / "scripts" / "verify_governance.py"


def _load_vg():
    spec = importlib.util.spec_from_file_location("verify_governance", VG_PATH)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


vg = _load_vg()

SKILL_BUDGETS = {
    "repo-audit": {"max_lines": 250, "max_chars": 9500, "subcommands": 12, "refs": 12},
    "copy-review": {"max_lines": 250, "max_chars": 8500, "subcommands": 4, "refs": 5},
}
TAG_LINE_RE = re.compile(r"^[ \t]*<(?P<close>/)?(?P<tag>permission_gate|execution_protocol|output_contract|completion_criteria)>[ \t]*$")
SUBCMD_CELL_RE = re.compile(r"^\|\s*`([a-z]+(?:-[a-z]+)*)`\s*\|", re.MULTILINE)


class SkillContractsTests(unittest.TestCase):
    def test_repo_governance_clean_and_licenses_synced(self) -> None:
        rep = vg.run_validation(REPO_ROOT)
        self.assertTrue(rep["ok"], rep)
        self.assertEqual(rep["error_count"], 0)
        self.assertEqual(rep["warning_count"], 0)
        self.assertEqual(len(rep["checked_skills"]), 2)
        self.assertEqual(len(rep["checked_sidecars"]), 2)

        root_license = (REPO_ROOT / "LICENSE").read_bytes()
        for pkg in SKILL_BUDGETS:
            self.assertEqual((REPO_ROOT / "skills" / pkg / "LICENSE").read_bytes(), root_license)

    def test_entry_budgets_sidecar_completeness_tags_and_closure(self) -> None:
        for pkg, spec in SKILL_BUDGETS.items():
            pkg_dir = (REPO_ROOT / "skills" / pkg).resolve()
            skill_md = pkg_dir / "SKILL.md"
            text = skill_md.read_text(encoding="utf-8")
            lines = text.splitlines()
            self.assertLessEqual(len(lines), spec["max_lines"], pkg)
            self.assertLessEqual(len(text), spec["max_chars"], pkg)
            self.assertLessEqual(sum(1 for ln in lines if len(ln) > 220), 2, pkg)
            self.assertEqual(sum(1 for ln in lines if len(ln) >= 300), 0, pkg)

            # Strict meta-repo sidecar requirement (all 4 fields mandatory here)
            sc_data = vg.parse_yaml_mapping(
                (pkg_dir / "agents" / "openai.yaml").read_text(encoding="utf-8").splitlines(),
                base_line_no=1,
                allow_doc_markers=True,
            )
            iface, policy = sc_data.get("interface"), sc_data.get("policy")
            self.assertIsInstance(iface, dict, pkg)
            self.assertIsInstance(policy, dict, pkg)
            self.assertTrue(isinstance(iface.get("display_name"), str) and iface["display_name"].strip())
            sdesc = iface.get("short_description")
            self.assertTrue(isinstance(sdesc, str) and 25 <= len(sdesc.strip()) <= 64, pkg)
            prompt = iface.get("default_prompt")
            self.assertTrue(isinstance(prompt, str) and re.search(rf"\${re.escape(pkg)}(?![A-Za-z0-9_-])", prompt))
            self.assertIsInstance(policy.get("allow_implicit_invocation"), bool, pkg)

            # Exact 1-hop reference discovery & package closure
            actual_refs = {p.resolve() for p in (pkg_dir / "references").glob("*.md")}
            self.assertEqual(len(actual_refs), spec["refs"], pkg)
            linked_refs: set[pathlib.Path] = set()

            for md_file in [skill_md, *sorted(actual_refs)]:
                md_text = md_file.read_text(encoding="utf-8")
                self.assertEqual(sum(1 for ln in md_text.splitlines() if len(ln) >= 300), 0, md_file)
                stripped = vg._strip_fenced_code_blocks(md_text)
                expected_tags = (
                    ["permission_gate", "execution_protocol", "output_contract", "completion_criteria"]
                    if md_file == skill_md
                    else ["permission_gate", "output_contract", "completion_criteria"]
                )
                events = [
                    (bool(m.group("close")), m.group("tag"), idx)
                    for idx, ln in enumerate(stripped.splitlines(), 1)
                    if (m := TAG_LINE_RE.match(ln))
                ]
                expected_events = [item for t in expected_tags for item in ((False, t), (True, t))]
                self.assertEqual([(c, t) for c, t, _ in events], expected_events, f"{md_file}: {events}")
                for i in range(0, len(events), 2):
                    body = "\n".join(stripped.splitlines()[events[i][2] : events[i + 1][2] - 1]).strip()
                    self.assertTrue(body, f"{md_file}: empty <{events[i][1]}>")

                clean_links = vg._extract_markdown_links(vg._strip_inline_code_spans(stripped))
                for raw in clean_links:
                    target = raw.split("#", 1)[0].strip()
                    if not target or any(target.lower().startswith(s) for s in vg.EXTERNAL_SCHEMES):
                        continue
                    resolved = (md_file.parent / urllib.parse.unquote(target)).resolve()
                    self.assertTrue(vg._is_within(resolved, pkg_dir), f"{md_file} escapes package: {raw}")
                    if md_file == skill_md and resolved.parent == pkg_dir / "references":
                        linked_refs.add(resolved)
                self.assertNotIn("../../AGENTS.md", md_text)
                self.assertNotIn("../../README.md", md_text)

            self.assertEqual(linked_refs, actual_refs, pkg)
            self.assertEqual(len(SUBCMD_CELL_RE.findall(stripped_skill := vg._strip_fenced_code_blocks(text))), spec["subcommands"])
            _ = stripped_skill

    def test_readme_multilingual_parity_and_eval_dataset(self) -> None:
        readmes = [REPO_ROOT / "README.md", *sorted((REPO_ROOT / "i18n").glob("README.*.md"))]
        self.assertEqual(len(readmes), 6)
        expected_skill_targets = {
            str(p.relative_to(REPO_ROOT))
            for p in [*(REPO_ROOT / "skills").rglob("*.md"), *(REPO_ROOT / "skills").rglob("*.py")]
        }
        baseline_cmds: list[str] | None = None
        for rm in readmes:
            clean = vg._strip_fenced_code_blocks(rm.read_text(encoding="utf-8"))
            cmds = SUBCMD_CELL_RE.findall(clean)
            if baseline_cmds is None:
                baseline_cmds = cmds
                self.assertEqual(len(cmds), 16)
            else:
                self.assertEqual(cmds, baseline_cmds, rm.name)
            targets = set()
            for raw in vg._extract_markdown_links(vg._strip_inline_code_spans(clean)):
                t = raw.split("#", 1)[0].strip()
                if not t or any(t.lower().startswith(s) for s in vg.EXTERNAL_SCHEMES):
                    continue
                rel = (rm.parent / urllib.parse.unquote(t)).resolve().relative_to(REPO_ROOT)
                if str(rel).startswith("skills/"):
                    targets.add(str(rel))
            self.assertEqual(targets, expected_skill_targets, rm.name)

        evals = json.loads((REPO_ROOT / "tests" / "evals.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(evals), 12)
        seen_ids: set[str] = set()
        for case in evals:
            cid = case["id"]
            self.assertNotIn(cid, seen_ids)
            seen_ids.add(cid)
            self.assertIn(case["expected_skill"], {"repo-audit", "copy-review", "none"})
            self.assertIn(case["expected_mode"], {"Mode R", "Mode W-Doc", "Menu", "none"})
            self.assertTrue(case["prompt"].strip() and case["must_observe"] and case["must_not_do"])
            for ref in case["allowed_references"]:
                self.assertTrue((REPO_ROOT / ref).is_file(), f"{cid}: missing {ref}")


if __name__ == "__main__":
    unittest.main()
