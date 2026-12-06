"""Product-family cards must not merge web and endpoint brief evidence."""

from __future__ import annotations

import copy
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import brief_groups  # noqa: E402


class BriefGroupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.found = []
        for source in (ROOT / "apps").rglob("*.md"):
            raw = source.read_text(encoding="utf-8")
            frontmatter, body = raw.split("\n---\n", 1)
            cls.found.append((yaml.safe_load(frontmatter[4:]), body))
        cls.payload = yaml.safe_load(brief_groups.GROUPS.read_text(encoding="utf-8"))

    def load_mutated(self, change, found=None):
        payload = copy.deepcopy(self.payload)
        change(payload)
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "groups.yml"
            source.write_text(yaml.safe_dump(payload), encoding="utf-8")
            with patch.object(brief_groups, "GROUPS", source):
                return brief_groups.load_groups(self.found if found is None else found)

    def test_exact_groups_preserve_original_brief_tuples(self):
        groups, by_slug = brief_groups.load_groups(self.found)
        self.assertEqual([group["slug"] for group in groups], ["chatgpt", "claude"])
        self.assertEqual(set(by_slug),
                         {"chatgpt", "chatgpt-windows", "chatgpt-macos",
                          "claude", "claude-desktop-windows", "claude-desktop-macos"})
        for group in groups:
            self.assertEqual([member[0].get("presence_mode", "endpoint") for member in group["members"]],
                             ["web", "endpoint", "endpoint"])
            self.assertEqual({item['name'] for member, _ in group['members']
                              if member.get('presence_mode', 'endpoint') == 'endpoint'
                              for item in member['supported_os']},
                             {'Windows', 'macOS'})
            self.assertTrue(all(any(member is original for original in self.found)
                                for member in group["members"]))
            for member in group["members"]:
                self.assertIs(by_slug[member[0]["slug"]], group)

    def test_mismatched_title_vendor_category_or_website_is_rejected(self):
        for field, value in (("title", "ChatGPT Classic"), ("vendor", "OtherCo"),
                             ("category", "utilities"), ("website", "https://example.org/")):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "mismatched brief identity"):
                self.load_mutated(lambda data: data["groups"][0]["members"][0].update({field: value}))

    def test_web_and_endpoint_scopes_cannot_swap(self):
        with self.assertRaisesRegex(ValueError, "mismatched presence mode"):
            self.load_mutated(lambda data: data["groups"][0]["members"][0]
                              .update(presence_mode="endpoint"))

    def test_unknown_or_duplicate_brief_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown source brief"):
            self.load_mutated(lambda data: data["groups"][0]["members"][0]
                              .update(slug="not-a-brief"))
        def duplicate(data):
            extra = copy.deepcopy(data["groups"][0])
            extra["slug"] = "chatgpt-copy"
            data["groups"].append(extra)
        with self.assertRaisesRegex(ValueError, "duplicate or mismatched brief identity"):
            self.load_mutated(duplicate)

    def test_first_party_https_evidence_must_be_cited_by_brief(self):
        with self.assertRaisesRegex(ValueError, "identity evidence"):
            self.load_mutated(lambda data: data["groups"][0]
                              .update(identity_evidence="http://help.openai.com/"))
        with self.assertRaisesRegex(ValueError, "outside first-party hosts"):
            self.load_mutated(lambda data: data["groups"][0]
                              .update(identity_evidence="https://example.org/brand"))
        with self.assertRaisesRegex(ValueError, "member evidence"):
            self.load_mutated(lambda data: data["groups"][0]["members"][0]
                              .update(identity_source="https://chatgpt.com/not-in-brief"))

    def test_unsafe_category_and_duplicate_yaml_key_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "unsafe or duplicate"):
            self.load_mutated(lambda data: data["groups"][0].update(category="../ai-tools"))
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "groups.yml"
            raw = brief_groups.GROUPS.read_text(encoding="utf-8")
            source.write_text(raw.replace("  title: ChatGPT\n",
                                          "  title: Impostor\n  title: ChatGPT\n", 1),
                              encoding="utf-8")
            with patch.object(brief_groups, "GROUPS", source):
                with self.assertRaisesRegex(ValueError, "duplicate YAML key"):
                    brief_groups.load_groups(self.found)


if __name__ == "__main__":
    unittest.main()
