"""Keep targeted CVE rendering scoped to the requested briefs."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import sync_vulnerabilities


class TargetedSyncTests(unittest.TestCase):
    def test_repeated_slug_only_updates_selected_briefs(self):
        with tempfile.TemporaryDirectory() as directory:
            apps = Path(directory)
            originals = {}
            for slug in ("alpha", "beta", "gamma"):
                path = apps / "utility" / f"{slug}.md"
                path.parent.mkdir(parents=True, exist_ok=True)
                content = ("---\ncategory: utility\nslug: " + slug + "\n"
                           "updated: '2026-12-01'\nupdated_utc: '2026-12-01T00:00:00Z'\n"
                           "---\n## CPE and vulnerability identity\n\nOld CPE\n"
                           "## Application brief\n\nDetails\n"
                           "## CVEs published in the past six months\n\nOld CVEs\n"
                           "## Threat intelligence and security research\n\nResearch\n")
                path.write_text(content, encoding="utf-8")
                originals[slug] = content
            snapshot = {
                "checked_utc": "2026-12-22T00:00:00Z",
                "window_start_utc": "2026-06-22",
                "source": "https://services.nvd.nist.gov/rest/json/cves/2.0",
                "products": {slug: {"cpe": {"status": "matched"}, "cves": []}
                             for slug in originals},
            }
            with patch.object(sync_vulnerabilities, "APPS", apps), \
                 patch.object(sync_vulnerabilities, "vulnerability_snapshot", return_value=snapshot), \
                 patch.object(sync_vulnerabilities, "vulnerability_sections",
                              return_value=("## CPE and vulnerability identity\n\nNew CPE\n",
                                            "## CVEs published in the past six months\n\nNew CVEs\n")), \
                 patch.object(sys, "argv", ["sync_vulnerabilities.py", "--slug", "alpha", "--slug", "gamma"]):
                sync_vulnerabilities.main()
            self.assertEqual((apps / "utility" / "beta.md").read_text(encoding="utf-8"), originals["beta"])
            for slug in ("alpha", "gamma"):
                rendered = (apps / "utility" / f"{slug}.md").read_text(encoding="utf-8")
                self.assertIn("New CPE", rendered)
                self.assertIn("New CVEs", rendered)
                self.assertNotIn("Old CVEs", rendered)


if __name__ == "__main__":
    unittest.main()
