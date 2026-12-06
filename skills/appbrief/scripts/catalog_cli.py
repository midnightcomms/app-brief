#!/usr/bin/env python3
"""Read-only search of the published or locally built AppBrief catalog."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path, PurePosixPath
from urllib.error import HTTPError
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


CATALOG_URL = "https://midnightcomms.github.io/app-brief/catalog.json"
SITE_ROOT = "https://midnightcomms.github.io/app-brief/"
MAX_BYTES = 32 * 1024 * 1024


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, newurl):
        raise HTTPError(request.full_url, code, "Catalog redirect refused", headers, fp)


def load_catalog(path: str | None) -> dict:
    if path:
        with Path(path).open("rb") as stream:
            data = stream.read(MAX_BYTES + 1)
    else:
        request = Request(CATALOG_URL, headers={"Accept": "application/json"}, method="GET")
        with build_opener(NoRedirect).open(request, timeout=20) as response:
            data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("Catalog exceeds the 32 MiB read limit")
    catalog = json.loads(data)
    if not isinstance(catalog, dict) or catalog.get("schema_version") != 3:
        raise ValueError("Unsupported AppBrief catalog schema version")
    if not isinstance(catalog.get("applications"), list) or not isinstance(catalog.get("ranked_applications"), list):
        raise ValueError("Catalog is missing application arrays")
    return catalog


def site_url(relative: str | None) -> str | None:
    if not relative:
        return None
    parsed = urlsplit(relative)
    decoded_path = unquote(parsed.path)
    if parsed.scheme or parsed.netloc or decoded_path.startswith("/") or "\\" in decoded_path or ".." in PurePosixPath(decoded_path).parts:
        raise ValueError(f"Unsafe site-relative path in catalog: {relative}")
    return urljoin(SITE_ROOT, relative)


def indicator_terms(value) -> list[str]:
    if isinstance(value, list):
        return [term for item in value for term in indicator_terms(item)]
    if isinstance(value, dict):
        terms = []
        for key, item in value.items():
            if key in {"value", "subject", "signer_name", "name", "command_line_marker"} and isinstance(item, str):
                terms.append(item)
            elif isinstance(item, (dict, list)):
                terms.extend(indicator_terms(item))
        return terms
    return []


def record_score(record: dict, kind: str, query: str) -> int:
    if kind == "brief":
        profile = record.get("profile") or {}
        title = str(profile.get("title", ""))
        slug = str(record.get("slug", ""))
        vendor = str(profile.get("vendor", ""))
        other = [record.get("category", ""), profile.get("website", "")]
        other.extend(indicator_terms(profile.get("indicators", {})))
        other.extend(indicator_terms(profile.get("platform_indicators", {})))
        other.extend(indicator_terms(profile.get("signing_review", {})))
    else:
        title = str(record.get("title", ""))
        slug = str(record.get("source_id", ""))
        vendor = str(record.get("publisher", ""))
        other = [record.get("category", ""), record.get("store_url", "")]
    title, slug, vendor = title.casefold(), slug.casefold(), vendor.casefold()
    if query in {title, slug}:
        return 100
    if title.startswith(query):
        return 80
    if query in title:
        return 60
    if query in vendor:
        return 40
    if any(query in str(term).casefold() for term in other):
        return 20
    return 0


def brief_summary(record: dict) -> dict:
    profile = record.get("profile") or {}
    return {
        "record_type": "brief",
        "slug": record.get("slug"),
        "category": record.get("category"),
        "title": profile.get("title"),
        "vendor": profile.get("vendor"),
        "status": record.get("status"),
        "supported_os": [item.get("name") for item in profile.get("supported_os", []) if isinstance(item, dict)],
        "updated_utc": profile.get("updated_utc"),
        "page_url": site_url(record.get("page")),
        "source_markdown": record.get("source_markdown"),
    }


def chart_summary(record: dict) -> dict:
    return {
        "record_type": "chart",
        "source_type": record.get("source_type"),
        "source_id": record.get("source_id"),
        "category": record.get("category"),
        "title": record.get("title"),
        "publisher": record.get("publisher"),
        "status": record.get("status"),
        "supported_os": record.get("supported_os"),
        "chart_page_url": site_url(record.get("chart_page")),
        "research_brief_url": site_url(record.get("research_brief")),
        "related_brief_url": site_url(record.get("related_brief")),
        "source_markdown": record.get("source_markdown"),
    }


def search(catalog: dict, args: argparse.Namespace) -> dict:
    query = args.term.strip().casefold()
    if not query:
        raise ValueError("Search term cannot be empty")
    hits = []
    for kind, key, summarize in (
        ("brief", "applications", brief_summary),
        ("chart", "ranked_applications", chart_summary),
    ):
        if args.type not in {"all", kind}:
            continue
        for record in catalog[key]:
            if args.category and record.get("category") != args.category:
                continue
            score = record_score(record, kind, query)
            if score:
                hits.append((score, str(record.get("title") or (record.get("profile") or {}).get("title", "")).casefold(), summarize(record)))
    hits.sort(key=lambda item: (-item[0], item[1]))
    return {
        "schema_version": catalog["schema_version"],
        "generated_utc": catalog.get("generated_utc"),
        "query": args.term,
        "matching_records": len(hits),
        "results": [item[2] for item in hits[: args.limit]],
    }


def show(catalog: dict, args: argparse.Namespace) -> dict:
    matches = [record for record in catalog["applications"] if record.get("slug") == args.slug and (not args.category or record.get("category") == args.category)]
    if not matches:
        raise ValueError(f"No reviewed brief with slug {args.slug!r}")
    if len(matches) > 1:
        raise ValueError(f"Ambiguous slug; specify --category from {sorted(record['category'] for record in matches)}")
    record = matches[0]
    result = dict(record)
    result["page_url"] = site_url(record.get("page"))
    result["detection_urls"] = {
        kind: [site_url(path) for path in paths]
        for kind, paths in (record.get("detections") or {}).items()
    }
    return {"schema_version": catalog["schema_version"], "generated_utc": catalog.get("generated_utc"), "application": result}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", help="Read a local catalog.json instead of the pinned public URL")
    commands = parser.add_subparsers(dest="command", required=True)
    find = commands.add_parser("search", help="Search brief and chart source records")
    find.add_argument("term")
    find.add_argument("--type", choices=("all", "brief", "chart"), default="all")
    find.add_argument("--category")
    find.add_argument("--limit", type=int, default=10)
    detail = commands.add_parser("show", help="Show a reviewed brief by slug")
    detail.add_argument("slug")
    detail.add_argument("--category")
    args = parser.parse_args()
    try:
        if args.command == "search" and not 1 <= args.limit <= 100:
            raise ValueError("--limit must be between 1 and 100")
        catalog = load_catalog(args.catalog)
        result = search(catalog, args) if args.command == "search" else show(catalog, args)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"AppBrief catalog error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
