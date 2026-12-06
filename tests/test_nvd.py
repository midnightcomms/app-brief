"""Guard the NVD applicability rules used for product CVE counts."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from compile_vulnerabilities import vulnerable_families
from catalog import cve_intro, cve_panel


class NvdApplicabilityTests(unittest.TestCase):
    def test_nested_vulnerable_product_excludes_platform_constraint(self):
        configurations = [{"nodes": [{"operator": "AND", "children": [
            {"cpeMatch": [{"vulnerable": True,
                           "criteria": "cpe:2.3:a:connectwise:screenconnect:*:*:*:*:*:*:*:*"}]},
            {"cpeMatch": [{"vulnerable": False,
                           "criteria": "cpe:2.3:o:microsoft:windows_11:*:*:*:*:*:*:*:*"}]},
        ]}]}]
        self.assertEqual(vulnerable_families(configurations), {"a:connectwise:screenconnect"})

    def test_vendor_confirmed_component_is_not_labeled_as_nvd_product_match(self):
        profile = {
            "cpe": {"status": "not-found"},
            "cve_snapshot": {
                "cve_basis": "vendor-confirmed-component",
                "window_start_utc": "2026-06-06",
                "checked_utc": "2026-12-06T20:00:00Z",
                "cves": [{"id": "CVE-2026-85046", "published_utc": "2026-09-03",
                          "summary": "Shared browser engine flaw with a vendor-confirmed product fix.",
                          "score": 8.8, "score_version": "3.1", "severity": "HIGH",
                          "evidence_url": "https://blogs.opera.com/security/vendor-fix"}],
            },
        }
        intro = cve_intro(profile)
        panel = cve_panel(profile)
        self.assertIn("Vendor-confirmed inherited-component CVEs", intro)
        self.assertIn("Vendor-confirmed inherited-component CVEs", panel)
        self.assertIn("Vendor confirmation", panel)
        self.assertNotIn("CVEs mentioning this product", panel)


if __name__ == "__main__":
    unittest.main()
