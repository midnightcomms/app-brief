"""Validate and render source-linked Windows PC chart records."""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "rankings" / "windows.json"
MARKDOWN = ROOT / "ranked-apps"
COUNTRIES = {"us": "United States", "gb": "United Kingdom", "at": "Austria", "be": "Belgium",
             "bg": "Bulgaria", "hr": "Croatia", "cy": "Cyprus", "cz": "Czechia", "dk": "Denmark",
             "ee": "Estonia", "fi": "Finland", "fr": "France", "de": "Germany", "gr": "Greece",
             "hu": "Hungary", "ie": "Ireland", "it": "Italy", "lv": "Latvia", "lt": "Lithuania",
             "lu": "Luxembourg", "mt": "Malta", "nl": "Netherlands", "pl": "Poland",
             "pt": "Portugal", "ro": "Romania", "sk": "Slovakia", "si": "Slovenia",
             "es": "Spain", "se": "Sweden"}
LOCALES = {"us": "en-us", "gb": "en-gb", "at": "de-at", "be": "nl-be", "bg": "bg-bg",
           "hr": "hr-hr", "cy": "en-cy", "cz": "cs-cz", "dk": "da-dk", "ee": "et-ee",
           "fi": "fi-fi", "fr": "fr-fr", "de": "de-de", "gr": "el-gr", "hu": "hu-hu",
           "ie": "en-ie", "it": "it-it", "lv": "lv-lv", "lt": "lt-lt", "lu": "fr-lu",
           "mt": "en-mt", "nl": "nl-nl", "pl": "pl-pl", "pt": "pt-pt", "ro": "ro-ro",
           "sk": "sk-sk", "si": "sl-si", "es": "es-es", "se": "sv-se"}
STORE_ID = re.compile(r"^[A-Z0-9]{12}$")


def slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def md_text(value: str) -> str:
    return re.sub(r"([\\`*_{}\[\]<>|#])", r"\\\1", value.replace("\n", " ").replace("\r", " "))


def path_for(record: dict) -> Path:
    return MARKDOWN / slug(record["category"]) / f"store-{record['store_id'].lower()}.md"


def chart_url(country: str, rank: int) -> str:
    url = f"https://www.microsoft.com/{LOCALES[country]}/store/top-free/apps/pc"
    offset = ((rank - 1) // 50) * 50
    return url + (f"?skipitems={offset}" if offset else "")


def markdown(record: dict, as_of: str) -> str:
    metadata = {"title": record["name"], "slug": f"store-{record['store_id'].lower()}",
                "category": slug(record["category"]), "publisher": record["publisher"],
                "store_id": record["store_id"], "supported_os": ["Windows"],
                "platform_evidence": "Windows.Desktop",
                "platform_evidence_url": record["platform_evidence_url"],
                "updated_utc": as_of, "coverage": "chart-only"}
    lines = ["---", yaml.safe_dump(metadata, sort_keys=False, allow_unicode=True).strip(), "---", "",
             f"# {md_text(record['name'])}", "", "## Application identity", "",
             f"- **Publisher:** {md_text(record['publisher'])} ([Microsoft Store catalog]({record['platform_evidence_url']}); first-party platform source)",
             f"- **Store category:** {md_text(record['category'])}",
             f"- **Microsoft Store ID:** `{record['store_id']}`",
             f"- **Supported OS:** Windows PC. The [Microsoft Store catalog]({record['platform_evidence_url']}) lists an application package targeting `Windows.Desktop`; this does not establish support for macOS or Linux.",
             f"- **Product listing:** [Microsoft Store]({record['store_url']})",
             f"- **Chart snapshot:** {as_of} UTC", "", "## Country chart positions", "",
             "Country | Top Free PC | Chart source", "--- | ---: | ---"]
    for country, ranks in record["country_ranks"].items():
        rank = ranks["free"]
        lines.append(f"{COUNTRIES[country]} | {rank} | [Microsoft Store PC chart]({chart_url(country, rank)})")
    lines += ["", "## Research and detection status", "",
              "This is a source-linked Windows PC chart card. Product ownership beyond the Store publisher display name, founding year, country of origin, signing names, process names, folders, network destinations, CPE/CVEs, and threat intelligence have not been reviewed for this product. No Sigma, Defender KQL, or LogScale template is published for this card. Chart position is a Store popularity signal, not evidence of use on a specific endpoint or in a workplace.", ""]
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
    if len(records) != 1000 or len({r["store_id"] for r in records}) != 1000:
        raise ValueError("ranked apps: expected 1,000 unique Windows Store IDs")
    checked = datetime.fromisoformat(snapshot["as_of_utc"].replace("Z", "+00:00"))
    if checked > datetime.now(timezone.utc):
        raise ValueError("ranked apps: future snapshot")
    if set(snapshot["countries"]) != set(COUNTRIES) or snapshot.get("source") != "Microsoft Store Top free Apps on PC":
        raise ValueError("ranked apps: Windows PC chart provenance changed")
    expected = set()
    for record in records:
        store_id = record["store_id"]
        if not STORE_ID.fullmatch(store_id) or not all(record.get(k) for k in ("name", "publisher", "category", "store_url")):
            raise ValueError("ranked apps: missing Windows Store identity or category")
        listing = urlsplit(record["store_url"])
        evidence = urlsplit(record["platform_evidence_url"])
        query = parse_qs(evidence.query)
        if (listing.scheme != "https" or listing.hostname != "www.microsoft.com"
                or listing.path.lower().split("/")[-1] != store_id.lower()
                or evidence.scheme != "https" or evidence.hostname != "displaycatalog.mp.microsoft.com"
                or evidence.path != f"/v7.0/products/{store_id}"
                or query.get("market", [None])[0] not in {country.upper() for country in record["country_ranks"]}
                or record.get("product_kind") != "Application"
                or record.get("supported_os") != ["Windows"]
                or record.get("platform_evidence") != "Windows.Desktop"):
            raise ValueError("ranked apps: missing product-specific Windows desktop evidence")
        if not record["country_ranks"]:
            raise ValueError("ranked apps: no source chart position")
        for country, ranks in record["country_ranks"].items():
            if country not in COUNTRIES or set(ranks) != {"free"} or not isinstance(ranks["free"], int) or not 1 <= ranks["free"] <= 1000:
                raise ValueError("ranked apps: invalid country PC rank")
        path = path_for(record)
        expected.add(path)
        if not path.is_file() or path.read_text(encoding="utf-8") != markdown(record, snapshot["as_of_utc"]):
            raise ValueError(f"ranked apps: missing or stale Markdown: {path}")
    if set(MARKDOWN.rglob("*.md")) != expected:
        raise ValueError("ranked apps: unexpected Markdown files")
    return snapshot, records
