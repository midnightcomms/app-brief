"""Keep LogScale lookup searches aligned with the reviewed feed contract."""

from __future__ import annotations

import csv
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from integrations.logscale import DOMAIN_COLUMNS, PROCESS_COLUMNS, render


def csv_text(columns: tuple[str, ...], rows: list[dict[str, str]]) -> str:
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


PROCESS = {
    "slug": "sample", "title": "Sample", "category": "utilities",
    "platform": "Windows", "platform_code": "Win", "process_name": "sample.exe",
    "guard_kind": "image_path_exact", "guard_value": "C:\\Program Files\\Sample\\sample.exe",
    "source_url": "https://example.org/process", "source_party": "third-party",
    "updated_utc": "2026-12-28T19:14:00Z", "brief_url": "https://example.org/brief",
}
DOMAIN = {
    "slug": "sample", "title": "Sample", "category": "utilities",
    "domain": "sample.example.org", "source_url": "https://example.org/domain",
    "source_party": "third-party", "updated_utc": "2026-12-28T19:14:00Z",
    "brief_url": "https://example.org/brief",
}


class LogScaleIntegrationTests(unittest.TestCase):
    def test_process_join_uses_basename_and_os_and_preserves_guard(self):
        queries = render(csv_text(PROCESS_COLUMNS, [PROCESS]), csv_text(DOMAIN_COLUMNS, [DOMAIN]))
        process = queries["processes.logscale"]
        self.assertIn("(?<appbrief_process_name>", process)
        self.assertIn("field=[event_platform, appbrief_process_name]", process)
        self.assertIn("column=[platform_code, process_name]", process)
        self.assertIn("nrows=max", process)
        self.assertIn("guard_kind, guard_value", process)
        self.assertIn('file="domains.csv", field=DomainName, column=domain', queries["domains.logscale"])

    def test_unscoped_or_unreviewed_rows_do_not_render(self):
        domains = csv_text(DOMAIN_COLUMNS, [DOMAIN])
        bad_process = {**PROCESS, "platform_code": "Mac"}
        with self.assertRaisesRegex(ValueError, "invalid platform"):
            render(csv_text(PROCESS_COLUMNS, [bad_process]), domains)
        bad_process = {**PROCESS, "guard_kind": "none", "guard_value": PROCESS["guard_value"]}
        with self.assertRaisesRegex(ValueError, "invalid guard"):
            render(csv_text(PROCESS_COLUMNS, [bad_process]), domains)
        bad_domain = {**DOMAIN, "domain": "*.example.org"}
        with self.assertRaisesRegex(ValueError, "exact hostname"):
            render(csv_text(PROCESS_COLUMNS, [PROCESS]), csv_text(DOMAIN_COLUMNS, [bad_domain]))


if __name__ == "__main__":
    unittest.main()
