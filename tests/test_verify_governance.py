from __future__ import annotations

import importlib.util
import pathlib
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / "skills" / "repo-audit" / "scripts" / "verify_governance.py"


def _load_module():
    spec = importlib.util.spec_from_file_location("verify_governance", SCRIPT_PATH)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


vg = _load_module()

VALID_SKILL = "---\nname: demo\ndescription: Demo skill description.\n---\n# Demo\nSee [ref](references/a.md).\n"


class VerifyGovernanceTests(unittest.TestCase):
    def _make_repo(self, files: dict[str, str]) -> tempfile.TemporaryDirectory[str]:
        tmp = tempfile.TemporaryDirectory()
        root = pathlib.Path(tmp.name)
        for rel, content in files.items():
            target = root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
        return tmp

    def test_frontmatter_and_sidecar_diagnostics(self) -> None:
        cases = [
            (
                "valid_minimal",
                {"skills/demo/SKILL.md": VALID_SKILL, "skills/demo/references/a.md": "# A\n"},
                0,
                0,
                "",
            ),
            (
                "duplicate_yaml_key",
                {"skills/demo/SKILL.md": "---\nname: demo\nname: demo\ndescription: x\n---\n"},
                1,
                0,
                "Duplicate mapping key",
            ),
            (
                "name_dir_mismatch",
                {"skills/demo/SKILL.md": "---\nname: other\ndescription: x\n---\n"},
                1,
                0,
                "does not match parent directory",
            ),
            (
                "nonstandard_key_warning",
                {"skills/demo/SKILL.md": "---\nname: demo\ndescription: x\ncustom_key: 1\n---\n"},
                0,
                1,
                "Non-standard frontmatter keys",
            ),
            (
                "sidecar_bad_types_and_quoted_bool",
                {
                    "skills/demo/SKILL.md": "---\nname: demo\ndescription: x\n---\n",
                    "skills/demo/agents/openai.yaml": (
                        "interface:\n  display_name: true\npolicy:\n  allow_implicit_invocation: \"true\"\n"
                    ),
                },
                2,
                0,
                "allow_implicit_invocation must be an unquoted YAML boolean",
            ),
            (
                "sidecar_empty_display_and_prefix_token_collision",
                {
                    "skills/demo/SKILL.md": "---\nname: demo\ndescription: x\n---\n",
                    "skills/demo/agents/openai.yaml": (
                        "interface:\n"
                        "  display_name: \"   \"\n"
                        "  short_description: \"Too short\"\n"
                        "  default_prompt: \"Use $demo-extra to run.\"\n"
                    ),
                },
                0,
                3,
                "omits explicit '$demo'",
            ),
        ]
        for label, files, exp_err, exp_warn, needle in cases:
            with self.subTest(label=label), self._make_repo(files) as d:
                rep = vg.run_validation(pathlib.Path(d))
                self.assertEqual(rep["error_count"], exp_err, rep)
                self.assertEqual(rep["warning_count"], exp_warn, rep)
                if needle:
                    joined = "\n".join(rep["errors"] + rep["warnings"])
                    self.assertIn(needle, joined)

    def test_markdown_links_fences_one_hop_and_design_json(self) -> None:
        files = {
            "skills/demo/SKILL.md": (
                "---\nname: demo\ndescription: x\n---\n"
                "```markdown\n[ignored](missing_in_fence.md)\n```\n"
                "`[ignored_inline](missing_inline.md)` and [real_missing](nope.md) and [a](references/a.md)\n"
            ),
            "skills/demo/references/a.md": "Chain link to [b](b.md)\n",
            "skills/demo/references/b.md": "# B\n",
            "DESIGN.json": '{"primitive": {"a": 1, "a": 2}, "semantic": {}}',
        }
        with self._make_repo(files) as d:
            rep = vg.run_validation(pathlib.Path(d))
            self.assertEqual(rep["error_count"], 2, rep)
            self.assertEqual(rep["warning_count"], 2, rep)
            self.assertTrue(any("nope.md" in e for e in rep["errors"]))
            self.assertTrue(any("Duplicate JSON key 'a'" in e for e in rep["errors"]))
            self.assertTrue(any("flat 1-hop" in w for w in rep["warnings"]))
            self.assertTrue(any("Missing standard token layer" in w for w in rep["warnings"]))

    def test_paths_and_exclude_anti_false_green(self) -> None:
        files = {"docs/notes.md": "[ok](../AGENTS.md)\n", "AGENTS.md": "# Root\n"}
        with self._make_repo(files) as d:
            root = pathlib.Path(d)
            ok_rep = vg.run_validation(root, paths=["docs"])
            self.assertTrue(ok_rep["ok"], ok_rep)
            self.assertEqual(ok_rep["checked_markdown_files"], ["docs/notes.md"])

            blocked = vg.run_validation(root, paths=["docs"], exclude=["docs"])
            self.assertFalse(blocked["ok"], blocked)
            self.assertTrue(any("matched 0 supported targets" in e for e in blocked["errors"]))

            glob_warn = vg.run_validation(root, exclude=["docs/**"])
            self.assertEqual(glob_warn["warning_count"], 1, glob_warn)
            self.assertIn("looks like a glob pattern", glob_warn["warnings"][0])


if __name__ == "__main__":
    unittest.main()
