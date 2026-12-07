"""Research queue preserves chart identity and makes pending work explicit."""

import sys
import unittest
from pathlib import Path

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
        self.assertTrue(all(item["identity_url"].startswith("https://") and
                            item["platform_evidence_url"].startswith("https://") and
                            item["next_step"] for item in items))
        self.assertTrue(all(len(item["identities"]) == len(item["supported_os"])
                            for item in items))
        scratch = [item for item in items if item["group_slug"] == "scratch"]
        self.assertEqual(len(scratch), 1)
        self.assertEqual({identity["source_type"] for identity in scratch[0]["identities"]},
                         {"windows", "macos"})
        wps = [item for item in items if item["group_slug"] == "wps-office"]
        self.assertEqual(len(wps), 1)
        self.assertEqual(wps[0]["candidate_brief"], "wps-office")
        self.assertEqual({identity["source_type"] for identity in wps[0]["identities"]},
                         {"windows", "macos"})
        self.assertFalse(any(item["name"] in {"Microsoft Word", "Microsoft Excel", "Microsoft PowerPoint", "Discord", "LibreOffice", "Google Chrome", "Visual Studio Code", "Firefox", "VLC", "RustDesk", "Microsoft Edge", "Signal Desktop", "AnyDesk", "Postman"}
                             for item in items))


if __name__ == "__main__":
    unittest.main()
