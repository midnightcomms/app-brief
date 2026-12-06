"""Research queue preserves chart identity and makes pending work explicit."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from research_queue import queue  # noqa: E402
from ranked_catalog import category_slug, load, path_for, research_links  # noqa: E402


class ResearchQueueTest(unittest.TestCase):
    def test_remote_access_category_alias_uses_one_folder_and_filter(self):
        record = {"source_type": "linux", "app_id": "dev.lizardbyte.app.Sunshine",
                  "category": "RemoteAccess"}
        self.assertEqual(category_slug(record["category"]), "remote-access")
        self.assertEqual(path_for(record).parent.name, "remote-access")
        self.assertEqual(category_slug("Remote access"), "remote-access")

    def test_all_pending_cards_have_source_and_next_step(self):
        items = queue()
        _, records = load()
        linked = research_links(records)
        self.assertEqual(len(items), 1000 - len(linked))
        self.assertEqual(len({(item["source_type"], item["source_id"]) for item in items}), len(items))
        self.assertTrue(all(item["identity_url"].startswith("https://") and
                            item["platform_evidence_url"].startswith("https://") and
                            item["next_step"] for item in items))
        self.assertFalse(any(item["name"] in {"Microsoft Word", "Microsoft Excel", "Microsoft PowerPoint", "Discord", "LibreOffice", "Google Chrome", "Visual Studio Code", "Firefox", "VLC", "RustDesk", "Microsoft Edge", "Signal Desktop", "AnyDesk", "Postman"}
                             for item in items))


if __name__ == "__main__":
    unittest.main()
