"""Validate LOLRMM's attributed RMM research-lead cohort and Markdown pages."""
from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "lolrmm_sources.yml"
PAGES = ROOT / "rmm-candidates" / "rmm"
SLUG = re.compile(r"^[a-z][a-z0-9-]*$")
STAMP = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")


def read_profile(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n") or "\n---\n" not in text:
        raise ValueError(f"{path}: missing front matter")
    head, body = text.split("\n---\n", 1)
    meta = yaml.safe_load(head[4:])
    if not isinstance(meta, dict):
        raise ValueError(f"{path}: invalid front matter")
    return meta, body


def load(complete_slugs: set[str]) -> tuple[dict, list[tuple[dict, str]], list[dict]]:
    data = yaml.safe_load(SOURCE.read_text(encoding="utf-8"))
    if (not isinstance(data, dict) or data.get("source") != "LOLRMM"
            or data.get("source_url") != "https://lolrmm.io/api/rmm_tools.json"
            or data.get("source_license") != "https://github.com/magicsword-io/LOLRMM/blob/main/LICENSE"
            or not STAMP.fullmatch(str(data.get("reviewed_utc", "")))
            or not re.fullmatch(r"[0-9a-f]{64}", str(data.get("source_sha256", "")))):
        raise ValueError("LOLRMM source metadata is invalid")
    records = data.get("records")
    if (not isinstance(records, list) or len(records) != data.get("source_rmm_record_count")
            or len(records) < 250):
        raise ValueError("LOLRMM RMM source record count mismatch")
    groups: dict[str, list[dict]] = defaultdict(list)
    matches = []
    for record in records:
        if not isinstance(record, dict):
            raise ValueError("LOLRMM source record is invalid")
        slug = record.get("product_slug")
        brief = record.get("brief_slug")
        urls = record.get("source_urls")
        if (not isinstance(slug, str) or not SLUG.fullmatch(slug)
                or (brief is not None and (not isinstance(brief, str) or brief not in complete_slugs))
                or not isinstance(record.get("name"), str) or not record["name"].strip()
                or not isinstance(urls, list) or not urls
                or any(not isinstance(url, str) or not re.fullmatch(r"https://lolrmm\.io/tools/[a-z0-9-]+/", url)
                       for url in urls)
                or not isinstance(record.get("source_os_claims"), list)
                or any(os not in ("Windows", "macOS", "Linux") for os in record["source_os_claims"])):
            raise ValueError(f"LOLRMM source record invalid: {record!r}")
        website = record.get("website")
        if website is not None and (not isinstance(website, str) or not website.startswith("https://")
                                   or not urlsplit(website).hostname):
            raise ValueError(f"LOLRMM website invalid: {record['name']}")
        groups[brief or slug].append(record)
        if brief:
            matches.append(record)
    expected = {slug for slug in groups if slug not in complete_slugs}
    found = {path.stem for path in PAGES.glob("*.md")}
    if expected != found:
        raise ValueError(f"LOLRMM candidate pages mismatch: missing {sorted(expected - found)[:5]}, extra {sorted(found - expected)[:5]}")
    candidates = []
    for slug in sorted(expected):
        path = PAGES / f"{slug}.md"
        meta, body = read_profile(path)
        source_urls = list(dict.fromkeys(url for member in groups[slug] for url in member["source_urls"]))
        source_names = list(dict.fromkeys(member["name"] for member in groups[slug]))
        if (meta.get("slug") != slug or meta.get("category") != "rmm"
                or meta.get("status") != "in-progress" or meta.get("source_category") != "RMM"
                or meta.get("source") != "LOLRMM" or meta.get("source_party") != "third-party"
                or meta.get("source_urls") != source_urls
                or meta.get("source_names") != source_names
                or meta.get("source_record_count") != len(groups[slug])
                or not STAMP.fullmatch(str(meta.get("updated_utc", "")))
                or meta.get("updated") != meta["updated_utc"][:10]
                or not isinstance(meta.get("title"), str) or not meta["title"].strip()
                or "## Research status" not in body or "## Credits and sources" not in body
                or "downloadable detection templates" not in body):
            raise ValueError(f"LOLRMM candidate page invalid: {path}")
        candidates.append((meta, body))
    return data, candidates, matches
