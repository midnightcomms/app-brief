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
