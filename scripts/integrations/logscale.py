"""Render Falcon LogScale lookup searches from reviewed AppBrief CSV feeds.

This module only validates local CSV text and returns CQL. It never contacts a
LogScale tenant or publishes a lookup file.
"""

from __future__ import annotations

import csv
import io
import re
from datetime import datetime
from urllib.parse import urlsplit


PROCESS_COLUMNS = (
    "slug", "title", "category", "platform", "platform_code", "process_name",
    "guard_kind", "guard_value", "source_url", "source_party", "updated_utc",
    "brief_url",
)
DOMAIN_COLUMNS = (
    "slug", "title", "category", "domain", "source_url", "source_party",
    "updated_utc", "brief_url",
)
GUARD_KINDS = {
    "none", "image_path_prefix", "image_path_glob", "image_path_exact",
    "command_line_contains",
}
PLATFORM_CODES = {"Windows": "Win", "macOS": "Mac", "Linux": "Lin"}
UTC_TIMESTAMP = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z\Z")
EXACT_DOMAIN = re.compile(r"[a-z0-9-]+(?:\.[a-z0-9-]+)+\Z", re.I)


def _rows(text: str, columns: tuple[str, ...], label: str) -> list[dict[str, str]]:
    if not isinstance(text, str):
        raise ValueError(f"{label}: expected UTF-8 CSV text")
    reader = csv.DictReader(io.StringIO(text, newline=""), strict=True)
    if tuple(reader.fieldnames or ()) != columns:
        raise ValueError(f"{label}: expected columns {','.join(columns)}")
    rows: list[dict[str, str]] = []
    try:
        for line, row in enumerate(reader, start=2):
            if None in row or any(value is None or any(c in value for c in "\r\n\x00")
                                  for value in row.values()):
                raise ValueError(f"{label}: malformed or multiline row {line}")
            if any(not row[column].strip() for column in ("slug", "title", "category", "source_url", "updated_utc", "brief_url")):
                raise ValueError(f"{label}: missing required value on row {line}")
            source = urlsplit(row["source_url"])
            if source.scheme != "https" or not source.hostname or source.username or source.password:
                raise ValueError(f"{label}: invalid source URL on row {line}")
            if row["source_party"] not in {"first-party", "third-party"}:
                raise ValueError(f"{label}: invalid source party on row {line}")
            stamp = row["updated_utc"]
            if not UTC_TIMESTAMP.fullmatch(stamp):
                raise ValueError(f"{label}: invalid UTC timestamp on row {line}")
            try:
                datetime.fromisoformat(stamp.replace("Z", "+00:00"))
            except ValueError as exc:
                raise ValueError(f"{label}: invalid UTC timestamp on row {line}") from exc
            rows.append(row)
    except csv.Error as exc:
        raise ValueError(f"{label}: invalid CSV") from exc
    return rows


def _validate_processes(text: str) -> None:
    for line, row in enumerate(_rows(text, PROCESS_COLUMNS, "processes.csv"), start=2):
        if PLATFORM_CODES.get(row["platform"]) != row["platform_code"]:
            raise ValueError(f"processes.csv: invalid platform on row {line}")
        if not row["process_name"].strip() or "/" in row["process_name"] or "\\" in row["process_name"]:
            raise ValueError(f"processes.csv: invalid basename on row {line}")
        guard = row["guard_kind"]
        if guard not in GUARD_KINDS or (guard == "none") != (row["guard_value"] == ""):
            raise ValueError(f"processes.csv: invalid guard on row {line}")


def _validate_domains(text: str) -> None:
    for line, row in enumerate(_rows(text, DOMAIN_COLUMNS, "domains.csv"), start=2):
        if not EXACT_DOMAIN.fullmatch(row["domain"]):
            raise ValueError(f"domains.csv: expected exact hostname on row {line}")


def render(processes_csv: str, domains_csv: str) -> dict[str, str]:
    """Return CQL files for lookup files named processes.csv and domains.csv.

    The caller writes these files beneath feeds/logscale/. A LogScale operator
    uploads the two CSV feeds as repository-scoped lookup files of the same name.
    """
    _validate_processes(processes_csv)
    _validate_domains(domains_csv)
    return {
        "processes.logscale": (
            "// AppBrief process leads from reviewed active indicators. Set the time range in LogScale.\n"
            "// Upload feeds/processes.csv as the repository lookup file processes.csv.\n"
            "// Apply guard_kind/guard_value with the linked per-app template before attribution.\n"
            "#event_simpleName=ProcessRollup2\n"
            "| event_platform=/^(?:Win|Mac|Lin)$/\n"
            '| regex(field=ImageFileName, regex="(?<appbrief_process_name>[^/\\\\\\\\]+)$")\n'
            '| match(file="processes.csv", field=[event_platform, appbrief_process_name], '
            'column=[platform_code, process_name], ignoreCase=true, nrows=max, '
            'include=[slug, title, category, platform, guard_kind, guard_value, '
            'source_url, source_party, updated_utc, brief_url])\n'
            "| table([@timestamp, aid, event_platform, ImageFileName, CommandLine, "
            "SHA256HashData, slug, title, category, platform, guard_kind, guard_value, "
            "source_url, source_party, updated_utc, brief_url], limit=1000)\n"
        ),
        "domains.logscale": (
            "// AppBrief exact DNS hostname leads from reviewed active indicators. Set the time range in LogScale.\n"
            "// Upload feeds/domains.csv as the repository lookup file domains.csv.\n"
            "// A DNS hit alone does not prove installation or authenticated use.\n"
            "#event_simpleName=DnsRequest\n"
            '| match(file="domains.csv", field=DomainName, column=domain, '
            'ignoreCase=true, nrows=max, '
            'include=[slug, title, category, source_url, source_party, updated_utc, brief_url])\n'
            "| table([@timestamp, aid, event_platform, DomainName, ContextProcessId, "
            "slug, title, category, source_url, source_party, updated_utc, brief_url], limit=1000)\n"
        ),
    }
