"""Identity links must not promote pending store charts to completed research."""

from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import chart_brief_identity  # noqa: E402


class ChartBriefIdentityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = json.loads((ROOT / "data" / "rankings" / "desktop.json")
                                 .read_text(encoding="utf-8"))["applications"]
        cls.payload = yaml.safe_load(chart_brief_identity.LINKS.read_text(encoding="utf-8"))

    def record_for_link(self, kind, product_id):
        """Make an exact active chart record without requiring a current rank."""
        link = next(item for item in self.payload["links"]
                    if (item["source_type"], item["source_id"]) == (kind, product_id))
        return {"source_type": kind,
                chart_brief_identity.IDENTITY_KEYS[kind]: product_id,
                "supported_os": [chart_brief_identity.OS_NAMES[kind]],
                "store_url": link["identity_source"]}

    def load_mutated(self, change, reviewed=None, groups=None, records=None):
        payload = copy.deepcopy(self.payload)
        change(payload)
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "identity.yml"
            source.write_text(yaml.safe_dump(payload), encoding="utf-8")
            with patch.object(chart_brief_identity, "LINKS", source):
                return chart_brief_identity.load_links(
                    self.records if records is None else records, reviewed or {}, groups or {})

    def test_reviewed_links_keep_exact_chart_identity_and_pending_status(self):
        result = chart_brief_identity.load_links(self.records, {}, {})
        by_id = {(r["source_type"], r[chart_brief_identity.IDENTITY_KEYS[r["source_type"]]]): r
                 for r in self.records}
        expected = {(link["source_type"], link["source_id"])
                    for link in self.payload["links"]
                    if (link["source_type"], link["source_id"]) in by_id}
        self.assertEqual(set(result), expected)
        self.assertNotIn(("macos", "1352778147"), result)
        self.assertEqual(next(link for link in self.payload["links"]
                              if link["source_id"] == "9NBLGGH5L9XT")
                         ["corroboration_party"], "third-party")
        for key, link in result.items():
            self.assertTrue(chart_brief_identity._store_url_identifies(
                *key, link["identity_source"]))
            self.assertTrue(chart_brief_identity._store_url_identifies(
                *key, by_id[key]["store_url"]))
            self.assertEqual(link["status"], "in-progress")
            self.assertTrue(link["reviewed_utc"].endswith("Z"))
        gamma_key = ("windows", "9MV4LSCDRFLT")
        self.assertEqual(chart_brief_identity.load_links(
            [self.record_for_link(*gamma_key)], {}, {})[gamma_key]["brief_slug"], "gamma")
        replit = next(link for link in self.payload["links"]
                      if link["source_id"] == "9P9FXCGV0C9G")
        self.assertEqual(replit["brief_slug"], "replit")
        self.assertEqual(replit["status"], "in-progress")

    def test_wrong_store_url_or_id_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "mismatched store URL"):
            self.load_mutated(lambda data: data["links"][0]
                              .update(identity_source="https://apps.microsoft.com/detail/other"))
        with self.assertRaisesRegex(ValueError, "mismatched store URL"):
            self.load_mutated(lambda data: data["links"][0]
                              .update(source_id="9MV4LSCDRFLX"))

    def test_locale_change_keeps_identity_only_link(self):
        records = [self.record_for_link("windows", "9PF9RTKMMQ69")]
        record = records[0]
        record["store_url"] = "https://www.microsoft.com/nl-be/p/snapchat/9pf9rtkmmq69"
        links = chart_brief_identity.load_links(records, {}, {})
        self.assertIn(("windows", "9PF9RTKMMQ69"), links)
        self.assertEqual(links[("windows", "9PF9RTKMMQ69")]["status"], "in-progress")

    def test_dropped_link_is_dormant_but_pinned_identity_is_checked(self):
        selected = ("windows", "9P9XG917PWCJ")
        records = [self.record_for_link(*selected)]
        current = chart_brief_identity.load_links(records, {}, {})
        self.assertIn(selected, current)
        links = chart_brief_identity.load_links([], {}, {})
        self.assertNotIn(selected, links)
        self.assertEqual(set(links), set(current) - {selected})
        # A different, already-dormant link is still validated before it is omitted.
        payload = copy.deepcopy(self.payload)
        next(item for item in payload["links"]
             if item["source_id"] == "9P9FXCGV0C9G")["identity_source"] = \
            "https://www.microsoft.com/en-us/p/other/9p9fxcgv0c9x"
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "identity.yml"
            source.write_text(yaml.safe_dump(payload), encoding="utf-8")
            with patch.object(chart_brief_identity, "LINKS", source):
                with self.assertRaisesRegex(ValueError, "mismatched store URL"):
                    chart_brief_identity.load_links([], {}, {})

    def test_overlaps_with_completed_research_or_group_are_rejected(self):
        key = ("windows", "9P9XG917PWCJ")
        with self.assertRaisesRegex(ValueError, "overlaps completed research"):
            chart_brief_identity.load_links([self.record_for_link(*key)], {key: {}}, {})
        with self.assertRaisesRegex(ValueError, "overlaps completed research"):
            chart_brief_identity.load_links([self.record_for_link(*key)], {}, {key: {}})

    def test_duplicate_link_and_duplicate_yaml_key_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate link identity"):
            self.load_mutated(lambda data: data["links"].append(copy.deepcopy(data["links"][0])))
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "identity.yml"
            raw = chart_brief_identity.LINKS.read_text(encoding="utf-8")
            source.write_text(raw.replace("  brief_slug: perplexity\n",
                                          "  brief_slug: impostor\n  brief_slug: perplexity\n", 1),
                              encoding="utf-8")
            with patch.object(chart_brief_identity, "LINKS", source):
                with self.assertRaisesRegex(ValueError, "duplicate YAML key"):
                    chart_brief_identity.load_links(self.records, {}, {})

    def test_completed_status_or_missing_brief_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "must remain in-progress"):
            self.load_mutated(lambda data: data["links"][0].update(status="completed"))
        with self.assertRaisesRegex(ValueError, "brief must exist exactly once"):
            self.load_mutated(lambda data: data["links"][0].update(brief_slug="missing-product"))

    def test_evidence_needs_https_vendor_scope(self):
        with self.assertRaisesRegex(ValueError, "missing corroboration or scope"):
            self.load_mutated(lambda data: data["links"][0]
                              .update(corroboration_source="http://www.perplexity.ai/story"))
        with self.assertRaisesRegex(ValueError, "first-party source"):
            self.load_mutated(lambda data: data["links"][0]
                              .update(corroboration_source="https://example.com/story"))
        with self.assertRaisesRegex(ValueError, "missing corroboration or scope"):
            self.load_mutated(lambda data: data["links"][0].update(scope_note=""))

    def test_third_party_source_must_name_exact_package(self):
        product_id = "9NBLGGH5L9XT"
        def set_manifest(data, source):
            next(item for item in data["links"] if item["source_id"] == product_id).update(
                corroboration_source=source)

        with self.assertRaisesRegex(ValueError, "identify exact package"):
            self.load_mutated(lambda data: set_manifest(data, "https://github.com/flathub/unrelated"))
        for source in (
            f"https://unrelated.example/?q={product_id}",
            f"https://unrelated.example/{product_id}",
            f"https://github.com/flathub/unrelated?q={product_id}",
            f"https://github.com/unrelated/{product_id}",
            f"https://github.com/flathub/{product_id}-other",
            f"https://github.com/flathub/{product_id}/../unrelated",
        ):
            with self.subTest(source=source), self.assertRaisesRegex(ValueError, "identify exact package"):
                self.load_mutated(lambda data: set_manifest(data, source))
        links = self.load_mutated(
            lambda data: set_manifest(data, f"https://apps.microsoft.com/detail/{product_id}"),
            records=[self.record_for_link("windows", product_id)])
        self.assertEqual(links[("windows", product_id)]["corroboration_source"],
                         f"https://apps.microsoft.com/detail/{product_id}")

    def test_future_or_malformed_review_timestamp_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "future UTC"):
            self.load_mutated(lambda data: data.update(reviewed_utc="2099-01-01T00:00:00Z"))
        with self.assertRaisesRegex(ValueError, "invalid UTC"):
            self.load_mutated(lambda data: data.update(reviewed_utc="2026-12-06T14:00:00-07:00"))


if __name__ == "__main__":
    unittest.main()
