"""Curated OS groups must preserve exact desktop store identities."""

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

import chart_groups  # noqa: E402


class ChartGroupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        current = json.loads((ROOT / "data" / "rankings" / "desktop.json")
                             .read_text(encoding="utf-8"))["applications"]
        cls.payload = yaml.safe_load(chart_groups.GROUPS.read_text(encoding="utf-8"))
        by_key = {(record["source_type"],
                   str(record[chart_groups.IDENTITY_KEYS[record["source_type"]]])): record
                  for record in current}
        cls.records = []
        for group in cls.payload["groups"]:
            for member in group["members"]:
                kind, product_id = member["source_type"], str(member["source_id"])
                cls.records.append(copy.deepcopy(by_key.get((kind, product_id), {
                    "source_type": kind,
                    chart_groups.IDENTITY_KEYS[kind]: product_id,
                    "supported_os": [chart_groups.OS_NAMES[kind]],
                    "store_url": member["identity_source"],
                })))

    def load_mutated(self, change, linked=None):
        payload = copy.deepcopy(self.payload)
        change(payload)
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "groups.yml"
            source.write_text(yaml.safe_dump(payload), encoding="utf-8")
            with patch.object(chart_groups, "GROUPS", source):
                return chart_groups.load_groups(self.records, linked or {})

    def selected_keys(self, records=None):
        return {(record["source_type"], str(record[chart_groups.IDENTITY_KEYS[record["source_type"]]]))
                for record in (records if records is not None else self.records)}

    def active_source_groups(self, records=None):
        selected = self.selected_keys(records)
        return [group for group in self.payload["groups"]
                if all((member["source_type"], str(member["source_id"])) in selected
                       for member in group["members"])]

    def test_exact_groups_preserve_original_chart_records(self):
        groups, by_member = chart_groups.load_groups(self.records, {})
        self.assertEqual([group["slug"] for group in groups],
                         [group["slug"] for group in self.active_source_groups()])
        self.assertEqual(len(by_member),
                         sum(len(group["members"]) for group in self.active_source_groups()))
        self.assertEqual(set(by_member),
                         {(member["source_type"], str(member["source_id"]))
                          for group in self.active_source_groups() for member in group["members"]})
        self.assertTrue(groups)
        self.assertNotIn(("windows", "9PFGJ25JL6X3"), by_member)
        self.assertNotIn(("macos", "1446785996"), by_member)
        self.assertNotIn(("windows", "9NBLGGH4RSD8"), by_member)
        self.assertNotIn(("linux", "cc.arduino.IDE2"), by_member)
        for group in groups:
            keys = [(record["source_type"],
                     str(record[chart_groups.IDENTITY_KEYS[record["source_type"]]]))
                    for record in group["members"]]
            self.assertEqual(len(keys), 2)
            self.assertIs(by_member[keys[0]], by_member[keys[1]])
            self.assertEqual({record["supported_os"][0] for record in group["members"]},
                             {chart_groups.OS_NAMES[key[0]] for key in keys})
        for key, group in by_member.items():
            self.assertIn(group, groups)
            self.assertTrue(any(record is original for record in group["members"]
                                for original in self.records))
            self.assertTrue(any(record["source_type"] == key[0] and
                                str(record[chart_groups.IDENTITY_KEYS[key[0]]]) == key[1]
                                for record in group["members"]))

    def test_wrong_store_url_or_id_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "mismatched product identity"):
            self.load_mutated(lambda data: data["groups"][0]["members"][0]
                              .update(identity_source="https://www.microsoft.com/en-us/p/other/9mwf2dws5z9x"))
        with self.assertRaisesRegex(ValueError, "mismatched product identity"):
            self.load_mutated(lambda data: data["groups"][0]["members"][0]
                              .update(source_id="9MWF2DWS5Z9X"))

    def test_locale_change_keeps_same_store_group(self):
        active = self.active_source_groups()
        group = next(group for group in active
                     if any(member["source_type"] == "macos" for member in group["members"]))
        mac_id = next(str(member["source_id"]) for member in group["members"]
                      if member["source_type"] == "macos")
        records = copy.deepcopy(self.records)
        mac = next(record for record in records if record.get("app_store_id") == mac_id)
        mac["store_url"] = f"https://apps.apple.com/de/app/locale-renamed/id{mac_id}"
        groups, by_member = chart_groups.load_groups(records, {})
        self.assertEqual([item["slug"] for item in groups], [item["slug"] for item in active])
        self.assertEqual(by_member[("macos", mac_id)]["slug"], group["slug"])

    def test_dropped_storefront_leaves_group_dormant(self):
        active = self.active_source_groups()
        group = next(group for group in active
                     if any(member["source_type"] == "macos" for member in group["members"]))
        mac_id = next(str(member["source_id"]) for member in group["members"]
                      if member["source_type"] == "macos")
        records = [record for record in self.records
                   if record.get("app_store_id") != mac_id]
        groups, by_member = chart_groups.load_groups(records, {})
        self.assertEqual(len(groups), len(active) - 1)
        self.assertNotIn(group["slug"], {item["slug"] for item in groups})
        for member in group["members"]:
            self.assertNotIn((member["source_type"], str(member["source_id"])), by_member)
        payload = copy.deepcopy(self.payload)
        dormant = next(item for item in payload["groups"] if item["slug"] == group["slug"])
        mac_member = next(member for member in dormant["members"] if member["source_type"] == "macos")
        mac_member["identity_source"] = f"https://apps.apple.com/us/app/impostor/id{int(mac_id) + 1}"
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "groups.yml"
            source.write_text(yaml.safe_dump(payload), encoding="utf-8")
            with patch.object(chart_groups, "GROUPS", source):
                with self.assertRaisesRegex(ValueError, "mismatched product identity"):
                    chart_groups.load_groups(records, {})

    def test_duplicate_membership_is_rejected(self):
        def duplicate(data):
            data["groups"][1]["members"] = copy.deepcopy(data["groups"][0]["members"])
        with self.assertRaisesRegex(ValueError, "duplicate membership"):
            self.load_mutated(duplicate)

    def test_two_storefronts_for_same_os_are_rejected(self):
        def duplicate_os(data):
            data["groups"][0]["members"].append(copy.deepcopy(data["groups"][1]["members"][0]))
        with self.assertRaisesRegex(ValueError, "multiple members for one OS"):
            self.load_mutated(duplicate_os)

    def test_completed_chart_is_rejected(self):
        group = next(group for group in self.active_source_groups()
                     if any(member["source_type"] == "macos" for member in group["members"]))
        mac_id = next(str(member["source_id"]) for member in group["members"]
                      if member["source_type"] == "macos")
        with self.assertRaisesRegex(ValueError, "completed chart"):
            chart_groups.load_groups(self.records, {("macos", mac_id): {"brief_slug": group["slug"]}})

    def test_evidence_and_scope_are_required(self):
        with self.assertRaisesRegex(ValueError, "identity evidence"):
            self.load_mutated(lambda data: data["groups"][0]
                              .update(identity_evidence="http://www.todoist.com/downloads"))
        with self.assertRaisesRegex(ValueError, "corroboration or scope"):
            self.load_mutated(lambda data: data["groups"][0]["members"][0]
                              .update(corroboration_source="javascript:alert(1)"))
        with self.assertRaisesRegex(ValueError, "corroboration or scope"):
            self.load_mutated(lambda data: data["groups"][0]["members"][0]
                              .update(scope_note=""))

    def test_first_party_sources_are_pinned_to_product_hosts(self):
        def change_thunderbird_github(data, source):
            group = next(item for item in data["groups"]
                         if item["slug"] == "thunderbird-esr")
            member = next(item for item in group["members"]
                          if item["corroboration_source"].startswith("https://github.com/"))
            member["corroboration_source"] = source

        with self.assertRaisesRegex(ValueError, "first-party identity source"):
            self.load_mutated(lambda data: data["groups"][0]
                              .update(identity_evidence="https://unrelated.example/claim"))
        with self.assertRaisesRegex(ValueError, "first-party identity source"):
            self.load_mutated(lambda data: data["groups"][0]
                              .update(identity_evidence="https://todoist.com.evil.example/downloads"))
        with self.assertRaisesRegex(ValueError, "first-party corroboration"):
            self.load_mutated(lambda data: data["groups"][0]["members"][0]
                              .update(corroboration_source="https://unrelated.example/claim"))
        with self.assertRaisesRegex(ValueError, "first-party corroboration"):
            self.load_mutated(lambda data: change_thunderbird_github(
                data, "https://github.com/thunderbird/unrelated/blob/main/settings.py"))
        with self.assertRaisesRegex(ValueError, "first-party corroboration"):
            self.load_mutated(lambda data: change_thunderbird_github(
                data, "https://github.com/thunderbird/thunderbird-website/../other"))
        with self.assertRaisesRegex(ValueError, "identity evidence"):
            self.load_mutated(lambda data: data["groups"][0]
                              .update(identity_evidence="https://todoist.com:bad/downloads"))

    def test_unsafe_slug_or_category_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unsafe or duplicate"):
            self.load_mutated(lambda data: data["groups"][0]
                              .update(slug="../todoist"))
        with self.assertRaisesRegex(ValueError, "unsafe or duplicate"):
            self.load_mutated(lambda data: data["groups"][0]
                              .update(category="<script>"))

    def test_duplicate_yaml_key_is_rejected_before_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "groups.yml"
            raw = chart_groups.GROUPS.read_text(encoding="utf-8")
            source.write_text(raw.replace("  title: ",
                                          "  title: Impostor\n  title: ", 1),
                              encoding="utf-8")
            with patch.object(chart_groups, "GROUPS", source):
                with self.assertRaisesRegex(ValueError, "duplicate YAML key"):
                    chart_groups.load_groups(self.records, {})


if __name__ == "__main__":
    unittest.main()
