"""Validate and render source-linked desktop chart records."""

from __future__ import annotations

import json
import hashlib
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "rankings" / "desktop.json"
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
    kind = record["source_type"]
    if kind == "windows":
        name = f"store-{record['store_id'].lower()}"
    elif kind == "macos":
        name = f"mac-{record['app_store_id']}"
    elif kind == "linux":
        suffix = hashlib.sha256(record["app_id"].encode("utf-8")).hexdigest()[:8]
        name = f"flatpak-{slug(record['app_id'])}-{suffix}"
    else:
        raise ValueError(f"unknown chart source: {kind}")
    return MARKDOWN / slug(record["category"]) / f"{name}.md"


def chart_url(country: str, rank: int) -> str:
    url = f"https://www.microsoft.com/{LOCALES[country]}/store/top-free/apps/pc"
    offset = ((rank - 1) // 50) * 50
    return url + (f"?skipitems={offset}" if offset else "")


def mac_chart_url(country: str) -> str:
    return f"https://itunes.apple.com/{country}/rss/topfreemacapps/limit=100/json"


def markdown(record: dict, as_of: str) -> str:
    kind = record["source_type"]
    metadata = {"title": record["name"], "slug": path_for(record).stem,
                "category": slug(record["category"]), "publisher": record["publisher"],
                "source_type": kind, "supported_os": record["supported_os"],
                "platform_evidence": record["platform_evidence"],
                "platform_evidence_url": record["platform_evidence_url"],
                "updated_utc": as_of, "coverage": "chart-only"}
    identity_key = {"windows": "store_id", "macos": "app_store_id", "linux": "app_id"}[kind]
    metadata[identity_key] = record[identity_key]
    lines = ["---", yaml.safe_dump(metadata, sort_keys=False, allow_unicode=True).strip(), "---", "",
             f"# {md_text(record['name'])}", "", "## Application identity", "",
             f"- **Publisher or developer display name:** {md_text(record['publisher'])} ([product metadata]({record['platform_evidence_url']}); first-party store source)",
             f"- **Store category:** {md_text(record['category'])}",
             f"- **Store product ID:** `{record[identity_key]}`"]
    if kind == "windows":
        lines += [f"- **Supported OS:** Windows PC. The [Microsoft Store catalog]({record['platform_evidence_url']}) lists an application package targeting `Windows.Desktop`.",
                  f"- **Product listing:** [Microsoft Store]({record['store_url']})",
                  f"- **Chart snapshot:** {as_of} UTC", "", "## Country chart positions", "",
                  "Country | Top Free PC | Chart source", "--- | ---: | ---"]
        for country, ranks in record["country_ranks"].items():
            rank = ranks["free"]
            lines.append(f"{COUNTRIES[country]} | {rank} | [Microsoft Store PC chart]({chart_url(country, rank)})")
    elif kind == "macos":
        lines += [f"- **Supported OS:** macOS. [Apple product lookup]({record['platform_evidence_url']}) classifies this listing as `mac-software`.",
                  f"- **Product listing:** [Mac App Store]({record['store_url']})",
                  f"- **Chart snapshot:** {as_of} UTC", "", "## Country chart positions", "",
                  "Country | Top Free Mac | Chart source", "--- | ---: | ---"]
        for country, ranks in record["country_ranks"].items():
            lines.append(f"{COUNTRIES[country]} | {ranks['free']} | [Apple Mac chart]({mac_chart_url(country)})")
    else:
        lines += [f"- **Supported OS:** Linux desktop. [Flathub AppStream]({record['platform_evidence_url']}) lists a desktop Flatpak application bundle.",
                  f"- **Product listing:** [Flathub]({record['store_url']})",
                  f"- **Collection snapshot:** {as_of} UTC", "", "## Popularity signal", "",
                  f"Position {record['popularity_position']} in the global [Flathub popular collection](https://flathub.org/api/v2/collection/popular). This is not a country-specific rank."]
    lines += ["", "## Research and detection status", "",
              "This is a source-linked desktop chart card. Product ownership beyond the store publisher display name, founding year, country of origin, signing names, process names, folders, network destinations, CPE/CVEs, and threat intelligence have not been reviewed for this product. No Sigma, Defender KQL, or LogScale template is published for this card. A chart or collection position is a popularity signal, not evidence of use on a specific endpoint or in a workplace.", ""]
    return "\n".join(lines)


def write_markdown(snapshot: dict) -> None:
    if MARKDOWN.exists():
        for old in MARKDOWN.rglob("*.md"):
            old.unlink()
    for record in snapshot["applications"]:
        target = path_for(record)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(markdown(record, record["source_as_of_utc"]), encoding="utf-8")


def load() -> tuple[dict, list[dict]]:
    snapshot = json.loads(SOURCE.read_text(encoding="utf-8"))
    records = snapshot["applications"]
    if len(records) != 1000 or snapshot.get("source") != "Desktop application charts":
        raise ValueError("ranked apps: expected 1,000 desktop application cards")
    checked = datetime.fromisoformat(snapshot["as_of_utc"].replace("Z", "+00:00"))
    if checked > datetime.now(timezone.utc):
        raise ValueError("ranked apps: future snapshot")
    source_files = {"windows": "windows.json", "macos": "macos.json", "linux": "linux.json"}
    if set(snapshot["sources"]) != set(source_files):
        raise ValueError("ranked apps: missing platform sources")
    sources = {kind: json.loads((SOURCE.parent / filename).read_text(encoding="utf-8"))
               for kind, filename in source_files.items()}
    ids = {"windows": "store_id", "macos": "app_store_id", "linux": "app_id"}
    source_records = {}
    for kind, source in sources.items():
        expected_info = {"as_of_utc": source["as_of_utc"], "count": len(source["applications"])}
        if snapshot["sources"][kind] != expected_info:
            raise ValueError("ranked apps: source snapshot provenance changed")
        if kind != "linux" and set(source["countries"]) != set(COUNTRIES):
            raise ValueError("ranked apps: incomplete country chart coverage")
        source_records[kind] = {str(item[ids[kind]]): item for item in source["applications"]}
        if len(source_records[kind]) != len(source["applications"]):
            raise ValueError("ranked apps: duplicate source product ID")
    expected = set()
    names = set()
    platform_counts = {kind: 0 for kind in source_files}
    for record in records:
        kind = record.get("source_type")
        if kind not in source_files or not all(record.get(k) for k in ("name", "publisher", "category", "store_url")):
            raise ValueError("ranked apps: missing desktop source identity or category")
        identity = record["name"].casefold().strip()
        if identity in names or not slug(record["category"]):
            raise ValueError("ranked apps: duplicate title or empty category")
        names.add(identity)
        product_id = str(record.get(ids[kind], ""))
        source_record = source_records[kind].get(product_id)
        if source_record is None or record != {**source_record, "source_type": kind,
                      "source_as_of_utc": sources[kind]["as_of_utc"]}:
            raise ValueError("ranked apps: selected card differs from source evidence")
        if (record.get("supported_os") != [{"windows": "Windows", "macos": "macOS",
                                             "linux": "Linux"}[kind]]
                or not isinstance(record.get("platform_evidence_url"), str)):
            raise ValueError("ranked apps: missing product-specific desktop evidence")
        listing = urlsplit(record["store_url"])
        evidence = urlsplit(record["platform_evidence_url"])
        query = parse_qs(evidence.query)
        if kind == "windows":
            if (not STORE_ID.fullmatch(product_id) or listing.scheme != "https"
                    or listing.hostname != "www.microsoft.com"
                    or listing.path.lower().split("/")[-1] != product_id.lower()
                    or evidence.scheme != "https" or evidence.hostname != "displaycatalog.mp.microsoft.com"
                    or evidence.path != f"/v7.0/products/{product_id}"
                    or query.get("market", [None])[0] not in {country.upper() for country in record["country_ranks"]}
                    or record.get("product_kind") != "Application"
                    or record.get("platform_evidence") != "Windows.Desktop"):
                raise ValueError("ranked apps: missing product-specific Windows desktop evidence")
        elif kind == "macos":
            if (not product_id.isdigit() or listing.scheme != "https"
                    or listing.hostname != "apps.apple.com"
                    or not listing.path.endswith(f"/id{product_id}")
                    or evidence.scheme != "https" or evidence.hostname != "itunes.apple.com"
                    or evidence.path != "/lookup" or query.get("id") != [product_id]
                    or query.get("country", [None])[0] not in record["country_ranks"]
                    or record.get("platform_evidence") != "mac-software"):
                raise ValueError("ranked apps: missing product-specific macOS evidence")
        else:
            if (not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{3,160}", product_id)
                    or record.get("store_url") != f"https://flathub.org/apps/{product_id}"
                    or record.get("platform_evidence_url") != f"https://flathub.org/api/v2/appstream/{product_id}"
                    or record.get("platform_evidence") != "flatpak-desktop"
                    or not isinstance(record.get("popularity_position"), int)
                    or not 1 <= record["popularity_position"] <= 250):
                raise ValueError("ranked apps: missing product-specific Linux desktop evidence")
        if kind != "linux":
            if not record["country_ranks"]:
                raise ValueError("ranked apps: no country chart position")
            for country, ranks in record["country_ranks"].items():
                limit = 1000 if kind == "windows" else 100
                if country not in COUNTRIES or set(ranks) != {"free"} or not isinstance(ranks["free"], int) or not 1 <= ranks["free"] <= limit:
                    raise ValueError("ranked apps: invalid country chart position")
        platform_counts[kind] += 1
        path = path_for(record)
        expected.add(path)
        if not path.is_file() or path.read_text(encoding="utf-8") != markdown(record, record["source_as_of_utc"]):
            raise ValueError(f"ranked apps: missing or stale Markdown: {path}")
    if len(expected) != 1000 or any(count < 100 for count in platform_counts.values()):
        raise ValueError("ranked apps: insufficient distinct desktop platform coverage")
    if set(MARKDOWN.rglob("*.md")) != expected:
        raise ValueError("ranked apps: unexpected Markdown files")
    return snapshot, records
