"""Research queue preserves chart identity and makes pending work explicit."""

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from research_queue import queue  # noqa: E402
from ranked_catalog import category_slug, load, path_for, research_links  # noqa: E402
from chart_groups import load_groups  # noqa: E402
from chart_brief_identity import load_links as load_chart_identity_links  # noqa: E402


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
        groups, group_members = load_groups(records, linked)
        identity_links = load_chart_identity_links(records, linked, group_members)
        identity_by_brief = {}
        for link in identity_links.values():
            identity_by_brief.setdefault(link["brief_slug"], []).append(link)
        identity_duplicates = sum(len(links) - 1 for links in identity_by_brief.values()
                                  if len(links) > 1 and
                                  len({link["source_type"] for link in links}) == len(links))
        self.assertEqual(len(items), 1000 - len(linked)
                         - sum(len(group["members"]) - 1 for group in groups)
                         - identity_duplicates)
        identities = [(identity["source_type"], identity["source_id"])
                      for item in items for identity in item["identities"]]
        self.assertEqual(len(identities), 1000 - len(linked))
        self.assertEqual(len(set(identities)), len(identities))
        self.assertTrue(set(identities).isdisjoint(linked))
        self.assertTrue(all(item["identity_url"].startswith("https://") and
                            item["platform_evidence_url"].startswith("https://") and
                            item["next_step"] for item in items))
        self.assertTrue(all(len(item["identities"]) == len(item["supported_os"])
                            for item in items))
        scratch_windows = ("windows", "9PFGJ25JL6X3")
        self.assertIn(scratch_windows, linked)
        self.assertNotIn(scratch_windows, identities)
        self.assertFalse(any(item["name"] in {"Microsoft Word", "Microsoft Excel", "Microsoft PowerPoint", "Discord", "LibreOffice", "Google Chrome", "Visual Studio Code", "Firefox", "VLC", "RustDesk", "Microsoft Edge", "Signal Desktop", "AnyDesk", "Postman"}
                             for item in items))

    def test_identity_only_os_group_has_one_research_task(self):
        # Exercise the grouping behavior independently of which rolling chart
        # identities have since advanced to completed research.
        records = [
            {"source_type": "windows", "store_id": "9NSGM705MQWC",
             "name": "WPS Office", "publisher": "Kingsoft Office",
             "category": "Productivity", "supported_os": ["Windows"],
             "store_url": "https://www.microsoft.com/en-us/p/wps-office-pdf-word-excel-ppt-viewer-editor-uwp/9nsgm705mqwc",
             "platform_evidence_url": "https://www.microsoft.com/en-us/p/wps-office-pdf-word-excel-ppt-viewer-editor-uwp/9nsgm705mqwc"},
            {"source_type": "macos", "app_store_id": "1468073139",
             "name": "WPS Office", "publisher": "Kingsoft Office",
             "category": "Productivity", "supported_os": ["macOS"],
             "store_url": "https://apps.apple.com/us/app/wps-office-ai-doc-pdf-sheet/id1468073139",
             "platform_evidence_url": "https://apps.apple.com/us/app/wps-office-ai-doc-pdf-sheet/id1468073139"},
        ]
        identity_links = {(kind, source_id): {"brief_slug": "wps-office"}
                          for kind, source_id in (("windows", "9NSGM705MQWC"),
                                                  ("macos", "1468073139"))}
        brief = {"slug": "wps-office", "title": "WPS Office", "category": "productivity",
                 "vendor": "Kingsoft Office", "supported_os": [{"name": "Windows"}, {"name": "macOS"}],
                 "indicators": {"binaries": [], "paths": []}, "platform_indicators": {}}
        with (patch("research_queue.load", return_value=({}, records)),
              patch("research_queue.research_links", return_value={}),
              patch("research_queue.load_groups", return_value=([], {})),
              patch("research_queue.load_chart_identity_links", return_value=identity_links),
              patch("research_queue.brief_index", return_value={"wps office": brief})):
            items = queue()
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["group_slug"], "wps-office")
        self.assertEqual(items[0]["candidate_brief"], "wps-office")
        self.assertEqual({identity["source_type"] for identity in items[0]["identities"]},
                         {"windows", "macos"})


if __name__ == "__main__":
    unittest.main()
