#!/usr/bin/env python3
"""Validate and render the separately ranked Asian desktop chart cohort."""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import yaml

from ranked_catalog import (ROOT, STORE_ID, RESEARCH_LINKS as BASE_RESEARCH_LINKS,
                            category_slug, load_exclusions, md_text, research_links)

SOURCE = ROOT / "data" / "rankings" / "asia.json"
MARKDOWN = ROOT / "ranked-asia"
RESEARCH_LINKS = ROOT / "data" / "asia_chart_research.yml"
BASE_SOURCE = ROOT / "data" / "rankings" / "desktop.json"
ASIA_COUNTRIES = {"jp": "Japan", "kr": "South Korea", "in": "India",
                  "sg": "Singapore", "tw": "Taiwan", "hk": "Hong Kong"}
ASIA_LOCALES = {"jp": "ja-jp", "kr": "ko-kr", "in": "en-in",
                "sg": "en-sg", "tw": "zh-tw", "hk": "zh-hk"}
IDENTITY_KEYS = {"windows": "store_id", "macos": "app_store_id"}


def _same_store_product(kind: str, product_id: str, *urls: str) -> bool:
    """Compare stable Store IDs; chart links can switch locale or title slug."""
    if kind not in IDENTITY_KEYS or not product_id:
        return False
    for url in urls:
        if not isinstance(url, str):
            return False
        listing = urlsplit(url)
        if listing.scheme != "https" or listing.query or listing.fragment:
            return False
        parts = listing.path.strip("/").split("/")
        if kind == "windows":
            if (listing.netloc != "www.microsoft.com" or not STORE_ID.fullmatch(product_id)
                    or len(parts) < 4 or parts[1] != "p"
                    or parts[-1].upper() != product_id):
                return False
        elif (listing.netloc != "apps.apple.com" or not product_id.isdigit()
              or len(parts) < 4 or parts[1] != "app"
              or parts[-1] != f"id{product_id}"):
            return False
    return True


def _utc(value: str, label: str) -> datetime:
    if not isinstance(value, str):
        raise ValueError(f"Asia rankings: missing {label}")
    try:
        timestamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"Asia rankings: invalid {label}") from exc
    if (timestamp.tzinfo is None or timestamp.utcoffset().total_seconds() != 0
            or timestamp > datetime.now(timezone.utc)):
        raise ValueError(f"Asia rankings: future or non-UTC {label}")
    return timestamp


def chart_url(kind: str, country: str, rank: int) -> str:
    if kind == "windows":
        base = f"https://www.microsoft.com/{ASIA_LOCALES[country]}/store/top-free/apps/pc"
        offset = ((rank - 1) // 50) * 50
        return base + (f"?skipitems={offset}" if offset else "")
    if kind == "macos":
        return f"https://itunes.apple.com/{country}/rss/topfreemacapps/limit=100/json"
    raise ValueError("Asia rankings: unknown chart platform")


def path_for(record: dict) -> Path:
    kind = record["source_type"]
    if kind == "windows":
        name = f"store-{record['source_id'].lower()}"
    elif kind == "macos":
        name = f"mac-{record['source_id']}"
    else:
        raise ValueError("Asia rankings: unknown chart platform")
    return MARKDOWN / category_slug(record["category"]) / f"{name}.md"


def _brief_link(record: dict, link: dict) -> dict:
    """Require the same Store product ID and a reviewed process for its OS."""
    if (link.get("source_type") != record["source_type"]
            or str(link.get("source_id")) != record["source_id"]
            or not _same_store_product(record["source_type"], record["source_id"],
                                       link.get("identity_source"), record["store_url"])):
        raise ValueError("Asia chart research: identity source differs from cohort")
    slug = link.get("brief_slug")
    if not isinstance(slug, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", slug):
        raise ValueError("Asia chart research: invalid brief slug")
    paths = list((ROOT / "apps").rglob(f"{slug}.md"))
    if len(paths) != 1:
        raise ValueError("Asia chart research: brief must exist exactly once")
    raw = paths[0].read_text(encoding="utf-8")
    meta = yaml.safe_load(raw.split("\n---\n", 1)[0][4:])
    os_name = record["supported_os"][0]
    kind = record["source_type"]
    indicators = (meta.get("indicators", {}).get("binaries", []) if kind == "windows"
                  else meta.get("platform_indicators", {}).get("macOS", {}).get("processes", []))
    paths = (meta.get("indicators", {}).get("paths", []) if kind == "windows"
             else meta.get("platform_indicators", {}).get("macOS", {}).get("paths", []))
    same_title = meta.get("title", "").casefold() == record["name"].casefold()
    vendor_hosts = {urlsplit(meta.get("website", "")).hostname,
                    *meta.get("first_party_domains", [])}
    alias = any(
        isinstance(item, dict)
        and item.get("source_type") == kind
        and str(item.get("source_id")) == record["source_id"]
        and item.get("name") == record["name"]
        and _same_store_product(kind, record["source_id"],
                                item.get("identity_source"), record["store_url"])
        and isinstance(item.get("scope_note"), str) and item["scope_note"].strip()
        and isinstance(item.get("corroboration_source"), str)
        and urlsplit(item["corroboration_source"]).scheme == "https"
        and (record["source_id"].lower() in item["corroboration_source"].lower()
             or any(host and (urlsplit(item["corroboration_source"]).hostname == host
                               or (urlsplit(item["corroboration_source"]).hostname or "").endswith("." + host))
                    for host in vendor_hosts))
        for item in meta.get("chart_aliases", [])
    )
    active = [item for item in indicators if isinstance(item, dict) and item.get("detect", True)
              and str(item.get("source", "")).startswith("https://")]
    guarded_markers = {item["command_line_marker"] for item in active
                       if item.get("require_marker") and item.get("command_line_marker")}
    path_evidence = any(
        isinstance(item, dict) and str(item.get("source", "")).startswith("https://")
        and (item.get("detect", True)
             or (guarded_markers and str(item.get("value", "")).startswith("/Applications/")
                 and ".app/Contents/" in str(item.get("value", ""))
                 and any(str(item["value"]).endswith(marker) for marker in guarded_markers)))
        for item in paths)
    if (not (same_title or alias) or meta.get("slug") != slug
            or meta.get("presence_mode", "endpoint") != "endpoint"
            or not any(item.get("name") == os_name for item in meta.get("supported_os", []))
            or not active or (kind == "macos" and not path_evidence)):
        raise ValueError(f"Asia chart research: {kind} {record['source_id']} lacks product/OS evidence")
    if not isinstance(link.get("scope_note"), str) or not link["scope_note"].strip():
        raise ValueError("Asia chart research: scope note required")
    _utc(link.get("reviewed_utc"), "link review time")
    return link


def research_links_for(records: list[dict]) -> dict[tuple[str, str], dict]:
    payload = yaml.safe_load(RESEARCH_LINKS.read_text(encoding="utf-8"))
    if not isinstance(payload, dict) or not isinstance(payload.get("links"), list):
        raise ValueError("Asia chart research: links must be a list")
    _utc(payload.get("reviewed_utc"), "chart research review time")
    by_id = {(record["source_type"], record["source_id"]): record for record in records}
    base_records = json.loads(BASE_SOURCE.read_text(encoding="utf-8"))["applications"]
    inherited = research_links(base_records)
    result = {key: link for key, link in inherited.items() if key in by_id}
    for key, link in result.items():
        record = by_id[key]
        if not _same_store_product(key[0], key[1], link.get("identity_source"), record["store_url"]):
            raise ValueError("Asia chart research: inherited product ID differs from cohort")
    # A reviewed base link can leave the top 1,000 while its exact Store item
    # remains in Asia's first 50. Validate it against the active Asia record;
    # do not lose the brief merely because the base ranking dropped it.
    base_payload = yaml.safe_load(BASE_RESEARCH_LINKS.read_text(encoding="utf-8"))
    explicit = {(item.get("source_type"), str(item.get("source_id")))
                for item in payload["links"] if isinstance(item, dict)}
    for link in base_payload["links"]:
        key = link["source_type"], str(link["source_id"])
        if key in by_id and key not in result and key not in explicit:
            result[key] = _brief_link(by_id[key], {**link,
                "reviewed_utc": link.get("reviewed_utc", base_payload["reviewed_utc"])})
    seen = set(result)
    for link in payload["links"]:
        if not isinstance(link, dict) or link.get("source_type") not in IDENTITY_KEYS:
            raise ValueError("Asia chart research: invalid source type")
        key = link["source_type"], str(link.get("source_id", ""))
        if key in seen or not _same_store_product(key[0], key[1], link.get("identity_source")):
            raise ValueError("Asia chart research: invalid or duplicate source identity")
        seen.add(key)
        if key not in by_id:
            # A reviewed product can leave the top 50. Keep its source review
            # dormant; _brief_link runs again if that exact Store ID returns.
            _utc(link.get("reviewed_utc", payload["reviewed_utc"]), "link review time")
            continue
        result[key] = _brief_link(by_id[key], {**link,
                         "reviewed_utc": link.get("reviewed_utc", payload["reviewed_utc"])})
    return result


def markdown(record: dict, as_of: str, links: dict[tuple[str, str], dict]) -> str:
    kind = record["source_type"]
    link = links.get((kind, record["source_id"]))
    updated_at = max(_utc(as_of, "snapshot time"),
                     _utc(link["reviewed_utc"], "link review time") if link else
                     _utc(as_of, "snapshot time"))
    updated = updated_at.isoformat(timespec="seconds").replace("+00:00", "Z")
    metadata = {"title": record["name"], "slug": path_for(record).stem,
                "category": category_slug(record["category"]),
                "publisher": record["publisher"], "source_type": kind,
                "source_id": record["source_id"], "supported_os": record["supported_os"],
                "platform_evidence": record["platform_evidence"],
                "platform_evidence_url": record["platform_evidence_url"],
                "updated_utc": updated,
                "status": "completed" if link else "in-progress",
                "asia_position": record["position"]}
    if link:
        metadata["research_brief"] = link["brief_slug"]
    rows = ["---", yaml.safe_dump(metadata, sort_keys=False, allow_unicode=True).strip(), "---", "",
            f"# {md_text(record['name'])}", "", "## Application identity", "",
            f"- **Asia cohort position:** {record['position']} of 50. This is a selection order, not a regional market-share rank.",
            f"- **Publisher display name:** {md_text(record['publisher'])} ([product metadata]({record['platform_evidence_url']}); official store source for chart and package identity)",
            f"- **Store category:** {md_text(record['category'])}",
            f"- **Store product ID:** `{record['source_id']}`",
            f"- **Supported OS:** {record['supported_os'][0]} ([product-specific platform evidence]({record['platform_evidence_url']}); {record['platform_evidence']}).",
            f"- **Product listing:** [{record['source_party']} Store]({record['store_url']})",
            f"- **Chart snapshot:** {as_of} UTC", "", "## Asian market chart positions", "",
            "Market | Top Free desktop apps | Chart source", "--- | ---: | ---"]
    for country, rank in record["country_ranks"].items():
        rows.append(f"{ASIA_COUNTRIES[country]} | {rank['free']} | [Official {record['supported_os'][0]} chart]({chart_url(kind, country, rank['free'])})")
    if link:
        rows += ["", "## Status", "", "**Completed.**",
                 f"The product-specific [researched brief](https://midnightcomms.github.io/app-brief/apps/{link['brief_slug']}/index.html) contains sourced {record['supported_os'][0]} endpoint evidence and detection downloads. {md_text(link['scope_note'])} The chart position is a popularity signal, not evidence of use on a particular endpoint.", ""]
    else:
        rows += ["", "## Status", "", "**In progress.**",
                 "This store-listed desktop application has not yet been linked to a product-specific reviewed brief for this OS. No process, signer, path, network, or detection claim is made here. A chart position does not prove installation on an endpoint.", ""]
    return "\n".join(rows)


def write_markdown(snapshot: dict) -> None:
    links = research_links_for(snapshot["applications"])
    if MARKDOWN.exists():
        for old in MARKDOWN.rglob("*.md"):
            old.unlink()
    for record in snapshot["applications"]:
        path = path_for(record)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(markdown(record, snapshot["as_of_utc"], links), encoding="utf-8")


def load() -> tuple[dict, list[dict], dict[tuple[str, str], dict]]:
    snapshot = json.loads(SOURCE.read_text(encoding="utf-8"))
    if not isinstance(snapshot, dict):
        raise ValueError("Asia rankings: snapshot must be an object")
    records = snapshot.get("applications", [])
    markets = snapshot.get("markets")
    if (snapshot.get("source") != "Asia desktop application charts"
            or len(records) != 50 or snapshot.get("region") != "Asia"
            or not isinstance(markets, dict) or set(markets) != set(ASIA_COUNTRIES)):
        raise ValueError("Asia rankings: expected 50 records and six official market feeds")
    _utc(snapshot.get("as_of_utc"), "snapshot time")
    for country, sources in markets.items():
        if (not isinstance(sources, dict)
                or sources.get("name") != ASIA_COUNTRIES[country]
                or sources.get("windows_chart_url") != chart_url("windows", country, 1)
                or sources.get("macos_chart_url") != chart_url("macos", country, 1)
                or not 40 <= sources.get("windows_count", 0) <= 50
                or not 90 <= sources.get("macos_count", 0) <= 100):
            raise ValueError("Asia rankings: missing source chart provenance")
    exclusions = load_exclusions()
    seen_ids = set()
    seen_titles = set()
    links = research_links_for(records)
    expected_paths = set()
    for position, record in enumerate(records, 1):
        if not isinstance(record, dict):
            raise ValueError("Asia rankings: record must be an object")
        kind = record.get("source_type")
        product_id = record.get("source_id")
        if (kind not in IDENTITY_KEYS or record.get("position") != position
                or not isinstance(product_id, str)
                or str(record.get(IDENTITY_KEYS.get(kind, ""), "")) != product_id
                or not all(isinstance(record.get(x), str) and record[x].strip()
                           for x in ("name", "publisher", "category", "store_url"))
                or not category_slug(record["category"])):
            raise ValueError("Asia rankings: invalid or incomplete product identity")
        key = kind, product_id
        title = record["name"].casefold().strip()
        if key in seen_ids or key in exclusions or title in seen_titles:
            raise ValueError("Asia rankings: duplicate or excluded desktop product")
        seen_ids.add(key)
        seen_titles.add(title)
        country = record.get("selection_market")
        ranks = record.get("country_ranks")
        if (country not in ASIA_COUNTRIES or not isinstance(ranks, dict)
                or not ranks or country not in ranks or not isinstance(ranks[country], dict)
                or record.get("selection_rank") != ranks[country].get("free")
                or record.get("chart_url") != chart_url(kind, country, record["selection_rank"])
                or record.get("source_party") != {"windows": "Microsoft", "macos": "Apple"}[kind]
                or record.get("source_as_of_utc") != snapshot["as_of_utc"]):
            raise ValueError("Asia rankings: invalid market selection or source URL")
        for market, value in ranks.items():
            limit = 50 if kind == "windows" else 100
            if (market not in ASIA_COUNTRIES or not isinstance(value, dict)
                    or set(value) != {"free"} or not isinstance(value["free"], int)
                    or not 1 <= value["free"] <= limit):
                raise ValueError("Asia rankings: invalid country rank")
        listing = urlsplit(record["store_url"])
        evidence = urlsplit(record.get("platform_evidence_url", ""))
        query = parse_qs(evidence.query)
        if kind == "windows":
            if (not STORE_ID.fullmatch(product_id)
                    or listing.scheme != "https" or listing.hostname != "www.microsoft.com"
                    or listing.path.lower().split("/")[-1] != product_id.lower()
                    or evidence.scheme != "https" or evidence.hostname != "displaycatalog.mp.microsoft.com"
                    or evidence.path != f"/v7.0/products/{product_id}"
                    or query.get("market") != [country.upper()]
                    or query.get("languages") != ["en-US"]
                    or record.get("platform_evidence") != "Windows.Desktop"
                    or record.get("supported_os") != ["Windows"]):
                raise ValueError("Asia rankings: invalid Windows.Desktop product evidence")
        else:
            if (not product_id.isdigit() or listing.scheme != "https"
                    or listing.hostname != "apps.apple.com"
                    or not listing.path.endswith(f"/id{product_id}")
                    or evidence.scheme != "https" or evidence.hostname != "itunes.apple.com"
                    or evidence.path != "/lookup" or query.get("id") != [product_id]
                    or query.get("country") != [country]
                    or record.get("platform_evidence") != "mac-software"
                    or record.get("supported_os") != ["macOS"]):
                raise ValueError("Asia rankings: invalid mac-software product evidence")
        path = path_for(record)
        expected_paths.add(path)
        if not path.is_file() or path.read_text(encoding="utf-8") != markdown(record, snapshot["as_of_utc"], links):
            raise ValueError(f"Asia rankings: missing or stale Markdown: {path}")
    if set(MARKDOWN.rglob("*.md")) != expected_paths:
        raise ValueError("Asia rankings: unexpected Markdown file")
    return snapshot, records, links
