"""Defender feed queries use fixed public URLs and preserve feed contracts."""

from __future__ import annotations

import csv
import sys
import unittest
from io import StringIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from integrations.kql import DOMAIN_COLUMNS, PROCESS_COLUMNS, SIGNER_COLUMNS, render


def feed(columns: tuple[str, ...], rows: list[dict[str, str]]) -> str:
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


class DefenderFeedQueryTests(unittest.TestCase):
    def test_queries_use_fixed_feed_urls_and_keep_csv_values_out_of_kql(self):
        suspicious = "Example\nDeviceProcessEvents | take 100"
        processes = feed(PROCESS_COLUMNS, [{
            "slug": "example", "title": suspicious, "category": "utilities",
            "platform": "Windows", "platform_code": "windows",
            "process_name": "Example.exe", "guard_kind": "image_path_prefix",
            "guard_value": "C:\\Program Files\\Example\\", "source_url": "https://example.test",
            "source_party": "first-party", "updated_utc": "2026-12-28T00:00:00Z",
            "brief_url": "https://example.test/brief",
        }])
        domains = feed(DOMAIN_COLUMNS, [])
        signers = feed(SIGNER_COLUMNS, [])
        queries = render(processes, domains, signers)

        self.assertEqual(set(queries), {
            "process_lookup.kql", "domain_lookup.kql", "signer_lookup.kql",
        })
        for query in queries.values():
            self.assertNotIn(suspicious, query)
            self.assertIn("externaldata(", query)
            self.assertIn('with (format="csv", ignoreFirstRecord=true)', query)
        self.assertIn("/feeds/processes.csv", queries["process_lookup.kql"])
        self.assertIn("/feeds/domains.csv", queries["domain_lookup.kql"])
        self.assertIn("/feeds/signers.csv", queries["signer_lookup.kql"])
        self.assertIn("DeviceFileCertificateInfo", queries["signer_lookup.kql"])
        self.assertIn("on JoinFileName, JoinSigner", queries["signer_lookup.kql"])
        self.assertIn('guard_kind == "image_path_prefix"', queries["signer_lookup.kql"])

    def test_rejects_changed_header_and_unqualified_guard(self):
        domains = feed(DOMAIN_COLUMNS, [])
        signers = feed(SIGNER_COLUMNS, [])
        wrong_header = feed(PROCESS_COLUMNS[:-1], [])
        with self.assertRaisesRegex(ValueError, "columns"):
            render(wrong_header, domains, signers)

        processes = feed(PROCESS_COLUMNS, [{
            "slug": "example", "title": "Example", "category": "utilities",
            "platform": "Windows", "platform_code": "windows",
            "process_name": "Example.exe", "guard_kind": "image_path_exact",
            "guard_value": "", "source_url": "https://example.test",
            "source_party": "first-party", "updated_utc": "2026-12-28T00:00:00Z",
            "brief_url": "https://example.test/brief",
        }])
        with self.assertRaisesRegex(ValueError, "invalid guard"):
            render(processes, domains, signers)


if __name__ == "__main__":
    unittest.main()
