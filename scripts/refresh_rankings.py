#!/usr/bin/env python3
"""Snapshot public, source-specific popularity charts for the catalog.

App Store chart rows are selected round-robin by country and chart rank. The resulting
selection position is not a popularity rank; only source country ranks are.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from ranked_catalog import write_markdown

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "rankings"
COUNTRIES = ("us", "gb", "at", "be", "bg", "hr", "cy", "cz", "dk", "ee", "fi", "fr", "de", "gr", "hu", "ie", "it", "lv", "lt", "lu", "mt", "nl", "pl", "pt", "ro", "sk", "si", "es", "se")
WEB_COUNTRIES = ("us", "gb", "de", "fr")
APP_URL = "https://itunes.apple.com/{country}/rss/top{chart}applications/limit=100/json"
TORII_URL = "https://www.toriihq.com/research/data/adoption-index-november-2026.json"
NETAPI_URL = "https://netapi.com/top-websites/{country}/download/"
DOMAIN = re.compile(r"^[a-z0-9-]+(?:\.[a-z0-9-]+)+$")


def get(url: str) -> str:
    cache = Path("/tmp/appbrief-ranking-cache")
    cache.mkdir(exist_ok=True)
    cached = cache / (hashlib.sha256(url.encode()).hexdigest() + ".txt")
    if cached.exists() and datetime.fromtimestamp(cached.stat().st_mtime, timezone.utc).date() == datetime.now(timezone.utc).date():
        return cached.read_text(encoding="utf-8")
    request = Request(url, headers={"User-Agent": "AppBrief research catalog (+https://github.com/midnightcomms/app-brief)"})
    for attempt in range(5):
        try:
            with urlopen(request, timeout=30) as response:
                result = response.read().decode("utf-8")
                cached.write_text(result, encoding="utf-8")
                return result
        except (HTTPError, URLError) as exc:
            if isinstance(exc, HTTPError) and exc.code not in (429, 500, 502, 503, 504):
                raise
            if attempt == 4:
                raise
            time.sleep(min(2 ** attempt, 8))
    raise AssertionError("unreachable")


def mobile_snapshot(as_of: str) -> dict:
    charts = {}
    for country in COUNTRIES:
        for chart in ("free", "paid"):
            url = APP_URL.format(country=country, chart=chart)
            entries = json.loads(get(url))["feed"]["entry"]
            rows = [{"id": row["id"]["attributes"]["im:id"],
                     "name": row["im:name"]["label"],
                     "artistName": row["im:artist"]["label"],
                     "url": row["id"]["label"].split("?", 1)[0],
                     "category": row["category"]["attributes"]["term"],
                     "bundle_id": row["id"]["attributes"].get("im:bundleId", "")}
                    for row in entries]
            if not 90 <= len(rows) <= 100 or len({row["id"] for row in rows}) != len(rows):
                raise ValueError(f"{country} top-{chart}: expected 90–100 distinct apps")
            if any(not str(row["id"]).isdigit() or not row["name"] or not row["artistName"]
                   or not row["url"].startswith("https://apps.apple.com/") for row in rows):
                raise ValueError(f"{country} top-{chart}: invalid app metadata")
            charts[(country, chart)] = rows
        print(f"{country}: {len(charts[(country, 'free')])} free + {len(charts[(country, 'paid')])} paid App Store rows", flush=True)
    by_id = {}
    for rank in range(1, 101):
        for country in COUNTRIES:
            for chart in ("free", "paid"):
                if rank > len(charts[(country, chart)]):
                    continue
                row = charts[(country, chart)][rank - 1]
                app_id = str(row["id"])
                record = by_id.get(app_id)
                if record is None:
                    record = {"app_store_id": app_id, "name": row["name"],
                              "publisher": row["artistName"], "category": row["category"],
                              "bundle_id": row["bundle_id"],
                              "store_url": row["url"], "country_ranks": {}}
                    by_id[app_id] = record
                record["country_ranks"].setdefault(country, {})[chart] = rank
    # Round-robin selection is deterministic and avoids inventing a single
    # comparable rank across differently sized national markets.
    chosen = []
    seen = set()
    for rank in range(1, 101):
        for country in COUNTRIES:
            for chart in ("free", "paid"):
                if rank > len(charts[(country, chart)]):
                    continue
                app_id = str(charts[(country, chart)][rank - 1]["id"])
                if app_id not in seen:
                    seen.add(app_id)
                    chosen.append(by_id[app_id])
                if len(chosen) == 1000:
                    break
            if len(chosen) == 1000:
                break
        if len(chosen) == 1000:
            break
    if len(chosen) != 1000:
        raise ValueError(f"only {len(chosen)} unique App Store apps across source charts")
    return {"as_of_utc": as_of, "source": "Apple App Store Top Free and Top Paid feeds",
            "source_template": APP_URL, "selection": "first 1000 unique App Store IDs in round-robin country and chart-rank order",
            "countries": list(COUNTRIES), "applications": chosen}


def workplace_snapshot(as_of: str) -> dict:
    source = json.loads(get(TORII_URL))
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
        rows = list(csv.DictReader(io.StringIO(get(NETAPI_URL.format(country=country)))))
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
    parser.add_argument("--kind", choices=("all", "mobile", "workplace", "web"), default="all")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    as_of = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    jobs = {"mobile": mobile_snapshot, "workplace": workplace_snapshot, "web": web_snapshot}
    for kind, fn in jobs.items():
        if args.kind not in ("all", kind):
            continue
        payload = fn(as_of)
        (OUT / f"{kind}.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if kind == "mobile":
            write_markdown(payload)
        print(f"Wrote {kind} ranking snapshot", flush=True)


if __name__ == "__main__":
    main()
