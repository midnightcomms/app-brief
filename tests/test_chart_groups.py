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
        cls.records = json.loads((ROOT / "data" / "rankings" / "desktop.json")
                                 .read_text(encoding="utf-8"))["applications"]
        cls.payload = yaml.safe_load(chart_groups.GROUPS.read_text(encoding="utf-8"))

    def load_mutated(self, change, linked=None):
        payload = copy.deepcopy(self.payload)
        change(payload)
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "groups.yml"
            source.write_text(yaml.safe_dump(payload), encoding="utf-8")
            with patch.object(chart_groups, "GROUPS", source):
                return chart_groups.load_groups(self.records, linked or {})

    def test_exact_groups_preserve_original_chart_records(self):
        groups, by_member = chart_groups.load_groups(self.records, {})
        self.assertEqual([group["slug"] for group in groups],
                         ["todoist", "keeper-password-manager", "planner-5d", "myfaba-desktop",
                          "thunderbird-esr", "vpn-super-unlimited"])
        self.assertEqual(len(by_member), 12)
        self.assertEqual({record["supported_os"][0] for record in groups[0]["members"]},
                         {"Windows", "macOS"})
        self.assertNotIn(("windows", "9PFGJ25JL6X3"), by_member)
        self.assertNotIn(("macos", "1446785996"), by_member)
        self.assertIs(by_member[("windows", "9PM5VM1S3VMQ")],
                      by_member[("linux", "org.mozilla.thunderbird_esr")])
        self.assertIs(by_member[("windows", "9P7D7LLZGVC0")], by_member[("macos", "6444276264")])
        self.assertNotIn(("windows", "9NBLGGH4RSD8"), by_member)
        self.assertNotIn(("linux", "cc.arduino.IDE2"), by_member)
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
        records = copy.deepcopy(self.records)
        mac = next(record for record in records if record.get("app_store_id") == "585829637")
        mac["store_url"] = "https://apps.apple.com/de/app/todoist-aufgaben/id585829637"
        groups, by_member = chart_groups.load_groups(records, {})
        self.assertEqual(len(groups), 6)
        self.assertEqual(by_member[("macos", "585829637")]["slug"], "todoist")

    def test_dropped_storefront_leaves_group_dormant(self):
        records = [record for record in self.records
                   if record.get("app_store_id") != "414781829"]
        groups, by_member = chart_groups.load_groups(records, {})
        self.assertEqual(len(groups), 5)
        self.assertNotIn(("windows", "9N040SRQ0S8C"), by_member)
        self.assertNotIn(("macos", "414781829"), by_member)
        payload = copy.deepcopy(self.payload)
        payload["groups"][1]["members"][1]["identity_source"] = \
            "https://apps.apple.com/us/app/impostor/id414781828"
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
        with self.assertRaisesRegex(ValueError, "completed chart"):
            chart_groups.load_groups(self.records, {("macos", "585829637"): {"brief_slug": "todoist"}})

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
            self.load_mutated(lambda data: data["groups"][4]["members"][0]
                              .update(corroboration_source="https://github.com/thunderbird/unrelated/blob/main/settings.py"))
        with self.assertRaisesRegex(ValueError, "first-party corroboration"):
            self.load_mutated(lambda data: data["groups"][4]["members"][0]
                              .update(corroboration_source="https://github.com/thunderbird/thunderbird-website/../other"))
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
            source.write_text(raw.replace("  title: Todoist\n",
                                          "  title: Impostor\n  title: Todoist\n", 1),
                              encoding="utf-8")
            with patch.object(chart_groups, "GROUPS", source):
                with self.assertRaisesRegex(ValueError, "duplicate YAML key"):
                    chart_groups.load_groups(self.records, {})


if __name__ == "__main__":
    unittest.main()
