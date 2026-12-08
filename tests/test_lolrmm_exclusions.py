"""Reviewed LOLRMM exclusions stay tied to an exact source identity."""

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import lolrmm_sources  # noqa: E402


class LolrmmExclusionsTest(unittest.TestCase):
    def test_requires_exact_unreviewed_source_identity(self):
        record = {"name": "Sample Lead", "brief_slug": None,
                  "source_urls": ["https://lolrmm.io/tools/sample-lead/"]}
        exclusion = {"source_url": record["source_urls"][0], "name": record["name"],
                     "reason": "Product identity could not be independently established.",
                     "checked_urls": ["https://example.org/product"],
                     "reviewed_utc": "2026-12-08T22:00:00Z"}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "exclusions.yml"
            path.write_text(yaml.safe_dump({"version": 1, "exclusions": [exclusion]}), encoding="utf-8")
            with patch.object(lolrmm_sources, "EXCLUSIONS", path):
                self.assertEqual(lolrmm_sources.load_exclusions([record])[record["source_urls"][0]], exclusion)
                with self.assertRaises(ValueError):
                    lolrmm_sources.load_exclusions([{**record, "brief_slug": "reviewed-product"}])
                with self.assertRaises(ValueError):
                    lolrmm_sources.load_exclusions([{**record, "name": "Different Product"}])

    def test_admission_requires_independent_exact_identity(self):
        record = {"name": "Reviewed Lead", "brief_slug": None,
                  "source_urls": ["https://lolrmm.io/tools/reviewed-lead/"]}
        admission = {"source_url": record["source_urls"][0], "name": record["name"],
                     "evidence_url": "https://example.org/reviewed-product",
                     "evidence_party": "third-party",
                     "scope": "Independent vendor page identifies the exact product family.",
                     "reviewed_utc": "2026-12-08T22:00:00Z"}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "admissions.yml"
            with patch.object(lolrmm_sources, "ADMISSIONS", path):
                path.write_text(yaml.safe_dump({"version": 1, "admissions": [admission]}), encoding="utf-8")
                self.assertEqual(lolrmm_sources.load_admissions([record])[record["source_urls"][0]], admission)
                with self.assertRaises(ValueError):
                    lolrmm_sources.load_admissions([{**record, "name": "Different Product"}])
                admission["evidence_url"] = record["source_urls"][0]
                path.write_text(yaml.safe_dump({"version": 1, "admissions": [admission]}), encoding="utf-8")
                with self.assertRaises(ValueError):
                    lolrmm_sources.load_admissions([record])

    def test_raw_new_source_stays_hidden_until_identity_review(self):
        record = {"name": "New Feed Row", "brief_slug": None,
                  "source_urls": ["https://lolrmm.io/tools/new-feed-row/"]}
        url = record["source_urls"][0]
        self.assertFalse(lolrmm_sources.source_visible(record, {}, {}))
        self.assertTrue(lolrmm_sources.source_visible(record, {url: {}}, {}))
        self.assertFalse(lolrmm_sources.source_visible(record, {url: {}}, {url: {}}))
        self.assertTrue(lolrmm_sources.source_visible({**record, "brief_slug": "reviewed"}, {}, {}))


if __name__ == "__main__":
    unittest.main()
