"""Reviewed chart links survive Store URL drift without claiming unreviewed titles."""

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

import ranked_catalog  # noqa: E402


class ChartResearchRefreshTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = json.loads((ROOT / "data/rankings/desktop.json").read_text(
            encoding="utf-8"))["applications"]
        cls.links = yaml.safe_load((ROOT / "data/chart_research.yml").read_text(
            encoding="utf-8"))["links"]

    def reviewed_record(self, kind, product_id):
        """Keep identity tests stable when a reviewed product leaves the rolling chart."""
        key = (kind, product_id)
        current = next((row for row in self.records
                        if ranked_catalog.research_key(row) == key), None)
        if current is not None:
            return copy.deepcopy(current)
        link = next(row for row in self.links
                    if (row["source_type"], str(row["source_id"])) == key)
        brief = next((ROOT / "apps").rglob(link["brief_slug"] + ".md"))
        meta = yaml.safe_load(brief.read_text(encoding="utf-8").split("\n---\n", 1)[0][4:])
        aliases = [item for item in meta.get("chart_aliases", [])
                   if item.get("source_type") == kind
                   and str(item.get("source_id")) == product_id]
        # Copy a current record of the same OS so the fixture retains the
        # platform fields consumed by Markdown rendering. Its ranking is blank.
        record = copy.deepcopy(next(row for row in self.records
                                    if row["source_type"] == kind))
        record[ranked_catalog.IDENTITY_KEYS[kind]] = product_id
        record.update(name=aliases[0]["name"] if aliases else meta["title"],
                      store_url=link["identity_source"],
                      platform_evidence_url=link["identity_source"],
                      publisher=meta["vendor"], category=meta["category"],
                      country_ranks={})
        return record

    def check_link(self, kind, product_id, record_change=None, link_change=None):
        record = self.reviewed_record(kind, product_id)
        link = copy.deepcopy(next(row for row in self.links
                                  if (row["source_type"], str(row["source_id"])) == (kind, product_id)))
        if record_change:
            record_change(record)
        if link_change:
            link_change(link)
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "research.yml"
            source.write_text(yaml.safe_dump({"reviewed_utc": "2026-12-10T14:09:47Z",
                                              "links": [link]}), encoding="utf-8")
            with patch.object(ranked_catalog, "RESEARCH_LINKS", source):
                return ranked_catalog.research_links([record])

    def test_locale_and_slug_drift_preserve_same_store_product(self):
        windows = ("windows", "9NTXR16HNW1T")
        macos = ("macos", "462054704")
        self.assertIn(windows, self.check_link(*windows, record_change=lambda row: row.update(
            store_url="https://www.microsoft.com/de-de/p/power-bi-new-label/9ntxr16hnw1t")))
        self.assertIn(macos, self.check_link(*macos, record_change=lambda row: row.update(
            store_url="https://apps.apple.com/de/app/word-neuer-name/id462054704")))

    def test_reviewed_alias_can_span_locale_drift_with_unchanged_title(self):
        key = ("windows", "9WZDNCRFJCTK")
        self.assertIn(key, self.check_link(*key, record_change=lambda row: row.update(
            store_url="https://www.microsoft.com/de-de/p/autocad-neuer-slug/9wzdncrfjctk")))

    def test_changed_chart_title_is_demoted_until_alias_review(self):
        key = ("macos", "897118787")
        links = self.check_link(*key, record_change=lambda row: row.update(
            name="Shazam: Musikerkennung",
            store_url="https://apps.apple.com/de/app/shazam-musikerkennung/id897118787"))
        self.assertNotIn(key, links)
        record = self.reviewed_record(*key)
        record["name"] = "Shazam: Musikerkennung"
        self.assertIn("status: in-progress", ranked_catalog.markdown(record, "2026-12-22T00:00:00Z", links))

    def test_exact_new_title_and_store_alias_can_restore_completion(self):
        key = ("macos", "897118787")
        record = self.reviewed_record(*key)
        record["name"] = "Shazam: Musikerkennung"
        record["store_url"] = "https://apps.apple.com/de/app/shazam-musikerkennung/id897118787"
        link = copy.deepcopy(next(row for row in self.links
                                  if (row["source_type"], str(row["source_id"])) == key))
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            brief = root / "apps/music/shazam-mac.md"
            brief.parent.mkdir(parents=True)
            raw = (ROOT / "apps/music/shazam-mac.md").read_text(encoding="utf-8")
            front, body = raw.split("\n---\n", 1)
            meta = yaml.safe_load(front[4:])
            meta["chart_aliases"] = [{"source_type": "macos", "source_id": key[1],
                                      "name": record["name"],
                                      "identity_source": record["store_url"],
                                      "corroboration_source":
                                      "https://itunes.apple.com/lookup?id=897118787&country=de",
                                      "scope_note": "Reviewed exact Mac App Store product and localized title."}]
            brief.write_text("---\n" + yaml.safe_dump(meta, sort_keys=False)
                             + "---\n" + body, encoding="utf-8")
            source = root / "research.yml"
            source.write_text(yaml.safe_dump({"reviewed_utc": "2026-12-10T14:09:47Z",
                                              "links": [link]}), encoding="utf-8")
            with patch.object(ranked_catalog, "ROOT", root), patch.object(
                    ranked_catalog, "RESEARCH_LINKS", source):
                self.assertIn(key, ranked_catalog.research_links([record]))
                # A newly localized title must be reviewed against its current
                # listing; reusing the old listing URL is not enough.
                meta["chart_aliases"][0]["identity_source"] = link["identity_source"]
                brief.write_text("---\n" + yaml.safe_dump(meta, sort_keys=False)
                                 + "---\n" + body, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "brief lacks product"):
                    ranked_catalog.research_links([record])

    def test_dormant_link_does_not_promote_a_current_card(self):
        key = ("macos", "897118787")
        link = copy.deepcopy(next(row for row in self.links
                                  if (row["source_type"], str(row["source_id"])) == key))
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "research.yml"
            source.write_text(yaml.safe_dump({"reviewed_utc": "2026-12-10T14:09:47Z",
                                              "links": [link]}), encoding="utf-8")
            with patch.object(ranked_catalog, "RESEARCH_LINKS", source):
                self.assertEqual(ranked_catalog.research_links([]), {})
                link["identity_source"] = "https://apps.apple.com/us/app/shazam/id123456789"
                source.write_text(yaml.safe_dump({"reviewed_utc": "2026-12-10T14:09:47Z",
                                                  "links": [link]}), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "mismatched product identity"):
                    ranked_catalog.research_links([])

    def test_macos_guarded_image_can_use_context_only_source_path(self):
        key = ("macos", "897118787")
        record = self.reviewed_record(*key)
        link = copy.deepcopy(next(row for row in self.links
                                  if (row["source_type"], str(row["source_id"])) == key))
        image = "/Applications/Shazam.app/Contents/MacOS/Shazam"
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            brief = root / "apps/music/shazam-mac.md"
            brief.parent.mkdir(parents=True)
            front, body = (ROOT / "apps/music/shazam-mac.md").read_text(
                encoding="utf-8").split("\n---\n", 1)
            meta = yaml.safe_load(front[4:])
            # Keep this test about path evidence even when the live chart title
            # changes locale; title drift has its own tests above.
            record["name"] = meta["title"]
            meta["platform_indicators"]["macOS"] = {
                "processes": [{"value": "Shazam", "detect": True,
                               "source": "https://example.org/observed-image",
                               "image_path_guard": image}],
                "paths": [{"value": image, "detect": False,
                           "source": "https://example.org/observed-image"}],
            }
            def save_brief():
                brief.write_text("---\n" + yaml.safe_dump(meta, sort_keys=False)
                                 + "---\n" + body, encoding="utf-8")
            save_brief()
            source = root / "research.yml"
            source.write_text(yaml.safe_dump({"reviewed_utc": "2026-12-10T14:09:47Z",
                                              "links": [link]}), encoding="utf-8")
            with patch.object(ranked_catalog, "ROOT", root), patch.object(
                    ranked_catalog, "RESEARCH_LINKS", source):
                self.assertIn(key, ranked_catalog.research_links([record]))
                meta["platform_indicators"]["macOS"]["processes"][0].pop("image_path_guard")
                save_brief()
                with self.assertRaisesRegex(ValueError, "brief lacks product"):
                    ranked_catalog.research_links([record])

    def test_wrong_current_store_host_type_or_id_is_rejected(self):
        key = ("windows", "9NTXR16HNW1T")
        for bad_url in (
            "https://www.microsoft.com/en-us/p/power-bi/9ntxr16hnw1x",
            "https://www.microsoft.com.evil.example/en-us/p/power-bi/9ntxr16hnw1t",
            "https://www.microsoft.com/en-us/store/power-bi/9ntxr16hnw1t",
            "https://www.microsoft.com/en-us/p/%2fsecret/9ntxr16hnw1t",
        ):
            with self.subTest(bad_url=bad_url), self.assertRaisesRegex(ValueError, "current Store URL"):
                self.check_link(*key, record_change=lambda row: row.update(store_url=bad_url))

    def test_wrong_pinned_host_type_or_id_is_rejected_even_if_dormant(self):
        key = ("macos", "897118787")
        for bad_url in (
            "https://apps.apple.com/us/app/shazam/id897118788",
            "https://apps.apple.com.evil.example/us/app/shazam/id897118787",
            "https://apps.apple.com/us/other/shazam/id897118787",
            "http://apps.apple.com/us/app/shazam/id897118787",
        ):
            with self.subTest(bad_url=bad_url), self.assertRaisesRegex(ValueError, "mismatched product identity"):
                self.check_link(*key, link_change=lambda link: link.update(identity_source=bad_url))


if __name__ == "__main__":
    unittest.main()
