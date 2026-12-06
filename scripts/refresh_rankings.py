#!/usr/bin/env python3
"""Snapshot public, source-specific popularity charts for the catalog.

Windows PC chart rows are selected round-robin by country and rank. The
selection position is not a synthesized cross-country popularity rank.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import io
import json
import re
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError

from ranked_catalog import COUNTRIES, LOCALES, STORE_ID, chart_url, write_markdown
from safe_fetch import fetch_bytes, fetch_curl_bytes, require_source_url

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "rankings"
WEB_COUNTRIES = ("us", "gb", "de", "fr")
DEEP_PC_MARKETS = ("us", "gb", "de", "fr")
CATALOG_URL = "https://displaycatalog.mp.microsoft.com/v7.0/products"
TORII_URL = "https://www.toriihq.com/research/data/adoption-index-november-2026.json"
NETAPI_URL = "https://netapi.com/top-websites/{country}/download/"
DOMAIN = re.compile(r"^[a-z0-9-]+(?:\.[a-z0-9-]+)+$")


def get(url: str, expected_host: str) -> str:
    require_source_url(url, expected_host)
    for attempt in range(5):
        try:
            return fetch_bytes(url, expected_host=expected_host, max_bytes=8_000_000,
                               user_agent="AppBrief research catalog (+https://github.com/midnightcomms/app-brief)",
                               accept="application/json,text/csv,*/*").decode("utf-8")
        except (HTTPError, URLError) as exc:
            if isinstance(exc, HTTPError) and exc.code not in (429, 500, 502, 503, 504):
                raise
            if attempt == 4:
                raise
            time.sleep(min(2 ** attempt, 8))
    raise AssertionError("unreachable")


def get_pc(url: str, expected_host: str) -> dict:
    require_source_url(url, expected_host)
    for attempt in range(4):
        try:
            raw = fetch_curl_bytes(url, expected_host=expected_host, max_bytes=8_000_000,
                                   user_agent="AppBrief research catalog (+https://github.com/midnightcomms/app-brief)",
                                   accept="text/html,application/json", timeout=30)
            if expected_host == "www.microsoft.com":
                match = re.search(rb"<script>window\.__List__=(\{.*?\})</script>", raw, re.S)
                if not match:
                    raise ValueError(f"{url}: missing official PC chart data")
                return json.loads(match.group(1))
            return json.loads(raw)
        except (subprocess.CalledProcessError, TimeoutError):
            if attempt == 3:
                raise
            time.sleep(min(2 ** attempt, 4))
    raise AssertionError("unreachable")


def pc_page(job: tuple[str, int]) -> tuple[str, int, list[dict]]:
    country, offset = job
    data = get_pc(chart_url(country, offset + 1), "www.microsoft.com")
    expected = {"locale": LOCALES[country], "listName": "top-free",
                "deviceType": "pc", "department": "apps"}
    if (data.get("baseParams") != expected or data.get("offset") != offset
            or data.get("productType") != "apps" or data.get("totalProducts", 0) < 1000
            or not 40 <= len(data.get("cards", [])) <= 50):
        raise ValueError(f"{country} PC chart at {offset}: incomplete or changed")
    rows = []
    for index, card in enumerate(data["cards"]):
        product_id = str(card.get("productId", "")).upper()
        listing = str(card.get("pdpUri", ""))
        if (not STORE_ID.fullmatch(product_id) or not card.get("title")
                or not listing.startswith(f"https://www.microsoft.com/{LOCALES[country]}/p/")
                or listing.lower().split("?", 1)[0].split("/")[-1] != product_id.lower()):
            raise ValueError(f"{country} PC chart at {offset}: invalid product identity")
        rows.append({"store_id": product_id, "name": card["title"],
                     "store_url": listing.split("?", 1)[0], "rank": offset + index + 1})
    return country, offset, rows


def catalog_batch(job: tuple[str, list[str]]) -> dict[str, dict]:
    country, ids = job
    url = (f"{CATALOG_URL}?bigIds={','.join(ids)}&market={country.upper()}"
           "&languages=en-US&fieldsTemplate=details")
    products = get_pc(url, "displaycatalog.mp.microsoft.com").get("Products", [])
    if any(str(product.get("ProductId", "")).upper() not in ids for product in products):
        raise ValueError("Microsoft catalog returned an unrequested product")
    return {str(product["ProductId"]).upper(): product for product in products}


def is_windows_desktop(product: dict) -> bool:
    if product.get("ProductKind") != "Application" or product.get("ProductFamily") != "Apps":
        return False
    return any(dependency.get("PlatformName") == "Windows.Desktop"
               for item in product.get("DisplaySkuAvailabilities", [])
               for package in item.get("Sku", {}).get("Properties", {}).get("Packages", [])
               for dependency in package.get("PlatformDependencies", []))


def windows_snapshot(as_of: str) -> dict:
    jobs = [(country, 0) for country in COUNTRIES]
    jobs += [(country, offset) for country in DEEP_PC_MARKETS for offset in range(50, 1000, 50)]
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        pages = list(pool.map(pc_page, jobs))
    positions: dict[str, dict[int, dict]] = {country: {} for country in COUNTRIES}
    by_id: dict[str, dict] = {}
    for country, _, rows in pages:
        for row in rows:
            rank = row["rank"]
            positions[country][rank] = row
            record = by_id.setdefault(row["store_id"], {"store_id": row["store_id"],
                                    "store_url": row["store_url"], "country_ranks": {}})
            old = record["country_ranks"].get(country, {}).get("free", 1001)
            record["country_ranks"][country] = {"free": min(rank, old)}
    ordered = []
    seen = set()
    for rank in range(1, 1001):
        for country in COUNTRIES:
            row = positions[country].get(rank)
            if row and row["store_id"] not in seen:
                seen.add(row["store_id"])
                ordered.append(row["store_id"])
    first_market = {product_id: next(iter(by_id[product_id]["country_ranks"])) for product_id in ordered}
    grouped: dict[str, list[str]] = {}
    for product_id in ordered:
        grouped.setdefault(first_market[product_id], []).append(product_id)
    batches = [(country, ids[start:start + 20])
               for country, ids in grouped.items() for start in range(0, len(ids), 20)]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        verified = {}
        for result in pool.map(catalog_batch, batches):
            verified.update(result)
    selected = []
    names = set()
    for product_id in ordered:
        product = verified.get(product_id)
        if not product or not is_windows_desktop(product):
            continue
        properties = product.get("Properties", {})
        localized = product.get("LocalizedProperties", [{}])[0]
        name = localized.get("ProductTitle")
        publisher = localized.get("PublisherName")
        category = properties.get("Category")
        if not all(isinstance(value, str) and value.strip() for value in (name, publisher, category)):
            continue
        identity = (name.casefold(), publisher.casefold())
        if identity in names:
            continue
        names.add(identity)
        record = by_id[product_id]
        country = first_market[product_id]
        record.update({"name": name, "publisher": publisher, "category": category,
                       "product_kind": "Application", "supported_os": ["Windows"],
                       "platform_evidence": "Windows.Desktop",
                       "platform_evidence_url": (f"{CATALOG_URL}/{product_id}"
                                                 f"?market={country.upper()}&languages=en-US")})
        selected.append(record)
        if len(selected) == 1000:
            break
    if len(selected) != 1000:
        raise ValueError(f"only {len(selected)} distinct Windows desktop apps have product-level evidence")
    print(f"Verified 1,000 Windows desktop chart apps from {len(ordered)} candidates", flush=True)
    return {"as_of_utc": as_of, "source": "Microsoft Store Top free Apps on PC",
            "source_template": "https://www.microsoft.com/{locale}/store/top-free/apps/pc?skipitems={offset}",
            "platform_source": CATALOG_URL,
            "selection": "first 1000 distinct Windows.Desktop products in round-robin country and PC chart-rank order; deeper positions collected in US, UK, Germany, and France",
            "countries": list(COUNTRIES), "applications": selected}


def workplace_snapshot(as_of: str) -> dict:
    source = json.loads(get(TORII_URL, "www.toriihq.com"))
    rows = source["rows"]
    if len(rows) != 30 or [r["rank"] for r in rows] != list(range(1, 31)):
        raise ValueError("Torii workplace ranks are incomplete")
    return {"as_of_utc": as_of, "published": source["published"], "source": source["source"],
            "source_url": source["url"], "scope": "global Torii customer adoption; not country-specific",
            "applications": [{"rank": r["rank"], "name": r["app"], "website": r["website"],
                              "category": r["category"]} for r in rows]}


def web_snapshot(as_of: str) -> dict:
    countries = {}
    for country in WEB_COUNTRIES:
        rows = list(csv.DictReader(io.StringIO(get(NETAPI_URL.format(country=country), "netapi.com"))))
        rank_col = f"NetAPI_Rank_{'UK' if country == 'gb' else country.upper()}"
        if len(rows) != 1000 or [int(r[rank_col]) for r in rows] != list(range(1, 1001)):
            raise ValueError(f"NetAPI {country} ranks are incomplete")
        if any(not DOMAIN.fullmatch(r["Domain"]) for r in rows):
            raise ValueError(f"NetAPI {country} contains invalid domains")
        countries[country] = [r["Domain"] for r in rows]
    return {"as_of_utc": as_of, "source": "NetAPI Top Websites by Country",
            "source_template": NETAPI_URL, "license": "CC BY 4.0",
            "scope": "website traffic and popularity signals; not application installs or workplace adoption",
            "country_domains": countries}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--kind", choices=("all", "windows", "workplace", "web"), default="all")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    as_of = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    jobs = {"windows": windows_snapshot, "workplace": workplace_snapshot, "web": web_snapshot}
    for kind, fn in jobs.items():
        if args.kind not in ("all", kind):
            continue
        payload = fn(as_of)
        (OUT / f"{kind}.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if kind == "windows":
            write_markdown(payload)
        print(f"Wrote {kind} ranking snapshot", flush=True)


if __name__ == "__main__":
    main()
