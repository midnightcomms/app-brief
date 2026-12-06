"""Validate and render source-linked App Store chart records."""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "rankings" / "mobile.json"
MARKDOWN = ROOT / "ranked-apps"
COUNTRIES = {"us": "United States", "gb": "United Kingdom", "at": "Austria", "be": "Belgium",
             "bg": "Bulgaria", "hr": "Croatia", "cy": "Cyprus", "cz": "Czechia", "dk": "Denmark",
             "ee": "Estonia", "fi": "Finland", "fr": "France", "de": "Germany", "gr": "Greece",
             "hu": "Hungary", "ie": "Ireland", "it": "Italy", "lv": "Latvia", "lt": "Lithuania",
             "lu": "Luxembourg", "mt": "Malta", "nl": "Netherlands", "pl": "Poland",
             "pt": "Portugal", "ro": "Romania", "sk": "Slovakia", "si": "Slovenia",
             "es": "Spain", "se": "Sweden"}


def slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def md_text(value: str) -> str:
    return re.sub(r"([\\`*_{}\[\]<>|#])", r"\\\1", value.replace("\n", " ").replace("\r", " "))


def path_for(record: dict) -> Path:
    return MARKDOWN / slug(record["category"]) / f"app-{record['app_store_id']}.md"


def feed_url(country: str, chart: str) -> str:
    return f"https://itunes.apple.com/{country}/rss/top{chart}applications/limit=100/json"


def markdown(record: dict, as_of: str) -> str:
    metadata = {"title": record["name"], "slug": f"app-{record['app_store_id']}",
                "category": slug(record["category"]), "publisher": record["publisher"],
                "app_store_id": record["app_store_id"], "bundle_id": record["bundle_id"],
                "updated_utc": as_of, "coverage": "chart-only"}
    lines = ["---", yaml.safe_dump(metadata, sort_keys=False, allow_unicode=True).strip(), "---", "",
             f"# {md_text(record['name'])}", "", "## Application identity", "",
             f"- **Publisher display name:** {md_text(record['publisher'])} (Apple chart; third-party source)",
             f"- **App Store category:** {md_text(record['category'])}",
             f"- **App Store ID:** `{record['app_store_id']}`",
             f"- **Bundle ID:** `{record['bundle_id'] or 'Not supplied by chart'}`",
             f"- **OS evidence:** Listed in the iOS App Store chart; check the [product listing]({record['store_url']}) for current device compatibility.",
             f"- **Chart snapshot:** {as_of} UTC", "", "## Country chart positions", "",
             "Country | Top Free | Top Paid | Chart sources", "--- | ---: | ---: | ---"]
    for country, ranks in record["country_ranks"].items():
        links = ", ".join(f"[{chart}]({feed_url(country, chart)})" for chart in ranks)
        lines.append(f"{COUNTRIES[country]} | {ranks.get('free', '—')} | {ranks.get('paid', '—')} | {links}")
    lines += ["", "## Research and detection status", "",
              "This is a source-linked chart card. Publisher ownership, founding year, country of origin, signing names, process names, folders, network destinations, CPE/CVEs, and threat intelligence have not been reviewed for this product. No Sigma, Defender KQL, or LogScale template is published for this card. Chart position is a download signal, not evidence of use on a specific endpoint or in a workplace.", ""]
    return "\n".join(lines)


def write_markdown(snapshot: dict) -> None:
    if MARKDOWN.exists():
        for old in MARKDOWN.rglob("*.md"):
            old.unlink()
    for record in snapshot["applications"]:
        target = path_for(record)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(markdown(record, snapshot["as_of_utc"]), encoding="utf-8")


def load() -> tuple[dict, list[dict]]:
    snapshot = json.loads(SOURCE.read_text(encoding="utf-8"))
    records = snapshot["applications"]
    if len(records) != 1000 or len({r["app_store_id"] for r in records}) != 1000:
        raise ValueError("ranked apps: expected 1,000 unique App Store IDs")
    checked = datetime.fromisoformat(snapshot["as_of_utc"].replace("Z", "+00:00"))
    if checked > datetime.now(timezone.utc):
        raise ValueError("ranked apps: future snapshot")
    if set(snapshot["countries"]) != set(COUNTRIES):
        raise ValueError("ranked apps: country coverage changed")
    expected = set()
    for record in records:
        if not str(record["app_store_id"]).isdigit() or not all(record.get(k) for k in ("name", "publisher", "category", "store_url")):
            raise ValueError("ranked apps: missing identity or category")
        if not record["store_url"].startswith("https://apps.apple.com/") or not record["country_ranks"]:
            raise ValueError("ranked apps: invalid source URL or country ranks")
        for country, ranks in record["country_ranks"].items():
            if country not in COUNTRIES or not ranks or any(chart not in ("free", "paid") or not isinstance(rank, int) or not 1 <= rank <= 100 for chart, rank in ranks.items()):
                raise ValueError("ranked apps: invalid country rank")
        path = path_for(record)
        expected.add(path)
        if not path.is_file() or path.read_text(encoding="utf-8") != markdown(record, snapshot["as_of_utc"]):
            raise ValueError(f"ranked apps: missing or stale Markdown: {path}")
    actual = set(MARKDOWN.rglob("*.md"))
    if actual != expected:
        raise ValueError("ranked apps: unexpected Markdown files")
    return snapshot, records
