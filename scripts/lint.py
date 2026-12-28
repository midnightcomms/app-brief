#!/usr/bin/env python3
"""Fail publication on unsourced profiles, stale detections, or schema drift."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

import yaml

from catalog import GENERATED, ROOT, expected_files, profiles, publisher_facts, ranking_snapshots, read_markdown
from integrations.export import expected_feeds
from asia_catalog import load as load_asia
from ranked_catalog import load as load_ranked
from lolrmm_sources import load as load_lolrmm_sources
from schema_check import REQUIRED
from ranking_only_gate import assert_ranking_only_changes

KQL_WORDS = {"where", "ago", "in", "and", "or", "join", "kind", "leftouter", "inner", "on",
             "project", "extend", "startswith", "endswith", "contains", "iff",
             "tostring", "parse_url", "isnotempty", "Host"}
LOGSCALE_TABLES = {
    "process": "table([@timestamp, aid, event_platform, ImageFileName, CommandLine, SHA256HashData], limit=1000)",
    "path": "table([@timestamp, aid, event_platform, ImageFileName, CommandLine, SHA256HashData], limit=1000)",
    "dns": "table([@timestamp, aid, event_platform, DomainName, ContextProcessId], limit=1000)",
}


def logscale_errors(name: str, content: str) -> list[str]:
    """Validate the exact small CQL shape emitted by catalog.logscale."""
    errors = []
    lines = [line for line in content.splitlines() if not line.startswith("//")]
    kind = name.removesuffix(".logscale").rsplit("-", 1)[-1]
    if kind not in LOGSCALE_TABLES:
        return [f"{name}: unsupported LogScale query type"]
    expected_event = "#event_simpleName=DnsRequest" if kind == "dns" else "#event_simpleName=ProcessRollup2"
    expected_lines = 3 if kind == "dns" else 4
    if len(lines) != expected_lines or lines[0] != expected_event or lines[-1] != "| " + LOGSCALE_TABLES[kind]:
        errors.append(f"{name}: invalid LogScale event, pipeline, or table fields")
        return errors
    if kind != "dns" and lines[1] not in ("| event_platform=Win", "| event_platform=Mac", "| event_platform=Lin"):
        errors.append(f"{name}: invalid LogScale platform filter")
    filter_line = lines[1] if kind == "dns" else lines[2]
    field = "DomainName" if kind == "dns" else "ImageFileName"
    simple = re.fullmatch(rf"\| {field}=/((?:\\.|[^/\\])*)/i", filter_line)
    launcher = (re.fullmatch(
        rf"\| \({field}=/((?:\\.|[^/\\])*)/i or CommandLine=/((?:\\.|[^/\\])*)/i\)",
        filter_line) if kind != "dns" else None)
    guarded = (re.fullmatch(
        rf"\| \({field}=/((?:\\.|[^/\\])*)/i and CommandLine=/((?:\\.|[^/\\])*)/i\)",
        filter_line) if kind == "process" else None)
    path_guard = (re.fullmatch(
        rf"\| \({field}=/((?:\\.|[^/\\])*)/i and {field}=/((?:\\.|[^/\\])*)/i\)",
        filter_line) if kind == "process" else None)
    patterns = (simple.groups() if simple else launcher.groups() if launcher else
                guarded.groups() if guarded else path_guard.groups() if path_guard else ())
    if not patterns or not all(patterns):
        errors.append(f"{name}: invalid LogScale regex filter")
    else:
        for pattern in patterns:
            try:
                re.compile(pattern, re.IGNORECASE)
            except re.error as exc:
                errors.append(f"{name}: invalid LogScale regex: {exc}")
    if not content.endswith("\n"):
        errors.append(f"{name}: missing final newline")
    return errors


def kql_field_errors(name: str, content: str, schema: dict) -> list[str]:
    """Check identifiers in our deliberately small generated KQL dialect."""
    code = "\n".join(line for line in content.splitlines() if not line.lstrip().startswith("//"))
    code = re.sub(r'"(?:\\.|[^"\\])*"', '""', code)
    code = re.sub(r"\b\d+[a-zA-Z]+\b", "", code)
    tables = set(re.findall(r"(?m)^\s*(Device[A-Za-z]+)\s*$", code))
    tables |= set(re.findall(r"\(\s*(Device[A-Za-z]+)\s*\n", code))
    if not tables or tables - set(schema.get("columns", {})):
        return [f"{name}: unknown Defender table: {', '.join(sorted(tables - set(schema.get('columns', {}))))}"]
    columns = set().union(*(schema["columns"][table] for table in tables))
    aliases = set(re.findall(r"\|\s*extend\s+([A-Za-z_][A-Za-z0-9_]*)\s*=", code))
    tokens = set(re.findall(r"\b[A-Za-z_][A-Za-z0-9_]*\b", code))
    unknown = tokens - tables - columns - aliases - KQL_WORDS
    return [f"{name}: fields or operators absent from Microsoft schema: {', '.join(sorted(unknown))}"] if unknown else []


def lint(schema_path: Path, allow_fixture: bool = False, *, ranking_only: bool = False) -> list[str]:
    errors: list[str] = []
    if ranking_only:
        try:
            assert_ranking_only_changes(ROOT)
        except ValueError as exc:
            return [f"ranking-only: {exc}"]
    try:
        load_ranked()
        ranking_snapshots()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(f"rankings: {exc}")
    try:
        load_asia()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(f"Asia rankings: {exc}")
    schema: dict = {}
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        for table, required in REQUIRED.items():
            missing = required - set(schema["columns"][table])
            if missing:
                errors.append(f"schema: {table} is missing {', '.join(sorted(missing))}")
        if not schema.get("checked_at") or schema.get("source") != "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables":
            errors.append("schema: missing Microsoft Learn check provenance")
        if schema.get("fixture") and not allow_fixture:
            errors.append("schema: fixture cannot gate publication")
        if not schema.get("fixture"):
            age = datetime.now(timezone.utc) - datetime.fromisoformat(schema["checked_at"])
            if age.total_seconds() < -300 or age.total_seconds() > 86400:
                errors.append("schema: live check must be from the last 24 hours")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(f"schema: {exc}")

    for path in ROOT.rglob("*.md"):
        if path.relative_to(ROOT).parts[0] == "skills" or any(x in path.parts for x in ("_site", ".git", ".venv", ".tools", "node_modules")):
            continue
        try:
            read_markdown(path)
        except (OSError, ValueError, yaml.YAMLError) as exc:
            errors.append(str(exc))

    try:
        found = profiles(allow_stale_cve=ranking_only)
        if not found:
            errors.append("apps: no profiles")
        load_lolrmm_sources({meta["slug"] for meta, _ in found})
        publishers = publisher_facts()
        for vendor in sorted({meta["vendor"] for meta, _ in found} - publishers.keys()):
            errors.append(f"publisher facts: missing {vendor}")
        expected = {name: data for meta, _ in found for name, data in expected_files(meta).items()}
        actual = {str(p.relative_to(GENERATED)): p.read_text(encoding="utf-8") for p in GENERATED.rglob("*") if p.is_file()}
        for name in sorted(expected.keys() - actual.keys()):
            errors.append(f"generated: missing {name}")
        for name in sorted(actual.keys() - expected.keys()):
            errors.append(f"generated: unexpected {name}")
        for name in sorted(expected.keys() & actual.keys()):
            if expected[name] != actual[name]:
                errors.append(f"generated: stale or modified {name}")
        expected_feed_files = expected_feeds(found)
        feed_root = ROOT / "feeds"
        actual_feed_files = {f"feeds/{p.relative_to(feed_root).as_posix()}": p.read_text(encoding="utf-8")
                             for p in feed_root.rglob("*") if p.is_file()}
        for name in sorted(expected_feed_files.keys() - actual_feed_files.keys()):
            errors.append(f"integration feed: missing {name}")
        for name in sorted(actual_feed_files.keys() - expected_feed_files.keys()):
            errors.append(f"integration feed: unexpected {name}")
        for name in sorted(expected_feed_files.keys() & actual_feed_files.keys()):
            if expected_feed_files[name] != actual_feed_files[name]:
                errors.append(f"integration feed: stale or modified {name}")
        for name, content in actual.items():
            if name.endswith(".yml"):
                rule = yaml.safe_load(content)
                try:
                    uuid.UUID(rule["id"])
                    if not all(rule.get(k) for k in ("title", "logsource", "detection", "references", "level")):
                        errors.append(f"{name}: incomplete Sigma rule")
                    if not rule["detection"].get("condition"):
                        errors.append(f"{name}: missing Sigma condition")
                except (KeyError, ValueError, TypeError):
                    errors.append(f"{name}: invalid Sigma rule")
            elif name.endswith(".kql"):
                if not content.endswith("\n") or "| where Timestamp > ago(30d)" not in content:
                    errors.append(f"{name}: missing bounded time window")
                if not any(table in content for table in ("DeviceProcessEvents", "DeviceNetworkEvents", "DeviceFileCertificateInfo")):
                    errors.append(f"{name}: unexpected KQL table")
                if "columns" in schema:
                    errors.extend(kql_field_errors(name, content, schema))
            elif name.endswith(".logscale"):
                errors.extend(logscale_errors(name, content))
            else:
                errors.append(f"{name}: unsupported detection extension")
    except (OSError, ValueError, yaml.YAMLError) as exc:
        errors.append(f"catalog: {exc}")
    return errors


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--schema", type=Path, default=Path(os.environ.get(
        "APPBRIEF_SCHEMA_PATH", ROOT / "schema" / "current.json")))
    cli.add_argument("--allow-fixture", action="store_true", help="Local tests only; never use for publishing")
    cli.add_argument("--ranking-only", action="store_true",
                     help="Allow dated CVE reviews only for Git changes limited to ranking files")
    args = cli.parse_args()
    issues = lint(args.schema, args.allow_fixture, ranking_only=args.ranking_only)
    for issue in issues:
        print(f"ERROR: {issue}", file=sys.stderr)
    if issues:
        sys.exit(1)
    print("Catalog, Markdown, Defender schema, Sigma, LogScale, and generated file integrity passed")
