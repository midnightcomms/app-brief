#!/usr/bin/env python3
"""Download public NVD CPE searches and six months of CVEs for an offline review."""

from __future__ import annotations

import argparse
import json
import time
import urllib.error
import urllib.parse
from datetime import datetime, time as dtime, timedelta, timezone
from pathlib import Path

import yaml

from catalog import APPS, ROOT, read_markdown, six_month_cutoff
from safe_fetch import fetch_bytes

BASE = "https://services.nvd.nist.gov/rest/json/"


class NvdClient:
    def __init__(self, delay: float):
        self.delay = delay
        self.last_request = 0.0

    def get(self, endpoint: str, parameters: dict) -> dict:
        url = BASE + endpoint + "?" + urllib.parse.urlencode(parameters)
        for attempt in range(8):
            remaining = self.delay - (time.monotonic() - self.last_request)
            if remaining > 0:
                time.sleep(remaining)
            self.last_request = time.monotonic()
            try:
                raw = fetch_bytes(url, expected_host="services.nvd.nist.gov", max_bytes=32_000_000,
                                  user_agent="AppBrief public research catalog", accept="application/json", timeout=60)
                return json.loads(raw)
            except urllib.error.HTTPError as exc:
                if exc.code not in (403, 429, 503):
                    raise
                print(f"NVD returned {exc.code}; retrying in 30 seconds", flush=True)
                time.sleep(30 + 10 * attempt)
            except (TimeoutError, urllib.error.URLError):
                print("NVD request timed out; retrying", flush=True)
                time.sleep(15 + 10 * attempt)
        raise RuntimeError(f"NVD request failed: {url}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--snapshot-dir", type=Path, required=True)
    parser.add_argument("--delay", type=float, default=6.3,
                        help="Seconds between NVD API calls; default follows the unauthenticated rate limit")
    args = parser.parse_args()
    output = args.snapshot_dir
    (output / "cpes").mkdir(parents=True, exist_ok=True)
    (output / "cves").mkdir(parents=True, exist_ok=True)
    client = NvdClient(args.delay)
    manifest = output / "manifest.json"
    if manifest.exists():
        checked = datetime.fromisoformat(json.loads(manifest.read_text(encoding="utf-8"))["checked_utc"].replace("Z", "+00:00"))
    else:
        checked = datetime.now(timezone.utc)
        manifest.write_text(json.dumps({"checked_utc": checked.strftime("%Y-%m-%dT%H:%M:%SZ")}) + "\n", encoding="utf-8")
    profiles = [read_markdown(path)[0] for path in sorted(APPS.rglob("*.md"))]
    review_path = ROOT / "data" / "cpe_review.yml"
    reviews = yaml.safe_load(review_path.read_text(encoding="utf-8")) if review_path.exists() else {}
    for number, meta in enumerate(profiles, 1):
        dest = output / "cpes" / f"{meta['slug']}.json"
        if dest.exists():
            continue
        search_term = reviews.get(meta["slug"], {}).get("search_term", meta["title"])
        parameters = {"keywordSearch": search_term, "resultsPerPage": 2000, "startIndex": 0}
        result = client.get("cpes/2.0", parameters)
        products = result["products"]
        while len(products) < result["totalResults"]:
            parameters["startIndex"] = len(products)
            products.extend(client.get("cpes/2.0", parameters)["products"])
        result["products"] = products
        dest.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
        print(f"CPE {number}/{len(profiles)} {meta['slug']}: {len(products)} candidates", flush=True)
    start = datetime.combine(six_month_cutoff(checked.date()), dtime.min, tzinfo=timezone.utc)
    segment = 0
    while start < checked:
        end = min(start + timedelta(days=90), checked)
        index = 0
        while True:
            dest = output / "cves" / f"{segment:02}-{index:06}.json"
            parameters = {"pubStartDate": start.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3],
                          "pubEndDate": end.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3],
                          "resultsPerPage": 2000, "startIndex": index}
            result = json.loads(dest.read_text(encoding="utf-8")) if dest.exists() else client.get("cves/2.0", parameters)
            if not dest.exists():
                dest.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
            index += len(result["vulnerabilities"])
            print(f"CVE segment {segment}, {index}/{result['totalResults']}", flush=True)
            if index >= result["totalResults"]:
                break
        segment += 1
        start = end + timedelta(milliseconds=1)
    print(f"NVD snapshot complete: {checked.isoformat()}", flush=True)


if __name__ == "__main__":
    main()
