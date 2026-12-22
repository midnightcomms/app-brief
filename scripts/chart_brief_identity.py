"""Validate identity-only links from pending desktop charts to existing briefs.

These links help readers find the related product brief. They do not assert that
the brief's endpoint indicators apply to the exact store package, and they never
change a chart's in-progress research status.
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

from ranked_catalog import _store_url_identifies


ROOT = Path(__file__).resolve().parents[1]
LINKS = ROOT / "data" / "chart_brief_identity.yml"
IDENTITY_KEYS = {"windows": "store_id", "macos": "app_store_id", "linux": "app_id"}
OS_NAMES = {"windows": "Windows", "macos": "macOS", "linux": "Linux"}
SAFE_SLUG = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*\Z")
UTC_TIMESTAMP = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z\Z")
LINK_FIELDS = {"source_type", "source_id", "brief_slug", "identity_source",
               "corroboration_source", "corroboration_party", "scope_note", "status"}


class _UniqueKeyLoader(yaml.SafeLoader):
    """Do not silently overwrite an earlier source identity or evidence field."""


def _unique_mapping(loader: _UniqueKeyLoader, node: yaml.MappingNode) -> dict:
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if key in result:
            raise ValueError(f"chart brief identity: duplicate YAML key: {key}")
        result[key] = loader.construct_object(value_node)
    return result


_UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _unique_mapping)


def _nonempty(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip()) and value == value.strip()


def _https_url(value: object) -> bool:
    if not _nonempty(value):
        return False
    try:
        parsed = urlsplit(value)
        port = parsed.port
    except ValueError:
        return False
    return (parsed.scheme == "https" and bool(parsed.hostname)
            and parsed.username is None and parsed.password is None
            and port in (None, 443) and not parsed.fragment
            and "\\" not in value and not any(char.isspace() for char in value))


def _review_time(value: object) -> str:
    if not isinstance(value, str) or not UTC_TIMESTAMP.fullmatch(value):
        raise ValueError("chart brief identity: invalid UTC review timestamp")
    try:
        reviewed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("chart brief identity: invalid UTC review timestamp") from exc
    if reviewed > datetime.now(timezone.utc):
        raise ValueError("chart brief identity: future UTC review timestamp")
    return value


def _brief_metadata(slug: str) -> dict:
    paths = list((ROOT / "apps").glob(f"*/{slug}.md"))
    if len(paths) != 1:
        raise ValueError("chart brief identity: brief must exist exactly once")
    raw = paths[0].read_text(encoding="utf-8")
    if not raw.startswith("---\n") or "\n---\n" not in raw:
        raise ValueError("chart brief identity: invalid brief front matter")
    meta = yaml.safe_load(raw.split("\n---\n", 1)[0][4:])
    if (not isinstance(meta, dict) or meta.get("slug") != slug
            or meta.get("category") != paths[0].parent.name
            or not _https_url(meta.get("website"))):
        raise ValueError("chart brief identity: mismatched brief slug or website")
    return meta


def _vendor_host_matches(source_url: str, meta: dict) -> bool:
    source_host = urlsplit(source_url).hostname or ""
    website_host = (urlsplit(meta["website"]).hostname or "").removeprefix("www.")
    hosts = {website_host, *meta.get("first_party_domains", [])}
    return any(isinstance(host, str) and host and
               (source_host == host or source_host.endswith("." + host))
               for host in hosts)


def _third_party_package_source(source_url: str, kind: str, source_id: str) -> bool:
    """Accept an exact package path on a known store or package source.

    An ID only in a query string, or in an arbitrary domain's path, does not
    corroborate the package identity. The Flathub GitHub namespace is scoped
    to the community manifest source used by the current Linux link.
    """
    parsed = urlsplit(source_url)
    host = (parsed.hostname or "").lower()
    parts = [unquote(part).casefold() for part in parsed.path.split("/") if part]
    if any(part in {".", ".."} or "/" in part or "\\" in part for part in parts):
        return False
    product_id = source_id.casefold()
    if kind == "linux":
        return ((host == "github.com" and len(parts) >= 2
                 and parts[:2] == ["flathub", product_id])
                or (host == "flathub.org" and parts == ["apps", product_id]))
    if kind == "macos":
        return host == "apps.apple.com" and bool(parts) and parts[-1] == "id" + product_id
    if kind == "windows":
        return (host in {"www.microsoft.com", "apps.microsoft.com"}
                and bool(parts) and parts[-1] == product_id)
    return False


def load_links(records: list[dict], reviewed_links: dict[tuple[str, str], dict],
               chart_group_by_member: dict[tuple[str, str], dict]
               ) -> dict[tuple[str, str], dict]:
    """Return validated identity-only links, keyed by exact source chart identity."""
    payload = yaml.load(LINKS.read_text(encoding="utf-8"), Loader=_UniqueKeyLoader)
    if not isinstance(payload, dict) or set(payload) != {"reviewed_utc", "links"}:
        raise ValueError("chart brief identity: expected reviewed_utc and links")
    reviewed_utc = _review_time(payload["reviewed_utc"])
    if not isinstance(payload["links"], list):
        raise ValueError("chart brief identity: links must be a list")

    by_id: dict[tuple[str, str], dict] = {}
    for record in records:
        if not isinstance(record, dict) or record.get("source_type") not in IDENTITY_KEYS:
            raise ValueError("chart brief identity: invalid source chart record")
        kind = record["source_type"]
        source_id = record.get(IDENTITY_KEYS[kind])
        if (not _nonempty(source_id) or record.get("supported_os") != [OS_NAMES[kind]]
                or not _https_url(record.get("store_url"))):
            raise ValueError("chart brief identity: invalid source chart identity")
        key = kind, source_id
        if key in by_id:
            raise ValueError("chart brief identity: duplicate source chart identity")
        by_id[key] = record

    result: dict[tuple[str, str], dict] = {}
    seen_keys: set[tuple[str, str]] = set()
    seen_ids: set[str] = set()
    for item in payload["links"]:
        if not isinstance(item, dict) or set(item) != LINK_FIELDS:
            raise ValueError("chart brief identity: unexpected or missing link field")
        kind, source_id = item["source_type"], item["source_id"]
        if kind not in IDENTITY_KEYS or not _nonempty(source_id):
            raise ValueError("chart brief identity: invalid link source identity")
        key = kind, source_id
        record = by_id.get(key)
        if (not _https_url(item["identity_source"])
                or not _store_url_identifies(kind, source_id, item["identity_source"])
                or (record is not None and not _store_url_identifies(
                    kind, source_id, record["store_url"]))):
            raise ValueError("chart brief identity: unknown or mismatched store URL")
        if key in seen_keys or source_id in seen_ids:
            raise ValueError("chart brief identity: duplicate link identity")
        if record is not None and (key in reviewed_links or key in chart_group_by_member):
            raise ValueError("chart brief identity: link overlaps completed research or product group")
        if item["status"] != "in-progress":
            raise ValueError("chart brief identity: identity-only chart must remain in-progress")
        slug = item["brief_slug"]
        if not isinstance(slug, str) or not SAFE_SLUG.fullmatch(slug):
            raise ValueError("chart brief identity: invalid brief slug")
        meta = _brief_metadata(slug)
        corroboration = item["corroboration_source"]
        party = item["corroboration_party"]
        if (not _https_url(corroboration) or party not in {"first-party", "third-party"}
                or not _nonempty(item["scope_note"])):
            raise ValueError("chart brief identity: missing corroboration or scope")
        if party == "first-party" and not _vendor_host_matches(corroboration, meta):
            raise ValueError("chart brief identity: first-party source does not match brief vendor")
        if party == "third-party" and not _third_party_package_source(corroboration, kind, source_id):
            raise ValueError("chart brief identity: third-party source must identify exact package")
        seen_keys.add(key)
        seen_ids.add(source_id)
        if record is not None:
            result[key] = {**item, "reviewed_utc": reviewed_utc}
    return result
