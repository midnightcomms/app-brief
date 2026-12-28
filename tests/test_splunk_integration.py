"""Keep Splunk lookups scoped to reviewed rows and preserve multi-match context."""

from __future__ import annotations

import csv
import io
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from integrations.splunk import (APPLICATION_FIELDS, DOMAIN_FIELDS, PATH_FIELDS,
                                 PROCESS_FIELDS, SIGNER_FIELDS, render)


def csv_text(fields: tuple[str, ...], rows: list[dict[str, str]]) -> str:
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


PROCESS = {
    "slug": "sample", "title": "Sample", "category": "utilities",
    "platform": "Windows", "platform_code": "Win", "process_name": "sample.exe",
    "guard_kind": "image_path_prefix", "guard_value": "C:\\Program Files\\Sample\\",
    "source_url": "https://example.org/source.pdf#page=70",
    "source_party": "third-party", "updated_utc": "2026-12-28T19:14:00Z",
    "brief_url": "https://example.org/brief",
}
DOMAIN = {
    "slug": "sample", "title": "Sample", "category": "utilities",
    "domain": "sample.example.org", "source_url": "https://example.org/domain",
    "source_party": "third-party", "updated_utc": "2026-12-28T19:14:00Z",
    "brief_url": "https://example.org/brief",
}
APPLICATION = {
    "slug": "sample", "title": "Sample", "category": "utilities", "vendor": "Example",
    "website": "https://example.org/", "presence_mode": "endpoint",
    "supported_os": "Windows", "updated_utc": "2026-12-28T19:14:00Z",
    "brief_url": "https://example.org/brief", "publisher_year": "2000",
    "publisher_country": "US",
    "publisher_source_url": "https://example.org/history#founding",
    "publisher_source_party": "first-party", "cpe_status": "reviewed",
    "cve_count": "0", "signing_status": "documented",
}
PATH = {
    "slug": "sample", "title": "Sample", "category": "utilities",
    "platform": "Windows", "platform_code": "Win",
    "path": "C:\\Program Files\\Sample\\",
    "source_url": "https://example.org/path", "source_party": "first-party",
    "updated_utc": "2026-12-28T19:14:00Z",
    "brief_url": "https://example.org/brief",
}
SIGNER = {
    "slug": "sample", "title": "Sample", "category": "utilities",
    "platform": "Windows", "process_name": "sample.exe", "signer": "Example Ltd",
    "guard_kind": "image_path_prefix", "guard_value": "C:\\Program Files\\Sample\\",
    "source_url": "https://example.org/signing", "source_party": "third-party",
    "updated_utc": "2026-12-28T19:14:00Z",
    "brief_url": "https://example.org/brief",
}


def bundle(processes=None, domains=None, applications=None, paths=None, signers=None):
    return render(
        csv_text(PROCESS_FIELDS, processes if processes is not None else [PROCESS]),
        csv_text(DOMAIN_FIELDS, domains if domains is not None else [DOMAIN]),
        csv_text(APPLICATION_FIELDS, applications if applications is not None else [APPLICATION]),
        csv_text(PATH_FIELDS, paths if paths is not None else [PATH]),
        csv_text(SIGNER_FIELDS, signers if signers is not None else [SIGNER]),
    )


class SplunkIntegrationTests(unittest.TestCase):
    def test_all_lookups_have_definitions_and_matching_examples(self):
        files = bundle()
        definitions = files["default/transforms.conf"]
        for name in ("process_names", "guarded_images", "guarded_commands",
                     "domains", "applications", "paths", "signers"):
            self.assertIn(f"[appbrief_{name}]", definitions)
            self.assertIn(f"lookups/appbrief_{name}.csv", files)
        self.assertIn("mvexpand appbrief_match", files["examples/windows_process_leads.spl"])
        self.assertIn("mvexpand appbrief_match", files["examples/windows_same_image_signer.spl"])

    def test_overlapping_process_names_keep_product_guard_and_source_together(self):
        other = {**PROCESS, "slug": "other", "title": "Other",
                 "guard_kind": "command_line_contains", "guard_value": "--other",
                 "source_url": "https://example.org/other"}
        files = bundle(processes=[PROCESS, other])
        rows = list(csv.DictReader(io.StringIO(files["lookups/appbrief_process_names.csv"])))
        match = {row["slug"]: json.loads(row["match_json"]) for row in rows}
        self.assertEqual(match["sample"]["guard_value"], PROCESS["guard_value"])
        self.assertEqual(match["other"]["guard_value"], "--other")
        self.assertEqual(match["sample"]["source_url"], PROCESS["source_url"])
        image = list(csv.DictReader(io.StringIO(files["lookups/appbrief_guarded_images.csv"])))
        command = list(csv.DictReader(io.StringIO(files["lookups/appbrief_guarded_commands.csv"])))
        self.assertEqual(image[0]["image_path"], PROCESS["guard_value"] + "*")
        self.assertEqual(command[0]["command_line"], "*--other*")

    def test_glob_is_widened_only_in_lookup_and_original_guard_is_kept(self):
        glob = {**PROCESS, "guard_kind": "image_path_glob",
                "guard_value": "C:\\Program Files\\Sam?le\\*.exe"}
        files = bundle(processes=[glob])
        row = next(csv.DictReader(io.StringIO(files["lookups/appbrief_guarded_images.csv"])))
        self.assertEqual(row["image_path"], "C:\\Program Files\\Sam*le\\*.exe")
        self.assertEqual(json.loads(row["match_json"])["guard_value"], glob["guard_value"])

    def test_rejects_multiline_metadata_and_inconsistent_guard(self):
        with self.assertRaisesRegex(ValueError, "control character"):
            bundle(processes=[{**PROCESS, "title": "Injected\nsearch"}])
        with self.assertRaisesRegex(ValueError, "invalid platform"):
            bundle(processes=[{**PROCESS, "platform_code": "Mac"}])
        with self.assertRaisesRegex(ValueError, "invalid platform"):
            bundle(signers=[{**SIGNER, "platform": "iOS"}])
        with self.assertRaisesRegex(ValueError, "invalid platform, process, or guard"):
            bundle(processes=[{**PROCESS, "guard_kind": "none"}])

    def test_feed_values_remain_lookup_data_and_urls_are_validated(self):
        title = "Sample | unexpected SPL"
        files = bundle(processes=[{**PROCESS, "title": title}])
        self.assertIn(title, files["lookups/appbrief_process_names.csv"])
        self.assertNotIn(title, files["examples/windows_process_leads.spl"])
        with self.assertRaisesRegex(ValueError, "invalid source_url"):
            bundle(processes=[{**PROCESS, "source_url": "javascript:alert(1)"}])
        with self.assertRaisesRegex(ValueError, "formula-like metadata"):
            bundle(processes=[{**PROCESS, "title": "=cmd()"}])


if __name__ == "__main__":
    unittest.main()
