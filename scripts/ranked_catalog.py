"""Validate and render source-linked desktop chart records."""

from __future__ import annotations

import json
import hashlib
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "rankings" / "desktop.json"
MARKDOWN = ROOT / "ranked-apps"
RESEARCH_LINKS = ROOT / "data" / "chart_research.yml"
EXCLUSIONS = ROOT / "data" / "chart_exclusions.yml"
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
IDENTITY_KEYS = {"windows": "store_id", "macos": "app_store_id", "linux": "app_id"}


def load_exclusions(sources: dict[str, dict] | None = None) -> dict[tuple[str, str], dict]:
    """Reject reviewed non-applications and misleading exact store identities.

    Source snapshots may retain these rows for provenance. Only the 1,000-card
    desktop selection and generated chart pages omit them.
    """
    payload = yaml.safe_load(EXCLUSIONS.read_text(encoding="utf-8"))
    if not isinstance(payload, dict) or payload.get("version") != 1 or not isinstance(payload.get("exclusions"), list):
        raise ValueError("chart exclusions: expected version 1 and an exclusions list")
    result = {}
    for entry in payload["exclusions"]:
        if not isinstance(entry, dict) or entry.get("source_type") not in IDENTITY_KEYS:
            raise ValueError("chart exclusions: invalid source type")
        kind = entry["source_type"]
        product_id = str(entry.get("source_id", ""))
        key = (kind, product_id)
        if key in result or (kind == "windows" and not STORE_ID.fullmatch(product_id)) or (
                kind == "macos" and not product_id.isdigit()) or (
                kind == "linux" and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{3,160}", product_id)):
            raise ValueError("chart exclusions: duplicate or invalid product ID")
        if entry.get("reason_code") not in {"non-application", "misleading-publisher"}:
            raise ValueError("chart exclusions: invalid reason code")
        for field in ("name", "publisher", "reason"):
            value = entry.get(field)
            if not isinstance(value, str) or not value.strip() or any(ord(char) < 32 for char in value):
                raise ValueError(f"chart exclusions: invalid {field}")
        if len(entry["reason"].strip()) < 25:
            raise ValueError("chart exclusions: reason needs product-specific detail")
        store_url = entry.get("store_url")
        listing = urlsplit(store_url) if isinstance(store_url, str) else None
        expected_host = {"windows": "www.microsoft.com", "macos": "apps.apple.com",
                         "linux": "flathub.org"}[kind]
        if not listing or listing.scheme != "https" or listing.hostname != expected_host or (
                kind == "windows" and listing.path.lower().split("/")[-1] != product_id.lower()) or (
                kind == "macos" and not listing.path.endswith(f"/id{product_id}")) or (
                kind == "linux" and store_url != f"https://flathub.org/apps/{product_id}"):
            raise ValueError("chart exclusions: store URL does not identify exact product")
        evidence = entry.get("evidence_urls")
        if not isinstance(evidence, list) or not evidence or any(
                not isinstance(url, str) or urlsplit(url).scheme != "https" or not urlsplit(url).hostname
                for url in evidence):
            raise ValueError("chart exclusions: evidence URLs must be public HTTPS sources")
        try:
            reviewed = datetime.fromisoformat(entry["reviewed_utc"].replace("Z", "+00:00"))
        except (KeyError, AttributeError, ValueError) as exc:
            raise ValueError("chart exclusions: invalid UTC review time") from exc
        if reviewed.tzinfo is None or reviewed.utcoffset().total_seconds() != 0 or reviewed > datetime.now(timezone.utc):
            raise ValueError("chart exclusions: future or non-UTC review time")
        if sources and kind in sources:
            match = next((record for record in sources[kind]["applications"]
                          if str(record[IDENTITY_KEYS[kind]]) == product_id), None)
            if match and any(entry[field] != match[source_field] for field, source_field in (
                    ("name", "name"), ("publisher", "publisher"), ("store_url", "store_url"))):
                raise ValueError("chart exclusions: exact source identity changed; review again")
        result[key] = entry
    return result


def slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def category_slug(value: str) -> str:
    """Normalize source category spellings without rewriting source evidence."""
    category = slug(value)
    return {"remoteaccess": "remote-access"}.get(category, category)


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
    return MARKDOWN / category_slug(record["category"]) / f"{name}.md"


def chart_url(country: str, rank: int) -> str:
    url = f"https://www.microsoft.com/{LOCALES[country]}/store/top-free/apps/pc"
    offset = ((rank - 1) // 50) * 50
    return url + (f"?skipitems={offset}" if offset else "")


def mac_chart_url(country: str) -> str:
    return f"https://itunes.apple.com/{country}/rss/topfreemacapps/limit=100/json"


def _store_url_identifies(kind: str, product_id: str, value: object) -> bool:
    """Match a Store listing by its pinned host, path type, and immutable ID.

    Locale and marketing slug can change between chart snapshots. Neither is
    sufficient to establish product identity; the Store ID is.
    """
    if not isinstance(value, str) or "?" in value or "#" in value:
        return False
    try:
        listing = urlsplit(value)
    except ValueError:
        return False
    host = {"windows": "www.microsoft.com", "macos": "apps.apple.com",
            "linux": "flathub.org"}.get(kind)
    if not host or listing.scheme != "https" or listing.netloc.lower() != host:
        return False
    if kind == "linux":
        return (bool(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{3,160}", product_id))
                and listing.path == f"/apps/{product_id}")
    if kind == "windows":
        if not STORE_ID.fullmatch(product_id):
            return False
        match = re.fullmatch(r"/([a-z]{2}-[a-z]{2})/p/([^/]+)/([a-z0-9]{12})",
                             listing.path, re.IGNORECASE)
        if not match or match[3].upper() != product_id:
            return False
    else:
        if not product_id.isdigit():
            return False
        match = re.fullmatch(r"/([a-z]{2})/app/([^/]+)/id([0-9]+)", listing.path,
                             re.IGNORECASE)
        if not match or match[3] != product_id:
            return False
    marketing_slug = match[2]
    if re.search(r"%(?![0-9a-fA-F]{2})", marketing_slug):
        return False
    decoded = unquote(marketing_slug)
    return bool(decoded and decoded not in {".", ".."} and
                all(ord(char) >= 32 and char not in "/\\" for char in decoded))


def research_links(records: list[dict]) -> dict[tuple[str, str], dict]:
    """Allow a chart card to cite a brief only when its own OS has endpoint evidence."""
    payload = yaml.safe_load(RESEARCH_LINKS.read_text(encoding="utf-8"))
    if not isinstance(payload, dict) or not isinstance(payload.get("links"), list):
        raise ValueError("chart research: links must be a list")
    try:
        checked = datetime.fromisoformat(payload["reviewed_utc"].replace("Z", "+00:00"))
    except (KeyError, AttributeError, ValueError) as exc:
        raise ValueError("chart research: invalid review timestamp") from exc
    if checked.tzinfo is None or checked > datetime.now(timezone.utc):
        raise ValueError("chart research: future or naive review timestamp")
    by_id = {(item["source_type"], str(item[IDENTITY_KEYS[item["source_type"]]])): item
             for item in records}
    result = {}
    seen = set()
    for link in payload["links"]:
        if not isinstance(link, dict) or link.get("source_type") not in IDENTITY_KEYS:
            raise ValueError("chart research: invalid source type")
        key = (link["source_type"], str(link.get("source_id", "")))
        if key in seen or not _store_url_identifies(*key, link.get("identity_source")):
            raise ValueError("chart research: unknown, duplicate, or mismatched product identity")
        seen.add(key)
        slug_value = link.get("brief_slug")
        if not isinstance(slug_value, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", slug_value):
            raise ValueError("chart research: invalid brief slug")
        if not isinstance(link.get("scope_note"), str) or not link["scope_note"].strip():
            raise ValueError("chart research: source scope note is required")
        review_time = link.get("reviewed_utc", payload["reviewed_utc"])
        try:
            review_date = datetime.fromisoformat(review_time.replace("Z", "+00:00"))
        except (AttributeError, ValueError) as exc:
            raise ValueError("chart research: invalid per-link review timestamp") from exc
        if review_date.tzinfo is None or review_date > datetime.now(timezone.utc):
            raise ValueError("chart research: future or naive per-link review timestamp")
        record = by_id.get(key)
        if record is None:
            # Reviewed research may outlive a product's place in the top 1,000.
            # It cannot promote any current card until this exact ID reappears.
            continue
        if not _store_url_identifies(*key, record.get("store_url")):
            raise ValueError("chart research: current Store URL does not identify pinned product")
        paths = list((ROOT / "apps").rglob(f"{slug_value}.md"))
        if len(paths) != 1:
            raise ValueError("chart research: reviewed brief must exist exactly once")
        raw = paths[0].read_text(encoding="utf-8")
        meta = yaml.safe_load(raw.split("\n---\n", 1)[0][4:])
        os_name = {"windows": "Windows", "macos": "macOS", "linux": "Linux"}[key[0]]
        indicator_list = (meta.get("indicators", {}).get("binaries", []) if key[0] == "windows"
                          else meta.get("platform_indicators", {}).get(os_name, {}).get("processes", []))
        path_list = (meta.get("indicators", {}).get("paths", []) if key[0] == "windows"
                     else meta.get("platform_indicators", {}).get(os_name, {}).get("paths", []))
        same_title = meta.get("title", "").casefold() == record["name"].casefold()
        party_hosts = {urlsplit(meta.get("website", "")).hostname, *meta.get("first_party_domains", [])}
        matching_name_aliases = [item for item in meta.get("chart_aliases", [])
                                 if isinstance(item, dict) and item.get("source_type") == key[0]
                                 and item.get("name") == record["name"]]
        alias = any(
            isinstance(item, dict)
            and str(item.get("source_id")) == key[1]
            and _store_url_identifies(*key, item.get("identity_source"))
            and (item["identity_source"] == record["store_url"] or
                 (item["identity_source"] == link["identity_source"] and
                  slug(item["name"]) == slug(unquote(
                      urlsplit(link["identity_source"]).path.split("/")[-2]))))
            and isinstance(item.get("corroboration_source"), str)
            and urlsplit(item["corroboration_source"]).scheme == "https"
            and (key[1].lower() in item["corroboration_source"].lower()
                 or any(host and (urlsplit(item["corroboration_source"]).hostname == host
                                   or (urlsplit(item["corroboration_source"]).hostname or "").endswith("." + host))
                        for host in party_hosts))
            and isinstance(item.get("scope_note"), str)
            and item["scope_note"].strip()
            for item in matching_name_aliases
        )
        if not same_title and not alias:
            if matching_name_aliases:
                raise ValueError(f"chart research: {key} / {slug_value}: brief lacks product and OS-specific endpoint evidence")
            # A localized or changed chart title needs a newly reviewed alias.
            # The card remains visible, but cannot claim completed research.
            continue
        guarded_markers = {x["command_line_marker"] for x in indicator_list
                           if isinstance(x, dict) and x.get("detect", True)
                           and x.get("require_marker") and x.get("command_line_marker")}
        guarded_image_paths = {x["image_path_guard"] for x in indicator_list
                               if isinstance(x, dict) and x.get("detect", True)
                               and isinstance(x.get("image_path_guard"), str)}
        path_evidence = any(isinstance(x, dict)
                            and str(x.get("source", "")).startswith("https://")
                            and (x.get("detect", True) or
                                 (key[0] == "macos" and x.get("value") in guarded_image_paths) or
                                 (key[0] == "linux" and guarded_markers
                                  and str(x.get("value", "")).startswith("/app/")
                                  and key[1].lower() in str(x["source"]).lower()) or
                                 (key[0] == "macos" and
                                  any(str(x.get("value", "")).endswith(marker) for marker in guarded_markers)
                                  and str(x["value"]).startswith("/Applications/")
                                  and ".app/Contents/" in str(x["value"])))
                            for x in path_list)
        if (meta.get("slug") != slug_value or meta.get("presence_mode", "endpoint") != "endpoint"
                or not any(x.get("name") == os_name for x in meta.get("supported_os", []))
                or not any(isinstance(x, dict) and x.get("detect", True) and
                           str(x.get("source", "")).startswith("https://") for x in indicator_list)
                or (key[0] != "windows" and not path_evidence)):
            raise ValueError(f"chart research: {key} / {slug_value}: brief lacks product and OS-specific endpoint evidence")
        result[key] = {**link, "reviewed_utc": review_time}
    return result


def research_key(record: dict) -> tuple[str, str]:
    kind = record["source_type"]
    return kind, str(record[{"windows": "store_id", "macos": "app_store_id", "linux": "app_id"}[kind]])


def markdown(record: dict, as_of: str, links: dict | None = None) -> str:
    kind = record["source_type"]
    if links is None:
        links = research_links(json.loads(SOURCE.read_text(encoding="utf-8"))["applications"])
    link = links.get(research_key(record))
    metadata = {"title": record["name"], "slug": path_for(record).stem,
                "category": category_slug(record["category"]), "publisher": record["publisher"],
                "source_type": kind, "supported_os": record["supported_os"],
                "platform_evidence": record["platform_evidence"],
                "platform_evidence_url": record["platform_evidence_url"],
                "updated_utc": max(as_of, link["reviewed_utc"]) if link else as_of,
                "status": "completed" if link else "in-progress"}
    if link:
        metadata["research_brief"] = link["brief_slug"]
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
    if link:
        lines += ["", "## Status", "", "**Completed.**",
                  f"A product-specific [researched brief](https://midnightcomms.github.io/app-brief/apps/{link['brief_slug']}/index.html) contains sourced {record['supported_os'][0]} process and path observations, company and TPRM context, signing review, CPE/CVE review, and validated detection downloads. {md_text(link['scope_note'])} The chart position is a popularity signal, not evidence of use on a particular endpoint.", ""]
    else:
        lines += ["", "## Status", "", "**In progress.**",
                  "This is a source-linked desktop chart card. Product ownership beyond the store publisher display name, founding year, country of origin, signing names, process names, folders, network destinations, CPE/CVEs, and threat intelligence have not been reviewed for this product. No Sigma, Defender KQL, or LogScale template is published for this card. A chart or collection position is a popularity signal, not evidence of use on a specific endpoint or in a workplace.", ""]
    return "\n".join(lines)


def write_markdown(snapshot: dict) -> None:
    links = research_links(snapshot["applications"])
    if MARKDOWN.exists():
        for old in MARKDOWN.rglob("*.md"):
            old.unlink()
    for record in snapshot["applications"]:
        target = path_for(record)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(markdown(record, record["source_as_of_utc"], links), encoding="utf-8")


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
    exclusions = load_exclusions(sources)
    ids = IDENTITY_KEYS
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
    links = research_links(records)
    for record in records:
        kind = record.get("source_type")
        if kind not in source_files or not all(record.get(k) for k in ("name", "publisher", "category", "store_url")):
            raise ValueError("ranked apps: missing desktop source identity or category")
        identity = record["name"].casefold().strip()
        if identity in names or not slug(record["category"]):
            raise ValueError("ranked apps: duplicate title or empty category")
        names.add(identity)
        product_id = str(record.get(ids[kind], ""))
        if (kind, product_id) in exclusions:
            raise ValueError("ranked apps: excluded exact store identity is still selected")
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
        if not path.is_file() or path.read_text(encoding="utf-8") != markdown(record, record["source_as_of_utc"], links):
            raise ValueError(f"ranked apps: missing or stale Markdown: {path}")
    if len(expected) != 1000 or any(count < 100 for count in platform_counts.values()):
        raise ValueError("ranked apps: insufficient distinct desktop platform coverage")
    if set(MARKDOWN.rglob("*.md")) != expected:
        raise ValueError("ranked apps: unexpected Markdown files")
    return snapshot, records
