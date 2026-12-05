"""Publication gate regression tests using isolated copies of the catalog."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1]


class LintGateTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for directory in ("apps", "docs", "generated", "schema", "scripts"):
            shutil.copytree(SOURCE / directory, self.root / directory,
                            ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy2(SOURCE / "README.md", self.root / "README.md")

    def run_lint(self, *options):
        return subprocess.run(
            [sys.executable, "scripts/lint.py", "--schema", "schema/defender-fixture.json", *options],
            cwd=self.root, capture_output=True, text=True,
        )

    def test_reviewed_catalog_passes_local_fixture(self):
        self.assertEqual(self.run_lint("--allow-fixture").returncode, 0)

    def test_modified_kql_is_rejected(self):
        path = next((self.root / "generated").rglob("*.kql"))
        path.write_text("DeviceProcessEvents | where (\n", encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("stale or modified", result.stderr)

    def test_new_unknown_defender_field_is_rejected_even_after_regeneration(self):
        generator = self.root / "scripts" / "catalog.py"
        generator.write_text(generator.read_text(encoding="utf-8").replace(
            "ProcessCommandLine", "UnknownFutureColumn"), encoding="utf-8")
        rebuilt = subprocess.run([sys.executable, "scripts/catalog.py", "generate"],
                                 cwd=self.root, capture_output=True, text=True)
        self.assertEqual(rebuilt.returncode, 0, rebuilt.stderr)
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("UnknownFutureColumn", result.stderr)

    def test_modified_sigma_is_rejected(self):
        path = next((self.root / "generated").rglob("*.yml"))
        path.write_text("detection: [invalid\n", encoding="utf-8")
        self.assertNotEqual(self.run_lint("--allow-fixture").returncode, 0)

    def test_uncategorized_markdown_is_rejected(self):
        (self.root / "docs" / "uncategorized.md").write_text("# Untagged\n", encoding="utf-8")
        self.assertNotEqual(self.run_lint("--allow-fixture").returncode, 0)

    def test_fixture_cannot_gate_publication(self):
        self.assertNotEqual(self.run_lint().returncode, 0)


if __name__ == "__main__":
    unittest.main()
