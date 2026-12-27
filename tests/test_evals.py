"""Verify the inputs behind the behavioral evaluations, without grading an agent."""
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
EVALS = ROOT / "evals"


class TestEvaluationFixtures(unittest.TestCase):
    def test_review_inputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            runpy.run_path(str(EVALS / "fixtures.py"))["generate"](base)
            cases = json.loads((EVALS / "evals.json").read_text(encoding="utf-8"))["evals"]
            names = [name for case in cases for name in case["files"]]
            self.assertEqual(set(names), {p.name for p in base.iterdir()})
            expected = {
                "repo": (1, {"email": 1}),
                "reader": (0, {}),
                "unknown.dmg": (2, {"incomplete:dmg-not-mounted": 1}),
                "package.zip": (2, {"credential-url": 1, "incomplete:visual-review": 1}),
                "source.zip": (0, {}),
                "release.zip": (2, {"home-path": 1, "incomplete:nested-archive": 1}),
            }
            for name, (code, counts) in expected.items():
                with self.subTest(name=name):
                    flag = "--repo" if (base / name).is_dir() else "--artifact"
                    result = subprocess.run([sys.executable, "-I", ROOT / "skills/before-release/scripts/audit.py",
                                             flag, base / name], capture_output=True, text=True)
                    self.assertEqual(result.returncode, code)
                    self.assertNotIn("fictional-user", result.stdout + result.stderr)
                    report = json.loads(result.stdout)
                    for key, count in counts.items():
                        self.assertEqual(report["counts"][key], count)
                    if name == "repo":
                        self.assertEqual(report["repository_files"]["readme"], "untracked")

    def test_local_evidence_without_hosted_automation(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp).resolve() / "reader"
            runpy.run_path(str(EVALS / "fixtures.py"))["reader"](repo)
            report = json.loads(subprocess.check_output([
                sys.executable, "-I", ROOT / "skills/before-release/scripts/readiness.py",
                "--repo", repo,
            ]))
            self.assertEqual(report["unchecked"], [])
            self.assertEqual(report["languages"], ["swift"])
            for key in ("readme", "license", "gitignore", "tests"):
                self.assertEqual(report["indicators"][key], "indexed")
            for key in ("ci", "dependency-updates", "semver-tags", "contributing", "security"):
                self.assertEqual(report["indicators"][key], "absent")
