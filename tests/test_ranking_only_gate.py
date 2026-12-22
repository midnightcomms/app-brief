"""Ranking-only cloud publishing cannot bypass the normal evidence gate."""

from __future__ import annotations

import copy
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import catalog  # noqa: E402
from ranking_only_gate import assert_ranking_only_changes  # noqa: E402


class RankingOnlyPathsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "AppBrief Test")
        self.git("config", "user.email", "appbrief@example.invalid")
        self.write("data/rankings/asia.json", "old\n")
        self.write("ranked-asia/utilities/mac-123.md", "old\n")
        self.git("add", ".")
        self.git("commit", "-qm", "baseline")

    def git(self, *args: str) -> None:
        subprocess.run(["git", *args], cwd=self.root, check=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def write(self, relative: str, content: str) -> None:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def test_allows_only_ranking_snapshots_and_category_markdown(self) -> None:
        self.write("data/rankings/asia.json", "new\n")
        self.write("ranked-apps/utilities/store-123456789abc.md", "new\n")
        self.assertEqual(assert_ranking_only_changes(self.root), [
            "data/rankings/asia.json", "ranked-apps/utilities/store-123456789abc.md"])
        (self.root / "ranked-asia/utilities/mac-123.md").unlink()
        self.assertIn("ranked-asia/utilities/mac-123.md",
                      assert_ranking_only_changes(self.root))

    def test_rejects_unrelated_sources_and_unknown_snapshots(self) -> None:
        self.write("apps/rmm/atera.md", "changed\n")
        with self.assertRaisesRegex(ValueError, "rejects changed path"):
            assert_ranking_only_changes(self.root)
        (self.root / "apps/rmm/atera.md").unlink()
        self.write("data/rankings/secret.json", "changed\n")
        with self.assertRaisesRegex(ValueError, "rejects changed path"):
            assert_ranking_only_changes(self.root)

    def test_rejects_symlinks_and_no_change(self) -> None:
        with self.assertRaisesRegex(ValueError, "needs a ranking change"):
            assert_ranking_only_changes(self.root)
        external = tempfile.TemporaryDirectory()
        self.addCleanup(external.cleanup)
        target = Path(external.name) / "outside.md"
        target.write_text("external\n", encoding="utf-8")
        link = self.root / "ranked-apps/utilities/linked.md"
        link.parent.mkdir(parents=True)
        link.symlink_to(target)
        with self.assertRaisesRegex(ValueError, "symlink"):
            assert_ranking_only_changes(self.root)

    def test_requires_a_real_checkout(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, "working Git checkout"):
                assert_ranking_only_changes(Path(directory))


class RankingOnlyCveTests(unittest.TestCase):
    def setUp(self) -> None:
        self.path = catalog.APPS / "ai-tools/adot.md"
        self.meta, _ = catalog.read_markdown(self.path)
        self.meta["cpe"] = catalog.vulnerability_snapshot()["products"]["adot"]["cpe"]
        checked = date(2026, 10, 1)
        self.meta["cve_snapshot"] = {
            "checked_utc": "2026-10-01T12:00:00Z",
            "window_start_utc": catalog.six_month_cutoff(checked).isoformat(),
            "source": "https://services.nvd.nist.gov/rest/json/cves/2.0",
            "cves": [], "cve_basis": "cpe",
        }

    def test_default_rejects_stale_cve_and_ranking_mode_keeps_other_checks(self) -> None:
        with self.assertRaisesRegex(ValueError, "CVE snapshot is stale"):
            catalog.validate_profile(self.path, self.meta)
        catalog.validate_profile(self.path, self.meta, allow_stale_cve=True)
        invalid = copy.deepcopy(self.meta)
        invalid["cve_snapshot"]["source"] = "https://example.invalid/cves"
        with self.assertRaisesRegex(ValueError, "needs NVD API provenance"):
            catalog.validate_profile(self.path, invalid, allow_stale_cve=True)
        invalid = copy.deepcopy(self.meta)
        invalid["cve_snapshot"]["window_start_utc"] = "2026-04-02"
        with self.assertRaisesRegex(ValueError, "window must cover six calendar months"):
            catalog.validate_profile(self.path, invalid, allow_stale_cve=True)

    def test_build_checks_git_scope_before_any_lint_or_render(self) -> None:
        with patch.object(catalog, "assert_ranking_only_changes",
                          side_effect=ValueError("forbidden source change")), \
             patch.object(catalog.subprocess, "run") as run:
            with self.assertRaisesRegex(ValueError, "forbidden source change"):
                catalog.build(ranking_only=True)
            run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
