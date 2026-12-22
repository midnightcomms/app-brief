"""Validate explicitly reviewed cross-platform chart product groups.

The 1,000 source chart records remain independent.  A group is only a display
view over exact store identities, never a replacement for their provenance or
an assertion that endpoint indicators have been researched.
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

from ranked_catalog import _store_url_identifies


ROOT = Path(__file__).resolve().parents[1]
GROUPS = ROOT / "data" / "chart_product_groups.yml"
IDENTITY_KEYS = {"windows": "store_id", "macos": "app_store_id", "linux": "app_id"}
OS_NAMES = {"windows": "Windows", "macos": "macOS", "linux": "Linux"}
SAFE_SLUG = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*\Z")
# A first-party label needs an independently reviewed publisher host. A URL
# supplied by the group file cannot establish its own first-party status.
# New groups must add their vendor host here as part of identity review.
FIRST_PARTY_HOSTS = {
    "todoist": ("todoist.com",),
    "keeper-password-manager": ("keepersecurity.com",),
    "planner-5d": ("planner5d.com",),
    "myfaba-desktop": ("myfaba.it", "myfaba.com"),
    "scratch": ("scratchfoundation.org",),
    "thunderbird-esr": ("support.mozilla.org",),
    "vpn-super-unlimited": ("vpnproxymaster.app",),
}
# Thunderbird also publishes its website configuration in this exact GitHub
# repository. Do not treat every repository on github.com as first-party.
FIRST_PARTY_REPOS = {"thunderbird-esr": ("github.com", "thunderbird", "thunderbird-website")}


class _UniqueKeyLoader(yaml.SafeLoader):
    """Reject YAML entries whose earlier identity fields would be overwritten."""


def _unique_mapping(loader: _UniqueKeyLoader, node: yaml.MappingNode) -> dict:
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if key in result:
            raise ValueError(f"chart groups: duplicate YAML key: {key}")
        result[key] = loader.construct_object(value_node)
    return result


_UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _unique_mapping)


def _https_url(value: object) -> bool:
    if not isinstance(value, str) or value.strip() != value:
        return False
    try:
        parsed = urlsplit(value)
        port = parsed.port
    except ValueError:
        return False
    return (parsed.scheme == "https" and bool(parsed.hostname) and
            parsed.username is None and parsed.password is None and
            port in (None, 443) and parsed.fragment == "" and
            "\\" not in value and not any(c.isspace() for c in value))


def _first_party_url(value: object, group_slug: str) -> bool:
    if not _https_url(value):
        return False
    parsed = urlsplit(value)
    host = parsed.hostname.lower()
    if any(host == allowed or host.endswith("." + allowed)
           for allowed in FIRST_PARTY_HOSTS.get(group_slug, ())):
        return True
    repo = FIRST_PARTY_REPOS.get(group_slug)
    if not repo or host != repo[0]:
        return False
    parts = [unquote(part) for part in parsed.path.split("/") if part]
    return (len(parts) >= 3 and parts[:2] == list(repo[1:])
            and all(part not in {".", ".."} and "/" not in part and "\\" not in part
                    for part in parts))


def _nonempty(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip()) and value.strip() == value


def _review_time(value: object) -> None:
    try:
        if not isinstance(value, str) or not value.endswith("Z"):
            raise ValueError
        reviewed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("chart groups: invalid UTC review timestamp") from exc
    if reviewed.tzinfo is None or reviewed.utcoffset().total_seconds() != 0 or reviewed > datetime.now(timezone.utc):
        raise ValueError("chart groups: future or non-UTC review timestamp")


def load_groups(records: list[dict], linked_chart_research: dict[tuple[str, str], dict]
                ) -> tuple[list[dict], dict[tuple[str, str], dict]]:
    """Return reviewed groups and an exact (source_type, source_id) to group map.

    Each returned group's ``members`` contains the *original* source record
    dictionaries in the YAML order.  The second mapping points to those same
    group dictionaries.  A member may not already link to a completed brief.
    """
    payload = yaml.load(GROUPS.read_text(encoding="utf-8"), Loader=_UniqueKeyLoader)
    if not isinstance(payload, dict) or not isinstance(payload.get("groups"), list):
        raise ValueError("chart groups: groups must be a list")
    _review_time(payload.get("reviewed_utc"))

    by_id: dict[tuple[str, str], dict] = {}
    for record in records:
        if not isinstance(record, dict) or record.get("source_type") not in IDENTITY_KEYS:
            raise ValueError("chart groups: invalid source chart record")
        kind = record["source_type"]
        source_id = record.get(IDENTITY_KEYS[kind])
        if not _nonempty(source_id) or record.get("supported_os") != [OS_NAMES[kind]]:
            raise ValueError("chart groups: invalid source chart identity or OS")
        key = kind, source_id
        if key in by_id:
            raise ValueError("chart groups: duplicate source chart identity")
        by_id[key] = record

    result: list[dict] = []
    by_member: dict[tuple[str, str], dict] = {}
    declared_keys: set[tuple[str, str]] = set()
    slugs: set[str] = set()
    for item in payload["groups"]:
        if not isinstance(item, dict):
            raise ValueError("chart groups: invalid group")
        group_slug, category = item.get("slug"), item.get("category")
        if (not isinstance(group_slug, str) or not SAFE_SLUG.fullmatch(group_slug)
                or group_slug in slugs or not isinstance(category, str)
                or not SAFE_SLUG.fullmatch(category)):
            raise ValueError("chart groups: unsafe or duplicate slug/category")
        slugs.add(group_slug)
        if (not all(_nonempty(item.get(key)) for key in ("title", "publisher", "scope_note"))
                or not _https_url(item.get("identity_evidence"))
                or item.get("identity_party") != "first-party"):
            raise ValueError("chart groups: missing product identity evidence or scope")
        if not _first_party_url(item["identity_evidence"], group_slug):
            raise ValueError("chart groups: first-party identity source outside reviewed product hosts")
        declared_members = item.get("members")
        if not isinstance(declared_members, list) or len(declared_members) < 2:
            raise ValueError("chart groups: at least two distinct OS members required")
        members: list[dict] = []
        member_evidence: dict[tuple[str, str], dict] = {}
        seen_os: set[str] = set()
        keys: list[tuple[str, str]] = []
        for member in declared_members:
            if not isinstance(member, dict) or member.get("source_type") not in IDENTITY_KEYS:
                raise ValueError("chart groups: invalid member source type")
            kind = member["source_type"]
            source_id = member.get("source_id")
            if not _nonempty(source_id):
                raise ValueError("chart groups: missing member source ID")
            key = kind, source_id
            record = by_id.get(key)
            if (not _https_url(member.get("identity_source"))
                    or not _store_url_identifies(kind, source_id, member.get("identity_source"))
                    or (record is not None and not _store_url_identifies(
                        kind, source_id, record.get("store_url")))):
                raise ValueError("chart groups: unknown or mismatched product identity")
            if kind in seen_os:
                raise ValueError("chart groups: multiple members for one OS")
            if key in declared_keys:
                raise ValueError("chart groups: duplicate membership")
            if record is not None and key in linked_chart_research:
                raise ValueError("chart groups: completed chart already links to a brief")
            if (not _https_url(member.get("corroboration_source"))
                    or member.get("corroboration_party") not in {"first-party", "third-party"}
                    or not _nonempty(member.get("scope_note"))):
                raise ValueError("chart groups: missing member corroboration or scope")
            if (member["corroboration_party"] == "first-party"
                    and not _first_party_url(member["corroboration_source"], group_slug)):
                raise ValueError("chart groups: first-party corroboration outside reviewed product hosts")
            seen_os.add(kind)
            declared_keys.add(key)
            if record is not None:
                keys.append(key)
                members.append(record)
                member_evidence[key] = {"corroboration_source": member["corroboration_source"],
                                        "corroboration_party": member["corroboration_party"],
                                        "scope_note": member["scope_note"]}
        if len(members) < 2:
            # Preserve reviewed group evidence while one storefront drops out
            # of the rolling top 1,000. Remaining cards stay independent.
            continue
        group = {key: item[key] for key in
                 ("slug", "title", "category", "publisher", "identity_evidence", "scope_note")}
        group["members"] = members
        group["member_evidence"] = member_evidence
        group["reviewed_utc"] = payload["reviewed_utc"]
        result.append(group)
        for key in keys:
            by_member[key] = group
    return result, by_member
