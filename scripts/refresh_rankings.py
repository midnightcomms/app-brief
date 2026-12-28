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
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError

from ranked_catalog import COUNTRIES, IDENTITY_KEYS, LOCALES, STORE_ID, chart_url, load_exclusions, write_markdown
from asia_catalog import (ASIA_COUNTRIES, ASIA_LOCALES, chart_url as asia_chart_url,
                          write_markdown as write_asia_markdown)
from safe_fetch import fetch_bytes, fetch_curl_bytes, require_source_url

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "rankings"
WEB_COUNTRIES = ("us", "gb", "de", "fr")
DEEP_PC_MARKETS = ("us", "gb", "de", "fr")
CATALOG_URL = "https://displaycatalog.mp.microsoft.com/v7.0/products"
MAC_URL = "https://itunes.apple.com/{country}/rss/topfreemacapps/limit=100/json"
FLATHUB_URL = "https://flathub.org/api/v2/collection/popular"
TORII_URL = "https://www.toriihq.com/research/data/adoption-index-november-2026.json"
NETAPI_URL = "https://netapi.com/top-websites/{country}/download/"
DOMAIN = re.compile(r"^[a-z0-9-]+(?:\.[a-z0-9-]+)+$")
STORE_REQUEST_INTERVAL = 1.0
CACHE_MAX_AGE = timedelta(days=14)
_store_request_lock = threading.Lock()
_store_next_request = 0.0


def _pace_store_request() -> None:
    """Space chart GETs across threads without changing their pinned URLs."""
    global _store_next_request
    with _store_request_lock:
        now = time.monotonic()
        delay = max(0.0, _store_next_request - now)
        _store_next_request = max(now, _store_next_request) + STORE_REQUEST_INTERVAL
    if delay:
        time.sleep(delay)


def cached_snapshot(kind: str, as_of: str, failure: RuntimeError) -> dict:
    """Carry forward a recently verified chart only after a transport failure."""
    sources = {"windows": ("Microsoft Store Top free Apps on PC", 1000),
               "asia": ("Asia desktop application charts", 50)}
    if kind not in sources:
        raise ValueError(f"unsupported cached ranking source: {kind}")
    path = OUT / f"{kind}.json"
    try:
        snapshot = json.loads(path.read_text(encoding="utf-8"))
        reviewed_at = datetime.fromisoformat(snapshot["as_of_utc"].replace("Z", "+00:00"))
        attempted_at = datetime.fromisoformat(as_of.replace("Z", "+00:00"))
        source, count = sources[kind]
        if (snapshot.get("source") != source or len(snapshot.get("applications", [])) != count
                or reviewed_at.utcoffset() != timedelta(0)
                or not timedelta(0) <= attempted_at - reviewed_at <= CACHE_MAX_AGE):
            raise ValueError("cached source identity, coverage, or age is invalid")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise RuntimeError(f"{kind}: official chart unavailable and no recent verified cache") from exc
    print(f"::warning title={kind} chart source unavailable::Retaining verified "
          f"{snapshot['as_of_utc']} UTC snapshot after transport failure: {failure}", flush=True)
    return snapshot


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
            if expected_host == "www.microsoft.com":
                _pace_store_request()
            raw = fetch_curl_bytes(url, expected_host=expected_host, max_bytes=8_000_000,
                                   user_agent="AppBrief research catalog (+https://github.com/midnightcomms/app-brief)",
                                   accept="text/html,application/json", timeout=30)
            if expected_host == "www.microsoft.com":
                match = re.search(rb"<script>window\.__List__=(\{.*?\})</script>", raw, re.S)
                if not match:
                    raise ValueError(f"{url}: missing official PC chart data")
                return json.loads(match.group(1))
            return json.loads(raw)
        except (TimeoutError, RuntimeError):
            if attempt == 3:
                raise
            time.sleep(min(2 ** attempt, 4))
    raise AssertionError("unreachable")


def pc_page(job: tuple[str, int], locales: dict[str, str] = LOCALES) -> tuple[str, int, list[dict]]:
    country, offset = job
    locale = locales[country]
    url = f"https://www.microsoft.com/{locale}/store/top-free/apps/pc"
    data = get_pc(url + (f"?skipitems={offset}" if offset else ""), "www.microsoft.com")
    expected = {"locale": locale, "listName": "top-free",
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
                or not listing.startswith(f"https://www.microsoft.com/{locale}/p/")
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
    exclusions = load_exclusions()
    jobs = [(country, 0) for country in COUNTRIES]
    jobs += [(country, offset) for country in DEEP_PC_MARKETS for offset in range(50, 1000, 50)]
    with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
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
        if ("windows", product_id) in exclusions:
            continue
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


def mac_page(country: str) -> tuple[str, list[dict]]:
    feed = json.loads(get(MAC_URL.format(country=country), "itunes.apple.com"))["feed"]
    rows = feed.get("entry", [])
    if not 90 <= len(rows) <= 100:
        raise ValueError(f"{country} Mac chart is incomplete")
    parsed = []
    for rank, row in enumerate(rows, 1):
        product_id = str(row["id"]["attributes"]["im:id"])
        listing = row["id"]["label"].split("?", 1)[0]
        if (not product_id.isdigit() or not listing.startswith("https://apps.apple.com/")
                or not listing.endswith(f"/id{product_id}")):
            raise ValueError(f"{country} Mac chart has an invalid product")
        parsed.append({"app_store_id": product_id, "name": row["im:name"]["label"],
                       "publisher": row["im:artist"]["label"],
                       "category": row["category"]["attributes"]["term"],
                       "store_url": listing, "rank": rank})
    return country, parsed


def mac_lookup(job: tuple[str, list[str]]) -> dict[str, dict]:
    country, ids = job
    url = f"https://itunes.apple.com/lookup?id={','.join(ids)}&country={country}"
    results = json.loads(get(url, "itunes.apple.com")).get("results", [])
    if any(str(item.get("trackId")) not in ids for item in results):
        raise ValueError("Apple lookup returned an unrequested product")
    return {str(item["trackId"]): item for item in results}


def mac_snapshot(as_of: str) -> dict:
    exclusions = load_exclusions()
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        pages = dict(pool.map(mac_page, COUNTRIES))
    by_id: dict[str, dict] = {}
    for country, rows in pages.items():
        for row in rows:
            record = by_id.setdefault(row["app_store_id"], {key: row[key]
                                      for key in ("app_store_id", "name", "publisher", "category", "store_url")})
            record.setdefault("country_ranks", {})[country] = {"free": row["rank"]}
    ordered = []
    seen = set()
    for rank in range(1, 101):
        for country in COUNTRIES:
            rows = pages[country]
            if rank <= len(rows):
                product_id = rows[rank - 1]["app_store_id"]
                if product_id not in seen:
                    seen.add(product_id)
                    ordered.append(product_id)
    grouped: dict[str, list[str]] = {}
    for product_id in ordered:
        country = next(iter(by_id[product_id]["country_ranks"]))
        grouped.setdefault(country, []).append(product_id)
    batches = [(country, ids[start:start + 25])
               for country, ids in grouped.items() for start in range(0, len(ids), 25)]
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
        looked_up = {}
        for result in pool.map(mac_lookup, batches):
            looked_up.update(result)
    selected = []
    for product_id in ordered:
        if ("macos", product_id) in exclusions:
            continue
        product = looked_up.get(product_id)
        if not product or product.get("kind") != "mac-software":
            continue
        record = by_id[product_id]
        country = next(iter(record["country_ranks"]))
        record.update({"supported_os": ["macOS"], "platform_evidence": "mac-software",
                       "platform_evidence_url": f"https://itunes.apple.com/lookup?id={product_id}&country={country}"})
        selected.append(record)
    if len(selected) < 200:
        raise ValueError(f"only {len(selected)} Mac chart listings have mac-software evidence")
    print(f"Verified {len(selected)} Mac chart apps from {len(ordered)} listings", flush=True)
    return {"as_of_utc": as_of, "source": "Apple Top Free Mac Apps",
            "source_template": MAC_URL, "countries": list(COUNTRIES),
            "applications": selected}


def linux_appstream(job: tuple[int, dict]) -> dict | None:
    rank, hit = job
    app_id = hit.get("app_id", "")
    if (hit.get("type") != "desktop-application"
            or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{3,160}", app_id)):
        return None
    url = f"https://flathub.org/api/v2/appstream/{app_id}"
    product = json.loads(get(url, "flathub.org"))
    bundle = product.get("bundle") or {}
    if (product.get("type") not in ("desktop", "desktop-application") or bundle.get("type") != "flatpak"
            or not str(bundle.get("value", "")).startswith(f"app/{app_id}/")):
        return None
    name = product.get("name")
    publisher = product.get("developer_name")
    categories = product.get("categories") or []
    if not name or not publisher or not categories:
        return None
    return {"app_id": app_id, "name": name, "publisher": publisher,
            "category": categories[0], "store_url": f"https://flathub.org/apps/{app_id}",
            "popularity_position": rank, "supported_os": ["Linux"],
            "platform_evidence": "flatpak-desktop",
            "platform_evidence_url": url}


def linux_snapshot(as_of: str) -> dict:
    exclusions = load_exclusions()
    collection = json.loads(get(FLATHUB_URL, "flathub.org"))
    hits = collection.get("hits", [])
    if (collection.get("page") != 1 or collection.get("hitsPerPage") != 250
            or len(hits) != 250 or collection.get("totalHits", 0) < 250):
        raise ValueError("Flathub popular collection is incomplete")
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        records = [item for item in pool.map(linux_appstream, enumerate(hits, 1))
                   if item and ("linux", item["app_id"]) not in exclusions]
    if len(records) < 200 or len({item["app_id"] for item in records}) != len(records):
        raise ValueError(f"only {len(records)} distinct Flathub desktop applications")
    print(f"Verified {len(records)} Flathub desktop apps", flush=True)
    return {"as_of_utc": as_of, "source": "Flathub popular desktop applications",
            "source_url": FLATHUB_URL, "scope": "global Flathub collection, not a country ranking",
            "applications": records}


def desktop_snapshot(as_of: str, windows: dict, macos: dict, linux: dict) -> dict:
    sources = {"windows": windows, "macos": macos, "linux": linux}
    exclusions = load_exclusions(sources)
    queues = {name: iter(snapshot["applications"]) for name, snapshot in sources.items()}
    selected = []
    names = set()
    while len(selected) < 1000:
        before = len(selected)
        for name in ("windows", "windows", "macos", "linux"):
            record = next(queues[name], None)
            if record is None:
                continue
            if (name, str(record[IDENTITY_KEYS[name]])) in exclusions:
                continue
            identity = record["name"].casefold().strip()
            if identity in names:
                continue
            names.add(identity)
            selected.append({**record, "source_type": name,
                             "source_as_of_utc": sources[name]["as_of_utc"]})
            if len(selected) == 1000:
                break
        if len(selected) == before:
            raise ValueError(f"only {len(selected)} distinct desktop applications across sources")
    counts = {name: sum(item["source_type"] == name for item in selected) for name in sources}
    if any(count < 100 for count in counts.values()):
        raise ValueError(f"desktop platform coverage is too sparse: {counts}")
    print(f"Selected 1,000 distinct desktop apps: {counts}", flush=True)
    return {"as_of_utc": as_of, "source": "Desktop application charts",
            "selection": "two Windows PC chart entries, one Mac chart entry, and one Flathub entry per round, deduplicated by title; source positions remain separate",
            "sources": {name: {"as_of_utc": snapshot["as_of_utc"],
                                "count": len(snapshot["applications"])} for name, snapshot in sources.items()},
            "applications": selected}


def asia_snapshot(as_of: str) -> dict:
    """Select 50 distinct, product-verified desktop listings from Asian charts.

    This cohort is separate from the original 1,000-card US/UK/EU selection.
    A chart rank is kept in its source market and is not averaged or used as a
    regional market-share estimate.
    """
    markets = tuple(ASIA_COUNTRIES)
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        pc_futures = {pool.submit(pc_page, (country, 0), ASIA_LOCALES): country
                      for country in markets}
        mac_futures = {pool.submit(mac_page, country): country for country in markets}
        pc_pages = {country: future.result()[2] for future, country in pc_futures.items()}
        mac_pages = {country: future.result()[1] for future, country in mac_futures.items()}
    pages = {"windows": pc_pages, "macos": mac_pages}
    by_id = {}
    for kind, feeds in pages.items():
        identity_key = "store_id" if kind == "windows" else "app_store_id"
        for country, rows in feeds.items():
            for row in rows:
                key = kind, str(row[identity_key])
                record = by_id.setdefault(key, {"name": row["name"],
                                               "store_url": row["store_url"],
                                               "country_ranks": {}})
                record["country_ranks"][country] = {"free": row["rank"]}
                if kind == "macos":
                    record.setdefault("publisher", row["publisher"])
                    record.setdefault("category", row["category"])
    ordered = []
    seen_ids = set()
    for rank in range(1, 101):
        for country in markets:
            for kind in ("windows", "macos"):
                rows = pages[kind][country]
                if rank > len(rows):
                    continue
                row = rows[rank - 1]
                product_id = str(row["store_id" if kind == "windows" else "app_store_id"])
                key = kind, product_id
                if key in seen_ids:
                    continue
                seen_ids.add(key)
                ordered.append((kind, product_id, country, rank, row))
    exclusions = load_exclusions()
    selected = []
    names = set()
    for start in range(0, len(ordered), 50):
        cohort = ordered[start:start + 50]
        grouped = {}
        for kind, product_id, country, _, _ in cohort:
            if (kind, product_id) not in exclusions:
                grouped.setdefault((kind, country), []).append(product_id)
        jobs = [(kind, country, ids[index:index + 20])
                for (kind, country), ids in grouped.items()
                for index in range(0, len(ids), 20)]
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            futures = {pool.submit(catalog_batch if kind == "windows" else mac_lookup,
                                   (country, ids)): (kind, country)
                       for kind, country, ids in jobs}
            verified = {}
            for future, (kind, _) in futures.items():
                verified.update({(kind, product_id): product
                                 for product_id, product in future.result().items()})
        for kind, product_id, country, rank, chart_item in cohort:
            product = verified.get((kind, product_id))
            if not product:
                continue
            if kind == "windows":
                if not is_windows_desktop(product):
                    continue
                properties = product.get("Properties", {})
                localized = (product.get("LocalizedProperties") or [{}])[0]
                name = localized.get("ProductTitle")
                publisher = localized.get("PublisherName")
                category = properties.get("Category")
            else:
                if product.get("kind") != "mac-software":
                    continue
                name = chart_item["name"]
                publisher = chart_item["publisher"]
                category = chart_item["category"]
            if not all(isinstance(value, str) and value.strip()
                       for value in (name, publisher, category)):
                continue
            if name.casefold().strip() in names:
                continue
            names.add(name.casefold().strip())
            record = by_id[(kind, product_id)]
            selected.append({"position": len(selected) + 1,
                             "source_type": kind, "source_id": product_id,
                             "store_id" if kind == "windows" else "app_store_id": product_id,
                             "name": name, "publisher": publisher,
                             "category": category, "store_url": chart_item["store_url"],
                             "selection_market": country, "selection_rank": rank,
                             "country_ranks": record["country_ranks"],
                             "chart_url": asia_chart_url(kind, country, rank),
                             "platform_evidence": ("Windows.Desktop" if kind == "windows"
                                                   else "mac-software"),
                             "platform_evidence_url": (
                                 f"{CATALOG_URL}/{product_id}?market={country.upper()}&languages=en-US"
                                 if kind == "windows" else
                                 f"https://itunes.apple.com/lookup?id={product_id}&country={country}"),
                             "supported_os": ["Windows" if kind == "windows" else "macOS"],
                             "source_party": "Microsoft" if kind == "windows" else "Apple",
                             "source_as_of_utc": as_of})
            if len(selected) == 50:
                break
        if len(selected) == 50:
            break
    if len(selected) != 50:
        raise ValueError(f"only {len(selected)} distinct verified Asia desktop apps")

    def verify_exact(record: dict) -> None:
        url = record["platform_evidence_url"]
        product_id = record["source_id"]
        if record["source_type"] == "windows":
            product = get_pc(url, "displaycatalog.mp.microsoft.com").get("Product")
            if (not product or str(product.get("ProductId", "")).upper() != product_id
                    or not is_windows_desktop(product)):
                raise ValueError(f"Asia Windows product evidence changed: {product_id}")
        else:
            results = json.loads(get(url, "itunes.apple.com")).get("results", [])
            if len([item for item in results if str(item.get("trackId")) == product_id
                    and item.get("kind") == "mac-software"]) != 1:
                raise ValueError(f"Asia Mac product evidence changed: {product_id}")

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(verify_exact, selected))
    print("Verified 50 Asian chart desktop identities from 12 official feeds", flush=True)
    return {"as_of_utc": as_of, "source": "Asia desktop application charts",
            "region": "Asia",
            "scope": "Official top-free Windows PC and Mac app charts in Japan, South Korea, India, Singapore, Taiwan, and Hong Kong; chart positions are per market and are not installation or market-share estimates.",
            "selection": "First 50 distinct product titles in chart-rank, market, then Windows/Mac order; exact product IDs must pass Windows.Desktop or mac-software lookup; excluded products are skipped.",
            "markets": {country: {"name": ASIA_COUNTRIES[country],
                                  "windows_chart_url": asia_chart_url("windows", country, 1),
                                  "macos_chart_url": asia_chart_url("macos", country, 1),
                                  "windows_count": len(pc_pages[country]),
                                  "macos_count": len(mac_pages[country])}
                        for country in markets},
            "applications": selected}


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
    parser.add_argument("--kind", choices=("all", "desktop", "asia", "workplace", "web"), default="all")
    parser.add_argument("--from-snapshots", action="store_true",
                        help="reselect desktop cards from existing verified platform snapshots without network access")
    args = parser.parse_args()
    if args.from_snapshots and args.kind != "desktop":
        parser.error("--from-snapshots requires --kind desktop")
    OUT.mkdir(parents=True, exist_ok=True)
    as_of = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    if args.kind in ("all", "desktop"):
        if args.from_snapshots:
            sources = {kind: json.loads((OUT / f"{kind}.json").read_text(encoding="utf-8"))
                       for kind in ("windows", "macos", "linux")}
            windows, macos, linux = (sources[kind] for kind in ("windows", "macos", "linux"))
        else:
            try:
                windows = windows_snapshot(as_of)
            except RuntimeError as exc:
                windows = cached_snapshot("windows", as_of, exc)
            macos = mac_snapshot(as_of)
            linux = linux_snapshot(as_of)
        desktop = desktop_snapshot(as_of, windows, macos, linux)
        outputs = (("desktop", desktop),) if args.from_snapshots else (
            ("windows", windows), ("macos", macos), ("linux", linux), ("desktop", desktop))
        for kind, payload in outputs:
            if kind == "windows" and payload["as_of_utc"] != as_of:
                continue
            (OUT / f"{kind}.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"Wrote {kind} ranking snapshot", flush=True)
        write_markdown(desktop)
    if args.kind in ("all", "asia"):
        try:
            asia = asia_snapshot(as_of)
        except RuntimeError as exc:
            asia = cached_snapshot("asia", as_of, exc)
        if asia["as_of_utc"] == as_of:
            (OUT / "asia.json").write_text(json.dumps(asia, ensure_ascii=False, indent=2) + "\n",
                                           encoding="utf-8")
            write_asia_markdown(asia)
            print("Wrote Asia ranking snapshot", flush=True)
    for kind, fn in (("workplace", workplace_snapshot), ("web", web_snapshot)):
        if args.kind in ("all", kind):
            payload = fn(as_of)
            (OUT / f"{kind}.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"Wrote {kind} ranking snapshot", flush=True)


if __name__ == "__main__":
    main()
