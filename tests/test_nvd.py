"""Guard the NVD applicability rules used for product CVE counts."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from compile_vulnerabilities import vulnerable_families
from catalog import cve_intro, cve_panel, vulnerability_review_max_age_days


class NvdApplicabilityTests(unittest.TestCase):
    def test_unmapped_empty_cpe_review_has_monthly_cadence_but_cve_rows_stay_weekly(self):
        self.assertEqual(vulnerability_review_max_age_days(
            {"status": "not-found"}, {"cve_basis": "cpe", "cves": []}), 30)
        self.assertEqual(vulnerability_review_max_age_days(
            {"status": "matched"}, {"cve_basis": "cpe", "cves": []}), 7)
        self.assertEqual(vulnerability_review_max_age_days(
            {"status": "not-found"}, {"cve_basis": "vendor-advisory", "cves": [{"id": "CVE-2026-1"}]}), 7)

    def test_mapped_cpe_with_rate_limited_count_does_not_claim_zero(self):
        profile = {
            "cpe": {"status": "matched"},
            "cve_snapshot": {
                "cve_basis": "cpe",
                "count_status": "unknown",
                "count_note": "The NVD CVE API was rate limited during review.",
                "window_start_utc": "2026-06-07",
                "checked_utc": "2026-12-07T14:00:00Z",
                "cves": [],
            },
        }
        intro = cve_intro(profile)
        panel = cve_panel(profile)
        self.assertIn("NVD count for mapped CPE: not established", intro)
        self.assertIn("rate limited", panel)
        self.assertNotIn("NVD count for mapped CPE: 0", panel)
        self.assertNotIn("No CVEs were matched", panel)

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

    def test_vendor_advisory_links_to_the_advisory_when_nvd_has_no_record(self):
        advisory = "https://kde.org/info/security/advisory-for-okular"
        profile = {
            "cpe": {"status": "not-found"},
            "cve_snapshot": {
                "cve_basis": "vendor-advisory",
                "window_start_utc": "2026-06-06",
                "checked_utc": "2026-12-06T20:00:00Z",
                "cves": [{"id": "CVE-2026-124454", "published_utc": "2026-11-12",
                          "summary": "PDF JavaScript issue fixed in an upstream release.",
                          "score": None, "score_version": None, "severity": None,
                          "evidence_url": advisory}],
            },
        }
        panel = cve_panel(profile)
        self.assertIn("Publisher advisory CVEs", cve_intro(profile))
        self.assertIn(f'href="{advisory}"', panel)
        self.assertNotIn("https://nvd.nist.gov/vuln/detail/CVE-2026-124454", panel)

    def test_cna_advisory_does_not_claim_nvd_indexing(self):
        advisory = "https://www.zerodayinitiative.com/advisories/ZDI-26-1117/"
        profile = {
            "cpe": {"status": "not-found"},
            "cve_snapshot": {
                "cve_basis": "cna-advisory",
                "window_start_utc": "2026-06-06",
                "checked_utc": "2026-12-06T20:00:00Z",
                "cves": [{"id": "CVE-2026-133989", "published_utc": "2026-11-24",
                          "summary": "LM Studio schema reference issue.",
                          "score": 6.8, "score_version": "3.0", "severity": "MEDIUM",
                          "evidence_url": advisory, "nvd_indexed": False}],
            },
        }
        panel = cve_panel(profile)
        self.assertIn("NVD indexed 0 of 1", cve_intro(profile))
        self.assertIn(f'href="{advisory}"', panel)
        self.assertIn("CNA advisory CVEs", panel)
        self.assertNotIn("https://nvd.nist.gov/vuln/detail/CVE-2026-133989", panel)


if __name__ == "__main__":
    unittest.main()
