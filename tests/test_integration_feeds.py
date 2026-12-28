"""Security-critical feed scope and provenance checks."""

from __future__ import annotations

import csv
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from catalog import profiles, publisher_facts
from integrations.export import canonical_feeds


def rows(content: str) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(content)))


class IntegrationFeedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.found = profiles()
        cls.feeds = canonical_feeds(cls.found)

    def test_only_completed_active_indicators_enter_hunt_feeds(self) -> None:
        process_rows = rows(self.feeds["feeds/processes.csv"])
        domain_rows = rows(self.feeds["feeds/domains.csv"])
        path_rows = rows(self.feeds["feeds/paths.csv"])
        brief_slugs = {meta["slug"] for meta, _ in self.found}
        self.assertEqual({row["slug"] for row in rows(self.feeds["feeds/applications.csv"])}, brief_slugs)
        self.assertTrue({row["slug"] for row in process_rows} <= brief_slugs)
        self.assertTrue({row["slug"] for row in domain_rows} <= brief_slugs)
        self.assertTrue({row["slug"] for row in path_rows} <= brief_slugs)
        self.assertTrue(all(not row["domain"].startswith("*.") for row in domain_rows))
        self.assertFalse(any(row["slug"] == "anydesk" and row["path"] == "/Applications/AnyDesk.app"
                             for row in path_rows))
        self.assertTrue(all(row["source_url"].startswith("https://") and
                            row["source_party"] in ("first-party", "third-party") and
                            row["brief_url"].startswith("https://midnightcomms.github.io/app-brief/apps/")
                            for row in process_rows + domain_rows + path_rows))
        app_rows = {row["slug"]: row for row in rows(self.feeds["feeds/applications.csv"])}
        publishers = publisher_facts()
        separate_country_sources = [meta for meta, _ in self.found
                                    if publishers[meta["vendor"]].get("country_source")]
        self.assertTrue(separate_country_sources)
        self.assertTrue(all(app_rows[meta["slug"]]["publisher_country_source_url"] ==
                            publishers[meta["vendor"]]["country_source"]
                            for meta in separate_country_sources))

    def test_guard_and_signer_scope_are_preserved(self) -> None:
        process_rows = rows(self.feeds["feeds/processes.csv"])
        signer_rows = rows(self.feeds["feeds/signers.csv"])
        self.assertTrue(any(row["guard_kind"] == "command_line_contains" and row["guard_value"]
                            for row in process_rows))
        self.assertTrue(any(row["guard_kind"] == "image_path_exact" and row["guard_value"]
                            for row in process_rows))
        self.assertTrue(any(row["guard_kind"] == "image_path_glob" and row["guard_value"]
                            for row in process_rows))
        process_keys = {(row["slug"], row["process_name"], row["guard_kind"], row["guard_value"])
                        for row in process_rows if row["platform"] == "Windows"}
        self.assertTrue(signer_rows)
        self.assertTrue(all((row["slug"], row["process_name"], row["guard_kind"], row["guard_value"])
                            in process_keys and row["platform"] == "Windows" and row["signer"]
                            for row in signer_rows))


if __name__ == "__main__":
    unittest.main()
