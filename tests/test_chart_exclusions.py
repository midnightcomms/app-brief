"""Exact-source chart exclusions survive selection and block publication."""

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
from refresh_rankings import desktop_snapshot  # noqa: E402


class ChartExclusionsTest(unittest.TestCase):
    def setUp(self):
        self.sources = {
            kind: json.loads((ROOT / "data" / "rankings" / f"{kind}.json").read_text(encoding="utf-8"))
            for kind in ("windows", "macos", "linux")
        }
        self.original = yaml.safe_load((ROOT / "data" / "chart_exclusions.yml").read_text(encoding="utf-8"))

    def test_selected_cards_exclude_reviewed_exact_ids_and_keep_one_thousand(self):
        excluded = ranked_catalog.load_exclusions(self.sources)
        self.assertEqual(len(excluded), len(self.original["exclusions"]))
        snapshot = desktop_snapshot("2026-12-10T13:08:05Z", **self.sources)
        selected = {(r["source_type"], str(r[ranked_catalog.IDENTITY_KEYS[r["source_type"]]]))
                    for r in snapshot["applications"]}
        self.assertEqual(len(snapshot["applications"]), 1000)
        self.assertFalse(selected & set(excluded))
        ranked_catalog.load()

    def test_mismatched_publisher_and_store_id_fail_closed(self):
        # An exclusion may leave today's source snapshot. Reinsert its reviewed
        # source identity locally so the publisher drift check is exercised.
        excluded = self.original["exclusions"][0]
        sources = json.loads(json.dumps(self.sources))
        kind = excluded["source_type"]
        sources[kind]["applications"].append({
            ranked_catalog.IDENTITY_KEYS[kind]: str(excluded["source_id"]),
            "name": excluded["name"],
            "publisher": excluded["publisher"],
            "store_url": excluded["store_url"],
        })
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "exclusions.yml"
            payload = json.loads(json.dumps(self.original))
            payload["exclusions"][0]["publisher"] = "Other Publisher"
            path.write_text(yaml.safe_dump(payload), encoding="utf-8")
            with patch.object(ranked_catalog, "EXCLUSIONS", path):
                with self.assertRaisesRegex(ValueError, "exact source identity changed"):
                    ranked_catalog.load_exclusions(sources)

            payload = json.loads(json.dumps(self.original))
            payload["exclusions"][0]["store_url"] = "https://www.microsoft.com/en-us/p/wrong/9AAAAAAAAAAA"
            path.write_text(yaml.safe_dump(payload), encoding="utf-8")
            with patch.object(ranked_catalog, "EXCLUSIONS", path):
                with self.assertRaisesRegex(ValueError, "store URL does not identify exact product"):
                    ranked_catalog.load_exclusions(sources)

    def test_invalid_or_future_review_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "exclusions.yml"
            payload = json.loads(json.dumps(self.original))
            payload["exclusions"][0]["reviewed_utc"] = "2999-01-01T00:00:00Z"
            path.write_text(yaml.safe_dump(payload), encoding="utf-8")
            with patch.object(ranked_catalog, "EXCLUSIONS", path):
                with self.assertRaisesRegex(ValueError, "future or non-UTC"):
                    ranked_catalog.load_exclusions(self.sources)

    def test_new_exclusion_rejects_existing_selected_chart(self):
        selected = json.loads((ROOT / "data" / "rankings" / "desktop.json").read_text(encoding="utf-8"))["applications"][0]
        kind = selected["source_type"]
        product_id = str(selected[ranked_catalog.IDENTITY_KEYS[kind]])
        entry = {
            "source_type": kind,
            "source_id": product_id,
            "name": selected["name"],
            "publisher": selected["publisher"],
            "store_url": selected["store_url"],
            "reason_code": "non-application",
            "reason": "Regression test: this selected record must be removed before publication.",
            "evidence_urls": [selected["store_url"]],
            "reviewed_utc": "2026-12-10T13:08:05Z",
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "exclusions.yml"
            payload = json.loads(json.dumps(self.original))
            payload["exclusions"].append(entry)
            path.write_text(yaml.safe_dump(payload), encoding="utf-8")
            with patch.object(ranked_catalog, "EXCLUSIONS", path):
                with self.assertRaisesRegex(ValueError, "excluded exact store identity is still selected"):
                    ranked_catalog.load()


if __name__ == "__main__":
    unittest.main()
