"""Validate LOLRMM's attributed RMM research-lead cohort and Markdown pages."""
from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "lolrmm_sources.yml"
EXCLUSIONS = ROOT / "data" / "lolrmm_exclusions.yml"
ADMISSIONS = ROOT / "data" / "lolrmm_admissions.yml"
PAGES = ROOT / "rmm-candidates" / "rmm"
SLUG = re.compile(r"^[a-z][a-z0-9-]*$")
STAMP = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")


def load_exclusions(records: list[dict] | None = None) -> dict[str, dict]:
    """Return reviewed source identities withheld from the public research queue.

    The raw LOLRMM snapshot is retained. Exclusion requires a named, dated reason
    and a source-specific detail URL so a future import cannot silently resurrect
    an unverified card or accidentally hide another product with the same name.
    """
    data = yaml.safe_load(EXCLUSIONS.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("version") != 1 or not isinstance(data.get("exclusions"), list):
        raise ValueError("LOLRMM exclusions are invalid")
    known = {url: record for record in (records or []) for url in record.get("source_urls", [])}
    excluded: dict[str, dict] = {}
    for item in data["exclusions"]:
        if not isinstance(item, dict):
            raise ValueError("LOLRMM exclusion is invalid")
        url = item.get("source_url")
        if (not isinstance(url, str) or not re.fullmatch(r"https://lolrmm\.io/tools/[a-z0-9-]+/", url)
                or url in excluded or not isinstance(item.get("name"), str)
                or not item["name"].strip() or not isinstance(item.get("reason"), str)
                or len(item["reason"].strip()) < 25 or not STAMP.fullmatch(str(item.get("reviewed_utc", "")))
                or not isinstance(item.get("checked_urls"), list)
                or not item["checked_urls"]
                or any(not isinstance(link, str) or not link.startswith("https://")
                       or not urlsplit(link).hostname for link in item["checked_urls"])):
            raise ValueError(f"LOLRMM exclusion invalid: {item!r}")
        if records is not None and (url not in known or item["name"] != known[url]["name"]
                                    or known[url].get("brief_slug")):
            raise ValueError(f"LOLRMM exclusion no longer matches an unreviewed source: {url}")
        excluded[url] = item
    return excluded


def load_admissions(records: list[dict] | None = None) -> dict[str, dict]:
    """Require independent product-identity evidence before showing a source lead."""
    data = yaml.safe_load(ADMISSIONS.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("version") != 1 or not isinstance(data.get("admissions"), list):
        raise ValueError("LOLRMM admissions are invalid")
    known = {url: record for record in (records or []) for url in record.get("source_urls", [])}
    admitted: dict[str, dict] = {}
    for item in data["admissions"]:
        if not isinstance(item, dict):
            raise ValueError("LOLRMM admission is invalid")
        url = item.get("source_url")
        evidence = item.get("evidence_url")
        if (not isinstance(url, str) or not re.fullmatch(r"https://lolrmm\.io/tools/[a-z0-9-]+/", url)
                or url in admitted or not isinstance(item.get("name"), str) or not item["name"].strip()
                or not isinstance(evidence, str) or not evidence.startswith("https://")
                or not urlsplit(evidence).hostname or urlsplit(evidence).hostname == "lolrmm.io"
                or item.get("evidence_party") not in ("first-party", "third-party")
                or not isinstance(item.get("scope"), str) or len(item["scope"].strip()) < 25
                or not STAMP.fullmatch(str(item.get("reviewed_utc", "")))):
            raise ValueError(f"LOLRMM admission invalid: {item!r}")
        if records is not None and (url not in known or item["name"] != known[url]["name"]):
            raise ValueError(f"LOLRMM admission no longer matches source: {url}")
        admitted[url] = item
    return admitted


def source_visible(record: dict, admitted: dict[str, dict], excluded: dict[str, dict]) -> bool:
    """Publish reviewed briefs or independently admitted leads, never raw new feed rows."""
    urls = record["source_urls"]
    return (not any(url in excluded for url in urls)
            and (bool(record.get("brief_slug")) or any(url in admitted for url in urls)))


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
    excluded = load_exclusions(records)
    admitted = load_admissions(records)
    if set(excluded) & set(admitted):
        raise ValueError("LOLRMM source cannot be both admitted and excluded")
    if data.get("source_excluded_record_count", 0) != len(excluded):
        raise ValueError("LOLRMM excluded source record count mismatch")
    if data.get("source_admitted_record_count", 0) != len(admitted):
        raise ValueError("LOLRMM admitted source record count mismatch")
    unreviewed = sum(not record.get("brief_slug") and not any(
        url in excluded or url in admitted for url in record.get("source_urls", []))
        for record in records)
    if data.get("source_unreviewed_record_count", 0) != unreviewed:
        raise ValueError("LOLRMM unreviewed source record count mismatch")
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
        if not source_visible(record, admitted, excluded):
            continue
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
        identity_evidence = list(dict.fromkeys((admitted[url]["evidence_url"], admitted[url]["evidence_party"])
                                                   for url in source_urls))
        identity_evidence = [{"url": url, "party": party} for url, party in identity_evidence]
        identity_reviewed = max(admitted[url]["reviewed_utc"] for url in source_urls)
        source_names = list(dict.fromkeys(member["name"] for member in groups[slug]))
        if (meta.get("slug") != slug or meta.get("category") != "rmm"
                or meta.get("status") != "in-progress" or meta.get("source_category") != "RMM"
                or meta.get("source") != "LOLRMM" or meta.get("source_party") != "third-party"
                or meta.get("source_urls") != source_urls
                or meta.get("identity_evidence") != identity_evidence
                or meta.get("identity_reviewed_utc") != identity_reviewed
                or meta.get("source_names") != source_names
                or meta.get("source_record_count") != len(groups[slug])
                or not STAMP.fullmatch(str(meta.get("updated_utc", "")))
                or meta.get("updated") != meta["updated_utc"][:10]
                or not isinstance(meta.get("title"), str) or not meta["title"].strip()
                or "## Research status" not in body or "## Independent identity evidence" not in body
                or "## Credits and sources" not in body
                or "downloadable detection templates" not in body):
            raise ValueError(f"LOLRMM candidate page invalid: {path}")
        candidates.append((meta, body))
    return data, candidates, matches
