"""Publication checks for the separate Asian desktop chart cohort."""

from __future__ import annotations

import copy
import html
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import asia_catalog  # noqa: E402
import catalog  # noqa: E402
import refresh_rankings  # noqa: E402


class AsiaCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.snapshot = json.loads(asia_catalog.SOURCE.read_text(encoding="utf-8"))

    def _load_modified(self, snapshot: dict) -> None:
        links = asia_catalog.research_links_for(self.snapshot["applications"])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "asia.json"
            path.write_text(json.dumps(snapshot), encoding="utf-8")
            with patch.object(asia_catalog, "SOURCE", path), patch.object(
                    asia_catalog, "research_links_for", return_value=links):
                asia_catalog.load()

    def test_fifty_product_scoped_desktop_identities_render(self) -> None:
        snapshot, records, links = asia_catalog.load()
        self.assertEqual(len(records), 50)
        self.assertEqual(set(snapshot["markets"]), set(asia_catalog.ASIA_COUNTRIES))
        self.assertEqual([record["position"] for record in records], list(range(1, 51)))
        self.assertEqual(len({(record["source_type"], record["source_id"])
                              for record in records}), 50)
        self.assertGreater(len(links), 0)

    def test_reviewed_link_survives_store_locale_change(self) -> None:
        records = copy.deepcopy(self.snapshot["applications"])
        record = next(item for item in records if item["source_id"] == "869223134")
        record["store_url"] = record["store_url"].replace("/kr/", "/jp/")
        links = asia_catalog.research_links_for(records)
        self.assertEqual(links[("macos", "869223134")]["brief_slug"], "kakaotalk")

    def test_dormant_base_link_still_completes_exact_asia_identity(self) -> None:
        key = ("macos", "539883307")
        base = json.loads(asia_catalog.BASE_SOURCE.read_text(encoding="utf-8"))
        self.assertNotIn(key, {(row["source_type"], str(row.get("app_store_id", "")))
                               for row in base["applications"]})
        links = asia_catalog.research_links_for(self.snapshot["applications"])
        self.assertEqual(links[key]["brief_slug"], "line")

    def test_reviewed_link_rejects_another_store_id(self) -> None:
        record = next(item for item in self.snapshot["applications"]
                      if item["source_id"] == "869223134")
        link = next(item for item in yaml.safe_load(
            asia_catalog.RESEARCH_LINKS.read_text(encoding="utf-8"))["links"]
            if str(item["source_id"]) == "869223134")
        changed = {**record, "store_url": record["store_url"].replace("id869223134", "id869223135")}
        with self.assertRaisesRegex(ValueError, "identity source differs"):
            asia_catalog._brief_link(changed, link)

    def test_reviewed_alias_accepts_same_id_with_different_store_locale(self) -> None:
        record = next(item for item in self.snapshot["applications"]
                      if item["source_id"] == "9PF4KZ2VN4W9")
        link = next(item for item in yaml.safe_load(
            (ROOT / "data" / "chart_research.yml").read_text(encoding="utf-8"))["links"]
            if str(item["source_id"]) == "9PF4KZ2VN4W9")
        self.assertEqual(asia_catalog._brief_link(record, link)["brief_slug"], "translucenttb")

    def test_reviewed_product_leaving_top_fifty_becomes_dormant(self) -> None:
        records = [item for item in self.snapshot["applications"]
                   if item["source_id"] != "869223134"]
        links = asia_catalog.research_links_for(records)
        self.assertNotIn(("macos", "869223134"), links)

    def test_inherited_link_rejects_different_store_product(self) -> None:
        records = copy.deepcopy(self.snapshot["applications"])
        record = next(item for item in records if item["source_id"] == "9PB2MZ1ZMB1S")
        record["store_url"] = record["store_url"].replace("9pb2mz1zmb1s", "9pb2mz1zmb1t")
        with self.assertRaisesRegex(ValueError, "inherited product ID differs"):
            asia_catalog.research_links_for(records)

    def test_duplicate_exact_store_identity_fails(self) -> None:
        snapshot = copy.deepcopy(self.snapshot)
        first = snapshot["applications"][0]
        second = snapshot["applications"][1]
        second["source_type"] = first["source_type"]
        second["source_id"] = first["source_id"]
        second["store_id"] = first["store_id"]
        second.pop("app_store_id", None)
        with self.assertRaisesRegex(ValueError, "duplicate or excluded"):
            self._load_modified(snapshot)

    def test_mobile_classification_cannot_enter_mac_cohort(self) -> None:
        snapshot = copy.deepcopy(self.snapshot)
        mac = next(record for record in snapshot["applications"]
                   if record["source_type"] == "macos")
        mac["platform_evidence"] = "software"
        with self.assertRaisesRegex(ValueError, "mac-software"):
            self._load_modified(snapshot)

    def test_localized_asia_title_is_searchable_on_reused_card(self) -> None:
        _, records, _ = asia_catalog.load()
        record = next(item for item in records if item["position"] == 37)
        card = ('<a class="card" data-regions="us" data-chart-os="macos" '
                'data-chart-completed-os="macos" data-chart-in-progress-os="" '
                'data-search="ai chatbot" data-updated="2026-12-01T00:00:00Z" '
                'data-chart="false"><small>Updated 2026-12-01T00:00:00Z · Brief</small></a>')
        rendered = html.unescape(catalog.add_asia_card_data(card, [(record, False)]))
        self.assertIn(record["name"].lower(), rendered)
        self.assertIn(record["publisher"].lower(), rendered)
        self.assertIn('data-asia-rank="37"', rendered)

    def test_mobile_mac_title_does_not_suppress_verified_windows_title(self) -> None:
        """Desktop verification must precede cross-store title deduplication."""
        windows = {}
        macos = {}
        products = {}
        for market_index, country in enumerate(asia_catalog.ASIA_COUNTRIES):
            win_rows = []
            mac_rows = []
            for rank in range(1, 51):
                product_id = f"9A{market_index * 50 + rank:010d}"
                name = ("Shared App" if country == "kr" and rank == 1 else
                        f"Desktop {country} {rank}")
                win_rows.append({"store_id": product_id, "name": name,
                                 "store_url": (f"https://www.microsoft.com/"
                                               f"{asia_catalog.ASIA_LOCALES[country]}/p/"
                                               f"{name.lower().replace(' ', '-')}/{product_id.lower()}"),
                                 "rank": rank})
                products[product_id] = {
                    "ProductId": product_id, "ProductKind": "Application",
                    "ProductFamily": "Apps", "Properties": {"Category": "Utilities"},
                    "LocalizedProperties": [{"ProductTitle": name,
                                             "PublisherName": "Test Publisher"}],
                    "DisplaySkuAvailabilities": [{"Sku": {"Properties": {
                        "Packages": [{"PlatformDependencies": [
                            {"PlatformName": "Windows.Desktop"}]}]}}}]}
                app_id = str(1000000 + market_index * 100 + rank)
                mac_rows.append({"app_store_id": app_id,
                                 "name": "Shared App" if country == "jp" and rank == 1
                                         else f"Mobile {country} {rank}",
                                 "publisher": "Test Publisher", "category": "Utilities",
                                 "store_url": f"https://apps.apple.com/{country}/app/mobile/id{app_id}",
                                 "rank": rank})
            windows[country] = win_rows
            macos[country] = mac_rows + [
                {**mac_rows[-1], "app_store_id": str(2000000 + market_index * 100 + rank),
                 "name": f"Mobile {country} {rank}", "rank": rank}
                for rank in range(51, 101)]

        def pc_page(job: tuple[str, int], locales: dict) -> tuple:
            country, offset = job
            self.assertEqual(offset, 0)
            self.assertEqual(locales, asia_catalog.ASIA_LOCALES)
            return country, offset, windows[country]

        def mac_page(country: str) -> tuple:
            return country, macos[country]

        def catalog_batch(job: tuple[str, list[str]]) -> dict:
            return {product_id: products[product_id] for product_id in job[1]}

        def mac_lookup(job: tuple[str, list[str]]) -> dict:
            return {product_id: {"trackId": int(product_id), "kind": "software"}
                    for product_id in job[1]}

        def exact_windows(url: str, expected_host: str) -> dict:
            self.assertEqual(expected_host, "displaycatalog.mp.microsoft.com")
            return {"Product": products[url.split("/products/", 1)[1].split("?", 1)[0]]}

        with patch.object(refresh_rankings, "pc_page", side_effect=pc_page), \
             patch.object(refresh_rankings, "mac_page", side_effect=mac_page), \
             patch.object(refresh_rankings, "catalog_batch", side_effect=catalog_batch), \
             patch.object(refresh_rankings, "mac_lookup", side_effect=mac_lookup), \
             patch.object(refresh_rankings, "get_pc", side_effect=exact_windows), \
             patch.object(refresh_rankings, "get", side_effect=AssertionError("unexpected Mac lookup")), \
             patch.object(refresh_rankings, "load_exclusions", return_value={}):
            snapshot = refresh_rankings.asia_snapshot("2026-12-15T20:11:44Z")
        selected = snapshot["applications"]
        self.assertEqual(len(selected), 50)
        self.assertEqual(selected[1]["name"], "Shared App")
        self.assertEqual(selected[1]["source_type"], "windows")
        self.assertEqual(selected[1]["selection_market"], "kr")


if __name__ == "__main__":
    unittest.main()
