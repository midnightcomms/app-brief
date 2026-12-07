"""Publisher history must not silently overwrite an earlier evidence record."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import catalog


class PublisherFactsTests(unittest.TestCase):
    def test_unverified_founding_year_renders_without_inventing_one(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "publishers.yml"
            path.write_text(
                "Example Project:\n  year: null\n  country: Not established\n"
                "  source: https://example.org/project\n  source_party: first-party\n"
                "  fact_scope: project\n"
            )
            with patch.object(catalog, "PUBLISHERS", path):
                facts = catalog.publisher_facts()
            page = catalog.profile_facts({"title": "Example", "vendor": "Example Project",
                                          "website": "https://example.org/",
                                          "cpe": {"status": "not-found", "identifiers": [],
                                                  "source": "https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Example"}}, facts)
            self.assertIn("Project started", page)
            self.assertIn("Not established", page)

    def test_duplicate_publisher_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "publishers.yml"
            path.write_text(
                "Acme:\n  year: 2000\n  country: United States\n"
                "  source: https://example.org/first\n  source_party: first-party\n"
                "Acme:\n  year: 2001\n  country: Canada\n"
                "  source: https://example.org/second\n  source_party: third-party\n"
            )
            with patch.object(catalog, "PUBLISHERS", path):
                with self.assertRaisesRegex(ValueError, "duplicate publisher facts for Acme"):
                    catalog.publisher_facts()


if __name__ == "__main__":
    unittest.main()
