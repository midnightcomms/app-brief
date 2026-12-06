"""Research queue preserves chart identity and makes pending work explicit."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from research_queue import queue  # noqa: E402


class ResearchQueueTest(unittest.TestCase):
    def test_all_pending_cards_have_source_and_next_step(self):
        items = queue()
        self.assertEqual(len(items), 995)
        self.assertEqual(len({(item["source_type"], item["source_id"]) for item in items}), 995)
        self.assertTrue(all(item["identity_url"].startswith("https://") and
                            item["platform_evidence_url"].startswith("https://") and
                            item["next_step"] for item in items))
        self.assertFalse(any(item["name"] in {"Microsoft Word", "Microsoft Excel", "Microsoft PowerPoint", "Discord", "LibreOffice"}
                             for item in items))


if __name__ == "__main__":
    unittest.main()
