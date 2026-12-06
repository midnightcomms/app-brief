"""Validate explicitly reviewed product-family views over existing briefs.

Members remain separate source briefs with their own scope and detections.
This display grouping must never turn web-service evidence into endpoint
presence or combine package-specific indicators.
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
GROUPS = ROOT / "data" / "brief_product_groups.yml"
SAFE_SLUG = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*\Z")


class _UniqueKeyLoader(yaml.SafeLoader):
    """Reject overwritten identity fields in the reviewed group file."""


def _mapping(loader: _UniqueKeyLoader, node: yaml.MappingNode) -> dict:
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if key in result:
            raise ValueError(f"brief groups: duplicate YAML key: {key}")
        result[key] = loader.construct_object(value_node)
    return result


_UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _mapping)


def _nonempty(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip()) and value.strip() == value


def _https_host(value: object) -> str | None:
    if not _nonempty(value):
        return None
    try:
        parsed = urlsplit(value)
        host = parsed.hostname
        parsed.port  # Reject malformed port syntax even though URLs are not fetched.
    except ValueError:
        return None
    if (parsed.scheme != "https" or not host or parsed.username is not None
            or parsed.password is not None or parsed.fragment or any(c.isspace() for c in value)):
        return None
    return host.lower()


def _review_time(value: object) -> None:
    try:
        if not isinstance(value, str) or not value.endswith("Z"):
            raise ValueError
        reviewed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("brief groups: invalid UTC review timestamp") from exc
    if (reviewed.tzinfo is None or reviewed.utcoffset().total_seconds() != 0
            or reviewed > datetime.now(timezone.utc)):
        raise ValueError("brief groups: future or non-UTC review timestamp")


def _first_party_hosts(meta: dict) -> set[str]:
    hosts = set()
    website_host = _https_host(meta.get("website"))
    if website_host:
        hosts.add(website_host)
    domains = meta.get("first_party_domains", [])
    if not isinstance(domains, list):
        raise ValueError("brief groups: invalid first-party domain list")
    for domain in domains:
        if not isinstance(domain, str) or not re.fullmatch(r"[a-z0-9.-]+", domain):
            raise ValueError("brief groups: invalid first-party domain")
        hosts.add(domain.lower())
    return hosts


def _host_belongs(host: str, allowed_hosts: set[str]) -> bool:
    return any(host == allowed or host.endswith("." + allowed) for allowed in allowed_hosts)


def _cited_by_brief(meta: dict, url: str) -> bool:
    cited = {meta.get("website"), *[item.get("source") for item in meta.get("supported_os", [])
                                    if isinstance(item, dict)]}
    for alias in meta.get("chart_aliases", []):
        if isinstance(alias, dict):
            cited.update({alias.get("identity_source"), alias.get("corroboration_source")})
    return url in cited


def load_groups(found: list[tuple[dict, str]]) -> tuple[list[dict], dict[str, dict]]:
    """Return curated groups and an exact brief-slug to group map.

    ``members`` holds the original ``(meta, body)`` tuples in YAML order.
    This does not edit briefs or change their standalone download routes.
    """
    payload = yaml.load(GROUPS.read_text(encoding="utf-8"), Loader=_UniqueKeyLoader)
    if not isinstance(payload, dict) or not isinstance(payload.get("groups"), list):
        raise ValueError("brief groups: groups must be a list")
    _review_time(payload.get("reviewed_utc"))

    by_brief: dict[str, tuple[dict, str]] = {}
    for entry in found:
        if (not isinstance(entry, tuple) or len(entry) != 2
                or not isinstance(entry[0], dict) or not isinstance(entry[1], str)):
            raise ValueError("brief groups: invalid source brief")
        meta = entry[0]
        brief_slug = meta.get("slug")
        if not isinstance(brief_slug, str) or not SAFE_SLUG.fullmatch(brief_slug):
            raise ValueError("brief groups: invalid source brief slug")
        if brief_slug in by_brief:
            raise ValueError("brief groups: duplicate source brief slug")
        by_brief[brief_slug] = entry

    groups: list[dict] = []
    by_slug: dict[str, dict] = {}
    group_slugs: set[str] = set()
    for item in payload["groups"]:
        if not isinstance(item, dict):
            raise ValueError("brief groups: invalid group")
        group_slug = item.get("slug")
        category = item.get("category")
        if (not isinstance(group_slug, str) or not SAFE_SLUG.fullmatch(group_slug)
                or group_slug in group_slugs or not isinstance(category, str)
                or not SAFE_SLUG.fullmatch(category)):
            raise ValueError("brief groups: unsafe or duplicate slug/category")
        group_slugs.add(group_slug)
        if (not all(_nonempty(item.get(key)) for key in ("title", "vendor", "scope_note"))
                or not _https_host(item.get("identity_evidence"))
                or item.get("identity_party") != "first-party"):
            raise ValueError("brief groups: missing identity evidence or scope")
        declared = item.get("members")
        if not isinstance(declared, list) or len(declared) < 2:
            raise ValueError("brief groups: at least two members required")
        members: list[tuple[dict, str]] = []
        member_evidence: dict[str, dict] = {}
        allowed_hosts: set[str] = set()
        member_slugs: list[str] = []
        for member in declared:
            if not isinstance(member, dict):
                raise ValueError("brief groups: invalid member")
            brief_slug = member.get("slug")
            if not isinstance(brief_slug, str) or not SAFE_SLUG.fullmatch(brief_slug):
                raise ValueError("brief groups: invalid member slug")
            entry = by_brief.get(brief_slug)
            if entry is None:
                raise ValueError("brief groups: unknown source brief")
            meta, _ = entry
            if (brief_slug in by_slug or brief_slug in member_slugs
                    or any(member.get(key) != meta.get(key) for key in
                           ("title", "vendor", "category", "website"))
                    or meta.get("category") != category):
                raise ValueError("brief groups: duplicate or mismatched brief identity")
            expected_mode = meta.get("presence_mode", "endpoint")
            if member.get("presence_mode") != expected_mode:
                raise ValueError("brief groups: mismatched presence mode")
            evidence_url = member.get("identity_source")
            evidence_host = _https_host(evidence_url)
            party_hosts = _first_party_hosts(meta)
            if (not evidence_host or member.get("identity_party") != "first-party"
                    or not _host_belongs(evidence_host, party_hosts)
                    or not _cited_by_brief(meta, evidence_url)
                    or not _nonempty(member.get("scope_note"))):
                raise ValueError("brief groups: missing first-party member evidence or scope")
            allowed_hosts.update(party_hosts)
            member_slugs.append(brief_slug)
            members.append(entry)
            member_evidence[brief_slug] = {"identity_source": evidence_url,
                                           "scope_note": member["scope_note"]}
        identity_host = _https_host(item["identity_evidence"])
        if not identity_host or not _host_belongs(identity_host, allowed_hosts):
            raise ValueError("brief groups: group identity source is outside first-party hosts")
        group = {key: item[key] for key in
                 ("slug", "title", "category", "vendor", "identity_evidence", "scope_note")}
        group["members"] = members
        group["member_evidence"] = member_evidence
        group["reviewed_utc"] = payload["reviewed_utc"]
        groups.append(group)
        for brief_slug in member_slugs:
            by_slug[brief_slug] = group
    return groups, by_slug
