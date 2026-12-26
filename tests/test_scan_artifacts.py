from __future__ import annotations

import importlib.util
import io
import json
import os
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / "skills" / "repo-audit" / "scripts" / "scan_artifacts.py"


def _load_module():
    spec = importlib.util.spec_from_file_location("scan_artifacts", SCRIPT_PATH)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


sa = _load_module()


class ScanArtifactsTests(unittest.TestCase):
    def _run_json(self, argv: list[str]) -> tuple[int, dict, str]:
        out, err = io.StringIO(), io.StringIO()
        with mock.patch("sys.stdout", out), mock.patch("sys.stderr", err):
            rc = sa.main([*argv, "--json"])
        payload = json.loads(out.getvalue()) if rc == 0 and out.getvalue() else {}
        return rc, payload, err.getvalue()

    def test_hardlinks_overlapping_roots_and_symlinks(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "data" / "sub").mkdir(parents=True)
            (root / "scripts").mkdir()
            f1 = root / "data" / "a.bin"
            f1.write_bytes(b"x" * 128)
            (root / "scripts" / "run.py").write_text("print(1)\n", encoding="utf-8")

            hardlink_created = False
            try:
                os.link(f1, root / "data" / "sub" / "a_hard.bin")
                hardlink_created = True
            except OSError:
                pass

            symlink_created = False
            try:
                os.symlink(f1, root / "data" / "a_sym.bin")
                symlink_created = True
            except OSError:
                pass

            rc, rep, err = self._run_json(
                ["--root", str(root), "--artifact-dir", str(root / "data")]
            )
            self.assertEqual(rc, 0, err)
            self.assertEqual(len(rep["overlapping_roots"]), 1)
            self.assertIn("scripts", [s["path"] for s in rep["script_dirs"]])
            if hardlink_created:
                self.assertEqual(rep["summary"]["logical_files"], 3)
                self.assertEqual(rep["summary"]["unique_files"], 2)
                self.assertEqual(rep["summary"]["hardlink_duplicates"], 1)
            if symlink_created:
                self.assertEqual(rep["summary"]["coverage_status"], "PARTIAL")
                self.assertGreaterEqual(rep["coverage_gaps"]["symlinks_skipped"], 1)

    def test_default_and_custom_excluded_dirs_skip_serena_cache(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / ".serena" / "cache" / "python").mkdir(parents=True)
            (root / ".serena" / "cache" / "python" / "symbols.pkl").write_bytes(b"cache" * 32)
            (root / "custom_cache").mkdir()
            (root / "custom_cache" / "tmp.bin").write_bytes(b"tmp")
            (root / "pipelines").mkdir()
            (root / "pipelines" / "job.py").write_text("x = 1\n", encoding="utf-8")

            rc, rep, err = self._run_json(["--root", str(root), "--exclude-dir", "custom_cache"])
            self.assertEqual(rc, 0, err)
            self.assertIn(".serena", rep["excluded_dirs"])
            self.assertIn("custom_cache", rep["excluded_dirs"])
            self.assertEqual(rep["summary"]["excluded_dirs_skipped"], 2)
            self.assertEqual(rep["summary"]["logical_files"], 1)
            self.assertEqual(rep["summary"]["unique_files"], 1)
            self.assertEqual(rep["summary"]["coverage_status"], "COMPLETE")

    def test_truncation_script_dir_escape_and_capability_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as ext:
            root = pathlib.Path(d)
            (root / "a" / "b").mkdir(parents=True)
            (root / "a" / "f1.txt").write_text("1", encoding="utf-8")
            (root / "a" / "b" / "f2.txt").write_text("2", encoding="utf-8")

            rc1, rep1, _ = self._run_json(["--root", str(root), "--max-files", "1"])
            self.assertEqual(rc1, 0)
            self.assertTrue(rep1["truncated"])
            self.assertEqual(rep1["summary"]["coverage_status"], "TRUNCATED")
            self.assertIn("max_files", rep1["truncation_reasons"])

            rc2, rep2, _ = self._run_json(["--root", str(root), "--max-depth", "1"])
            self.assertEqual(rc2, 0)
            self.assertEqual(rep2["summary"]["coverage_status"], "TRUNCATED")
            self.assertIn("max_depth", rep2["truncation_reasons"])

            rc_bad, _, err_bad = self._run_json(["--root", str(root), "--script-dir", str(ext)])
            self.assertEqual(rc_bad, 2)
            self.assertIn("ERROR:", err_bad)

            with mock.patch.object(sa, "SUPPORTS_FD_SCANDIR", False):
                rc_cap, _, err_cap = self._run_json(["--root", str(root)])
                self.assertEqual(rc_cap, 3)
                self.assertIn("O_NOFOLLOW", err_cap)


if __name__ == "__main__":
    unittest.main()
