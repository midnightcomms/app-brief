"""Render AppBrief's reviewed CSV feeds as Splunk lookup files and SPL examples.

The output is a static, read-only integration bundle. This module never contacts
or configures a Splunk deployment; operators import the generated files using
their own Splunk permissions and field mappings.
"""

from __future__ import annotations

import csv
import io
import json
import re
from datetime import datetime
from urllib.parse import urlsplit


PROCESS_FIELDS = (
    "slug", "title", "category", "platform", "platform_code", "process_name",
    "guard_kind", "guard_value", "source_url", "source_party", "updated_utc",
    "brief_url",
)
DOMAIN_FIELDS = (
    "slug", "title", "category", "domain", "source_url", "source_party",
    "updated_utc", "brief_url",
)
APPLICATION_FIELDS = (
    "slug", "title", "category", "vendor", "website", "presence_mode",
    "supported_os", "updated_utc", "brief_url", "publisher_year",
    "publisher_country", "publisher_source_url", "publisher_source_party",
    "publisher_country_source_url", "publisher_country_source_party",
    "publisher_fact_scope", "publisher_entity", "cpe_status", "cve_count", "signing_status",
)
PATH_FIELDS = (
    "slug", "title", "category", "platform", "platform_code", "path",
    "source_url", "source_party", "updated_utc", "brief_url",
)
SIGNER_FIELDS = (
    "slug", "title", "category", "platform", "process_name", "signer",
    "guard_kind", "guard_value", "source_url", "source_party", "updated_utc",
    "brief_url",
)
IMAGE_FIELDS = (
    "platform_code", "process_name", "image_path", "slug", "title", "category",
    "guard_kind", "guard_value", "source_url", "source_party", "updated_utc",
    "brief_url",
)
COMMAND_FIELDS = (
    "platform_code", "process_name", "command_line", "slug", "title", "category",
    "guard_kind", "guard_value", "source_url", "source_party", "updated_utc",
    "brief_url",
)
PROCESS_LOOKUP_FIELDS = PROCESS_FIELDS + ("match_json",)
DOMAIN_LOOKUP_FIELDS = DOMAIN_FIELDS + ("match_json",)
IMAGE_LOOKUP_FIELDS = IMAGE_FIELDS + ("match_json",)
COMMAND_LOOKUP_FIELDS = COMMAND_FIELDS + ("match_json",)
SIGNER_LOOKUP_FIELDS = SIGNER_FIELDS + ("match_json",)
PLATFORM_CODES = {"Windows": "Win", "macOS": "Mac", "Linux": "Lin"}
GUARD_KINDS = {
    "none", "image_path_prefix", "image_path_glob", "image_path_exact",
    "command_line_contains",
}


def _read_csv(content: str, fields: tuple[str, ...], label: str) -> list[dict[str, str]]:
    reader = csv.DictReader(io.StringIO(content, newline=""))
    if reader.fieldnames != list(fields):
        raise ValueError(f"{label}: unexpected CSV columns")
    rows = []
    for number, row in enumerate(reader, 2):
        if number > 100002 or None in row or any(value is None for value in row.values()):
            raise ValueError(f"{label}: malformed or oversized CSV row {number}")
        if any(any(char in value for char in "\r\n\x00") for value in row.values()):
            raise ValueError(f"{label}: control character in row {number}")
        if not re.fullmatch(r"[a-z][a-z0-9-]*", row["slug"]):
            raise ValueError(f"{label}: invalid slug in row {number}")
        if not row["title"] or not row["category"]:
            raise ValueError(f"{label}: missing product metadata in row {number}")
        # CSV lookups are sometimes opened in spreadsheets. Fail closed instead
        # of exporting a value that a spreadsheet could interpret as a formula.
        for key in ("title", "category", "slug"):
            if row[key].lstrip().startswith(("=", "+", "-", "@")):
                raise ValueError(f"{label}: formula-like metadata in row {number}")
        for key in ("source_url", "brief_url"):
            if key not in row:
                continue
            parsed = urlsplit(row[key])
            if (parsed.scheme != "https" or not parsed.hostname or parsed.username
                    or parsed.password or (key == "brief_url" and parsed.fragment)):
                raise ValueError(f"{label}: invalid {key} in row {number}")
        try:
            date = datetime.fromisoformat(row["updated_utc"].replace("Z", "+00:00"))
        except ValueError as exc:
            raise ValueError(f"{label}: invalid UTC timestamp in row {number}") from exc
        if not row["updated_utc"].endswith("Z") or date.utcoffset().total_seconds() != 0:
            raise ValueError(f"{label}: invalid UTC timestamp in row {number}")
        if "source_party" in row and row["source_party"] not in ("first-party", "third-party"):
            raise ValueError(f"{label}: invalid source party in row {number}")
        rows.append(row)
    return rows


def _csv(rows: list[dict[str, str]], fields: tuple[str, ...]) -> str:
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


def _matched(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    return [{**row, "match_json": json.dumps(row, ensure_ascii=True,
                                               separators=(",", ":"), sort_keys=True)}
            for row in rows]


def _process_rows(content: str) -> list[dict[str, str]]:
    rows = _read_csv(content, PROCESS_FIELDS, "processes")
    for number, row in enumerate(rows, 2):
        if (PLATFORM_CODES.get(row["platform"]) != row["platform_code"]
                or not row["process_name"] or row["guard_kind"] not in GUARD_KINDS
                or (row["guard_kind"] == "none") != (row["guard_value"] == "")):
            raise ValueError(f"processes: invalid platform, process, or guard in row {number}")
        if row["process_name"].lstrip().startswith(("=", "+", "-", "@")):
            raise ValueError(f"processes: formula-like process in row {number}")
    return sorted(rows, key=lambda row: (
        row["platform_code"], row["process_name"].casefold(), row["slug"],
        row["guard_kind"], row["guard_value"],
    ))


def _domain_rows(content: str) -> list[dict[str, str]]:
    rows = _read_csv(content, DOMAIN_FIELDS, "domains")
    for number, row in enumerate(rows, 2):
        if not re.fullmatch(r"(?:\*\.)?[A-Za-z0-9.-]+", row["domain"]):
            raise ValueError(f"domains: invalid host pattern in row {number}")
    return sorted(rows, key=lambda row: (row["domain"].casefold(), row["slug"]))


def _application_rows(content: str) -> list[dict[str, str]]:
    rows = _read_csv(content, APPLICATION_FIELDS, "applications")
    seen = set()
    for number, row in enumerate(rows, 2):
        if row["slug"] in seen:
            raise ValueError(f"applications: duplicate slug in row {number}")
        seen.add(row["slug"])
        for key in ("website", "publisher_source_url", "publisher_country_source_url"):
            if row[key]:
                parsed = urlsplit(row[key])
                if (parsed.scheme != "https" or not parsed.hostname or parsed.username
                        or parsed.password or (key == "website" and parsed.fragment)):
                    raise ValueError(f"applications: invalid {key} in row {number}")
        if not row["cve_count"].isdigit():
            raise ValueError(f"applications: invalid cve_count in row {number}")
        if (row["publisher_source_party"] not in ("", "first-party", "third-party")
                or row["publisher_country_source_party"] not in ("", "first-party", "third-party")):
            raise ValueError(f"applications: invalid publisher source party in row {number}")
    return sorted(rows, key=lambda row: row["slug"])


def _path_rows(content: str) -> list[dict[str, str]]:
    rows = _read_csv(content, PATH_FIELDS, "paths")
    for number, row in enumerate(rows, 2):
        if PLATFORM_CODES.get(row["platform"]) != row["platform_code"] or not row["path"]:
            raise ValueError(f"paths: invalid platform or path in row {number}")
    return sorted(rows, key=lambda row: (row["slug"], row["platform_code"], row["path"]))


def _signer_rows(content: str) -> list[dict[str, str]]:
    rows = _read_csv(content, SIGNER_FIELDS, "signers")
    for number, row in enumerate(rows, 2):
        if (row["platform"] not in PLATFORM_CODES or not row["process_name"]
                or not row["signer"] or row["guard_kind"] not in GUARD_KINDS
                or (row["guard_kind"] == "none") != (row["guard_value"] == "")):
            raise ValueError(f"signers: invalid platform, process, signer, or guard in row {number}")
    return sorted(rows, key=lambda row: (
        row["platform"], row["process_name"].casefold(), row["signer"].casefold(),
        row["slug"], row["guard_kind"], row["guard_value"],
    ))


TRANSFORMS = """# AppBrief static lookup definitions. Import beside lookups/*.csv.
# Source: https://help.splunk.com/en/splunk-enterprise/administer/admin-manual/9.1/configuration-file-reference/9.1.0-configuration-file-reference/transforms.conf
[appbrief_process_names]
filename = appbrief_process_names.csv
case_sensitive_match = false
max_matches = 1000

[appbrief_guarded_images]
filename = appbrief_guarded_images.csv
match_type = WILDCARD(image_path)
case_sensitive_match = false
max_matches = 1000

[appbrief_guarded_commands]
filename = appbrief_guarded_commands.csv
match_type = WILDCARD(command_line)
case_sensitive_match = false
max_matches = 1000

[appbrief_domains]
filename = appbrief_domains.csv
match_type = WILDCARD(domain)
case_sensitive_match = false
max_matches = 1000

"""

APPLICATION_TRANSFORM = """[appbrief_applications]
filename = appbrief_applications.csv
case_sensitive_match = false
max_matches = 1
"""

PATH_TRANSFORM = """[appbrief_paths]
filename = appbrief_paths.csv
case_sensitive_match = false
max_matches = 1000
"""

SIGNER_TRANSFORM = """[appbrief_signers]
filename = appbrief_signers.csv
case_sensitive_match = false
max_matches = 1000
"""

WINDOWS_IMAGE_SPL = """index=YOUR_ENDPOINT_INDEX sourcetype=YOUR_PROCESS_SOURCETYPE earliest=-30d
| eval appbrief_platform="Win", appbrief_process=FileName, appbrief_image=FolderPath
| lookup appbrief_guarded_images platform_code AS appbrief_platform process_name AS appbrief_process image_path AS appbrief_image OUTPUTNEW match_json AS appbrief_match
| where isnotnull(appbrief_match)
| mvexpand appbrief_match
| spath input=appbrief_match path=slug output=appbrief_slug
| spath input=appbrief_match path=title output=appbrief_title
| spath input=appbrief_match path=category output=appbrief_category
| spath input=appbrief_match path=guard_kind output=appbrief_guard_kind
| spath input=appbrief_match path=source_url output=appbrief_source
| table _time host appbrief_platform appbrief_process appbrief_image appbrief_slug appbrief_title appbrief_category appbrief_guard_kind appbrief_source
"""

WINDOWS_COMMAND_SPL = """index=YOUR_ENDPOINT_INDEX sourcetype=YOUR_PROCESS_SOURCETYPE earliest=-30d
| eval appbrief_platform="Win", appbrief_process=FileName, appbrief_command=ProcessCommandLine
| lookup appbrief_guarded_commands platform_code AS appbrief_platform process_name AS appbrief_process command_line AS appbrief_command OUTPUTNEW match_json AS appbrief_match
| where isnotnull(appbrief_match)
| mvexpand appbrief_match
| spath input=appbrief_match path=slug output=appbrief_slug
| spath input=appbrief_match path=title output=appbrief_title
| spath input=appbrief_match path=category output=appbrief_category
| spath input=appbrief_match path=source_url output=appbrief_source
| table _time host appbrief_process appbrief_command appbrief_slug appbrief_title appbrief_category appbrief_source
"""

PROCESS_LEADS_SPL = """index=YOUR_ENDPOINT_INDEX sourcetype=YOUR_PROCESS_SOURCETYPE earliest=-30d
| eval appbrief_platform="Win", appbrief_process=FileName, appbrief_image=FolderPath
| lookup appbrief_process_names platform_code AS appbrief_platform process_name AS appbrief_process OUTPUTNEW match_json AS appbrief_match
| where isnotnull(appbrief_match)
| mvexpand appbrief_match
| spath input=appbrief_match path=slug output=appbrief_candidate
| spath input=appbrief_match path=category output=appbrief_category
| spath input=appbrief_match path=guard_kind output=appbrief_guard_kind
| spath input=appbrief_match path=guard_value output=appbrief_guard_value
| spath input=appbrief_match path=brief_url output=appbrief_brief
| table _time host appbrief_process appbrief_image appbrief_candidate appbrief_category appbrief_guard_kind appbrief_guard_value appbrief_brief
"""

NETWORK_SPL = """index=YOUR_NETWORK_INDEX sourcetype=YOUR_NETWORK_SOURCETYPE earliest=-30d
| eval appbrief_remote=lower(RemoteUrl)
| rex field=appbrief_remote "^(?:[a-z][a-z0-9+.-]*://)?(?<appbrief_domain>[^/:?#]+)"
| lookup appbrief_domains domain AS appbrief_domain OUTPUTNEW match_json AS appbrief_match
| where isnotnull(appbrief_match)
| mvexpand appbrief_match
| spath input=appbrief_match path=slug output=appbrief_candidate
| spath input=appbrief_match path=title output=appbrief_title
| spath input=appbrief_match path=category output=appbrief_category
| spath input=appbrief_match path=source_url output=appbrief_source
| table _time host RemoteUrl appbrief_domain appbrief_candidate appbrief_title appbrief_category appbrief_source
"""

APPLICATION_ENRICH_SPL = """index=YOUR_ENDPOINT_INDEX sourcetype=YOUR_PROCESS_SOURCETYPE earliest=-30d
| eval appbrief_platform="Win", appbrief_process=FileName
| lookup appbrief_process_names platform_code AS appbrief_platform process_name AS appbrief_process OUTPUTNEW match_json AS appbrief_match
| where isnotnull(appbrief_match)
| mvexpand appbrief_match
| spath input=appbrief_match path=slug output=appbrief_slug
| spath input=appbrief_match path=guard_kind output=appbrief_guard_kind
| spath input=appbrief_match path=guard_value output=appbrief_guard_value
| lookup appbrief_applications slug AS appbrief_slug OUTPUTNEW title AS appbrief_title category AS appbrief_category vendor AS appbrief_vendor supported_os AS appbrief_supported_os presence_mode AS appbrief_presence_mode brief_url AS appbrief_brief
| table _time host appbrief_process appbrief_slug appbrief_title appbrief_category appbrief_vendor appbrief_supported_os appbrief_presence_mode appbrief_guard_kind appbrief_guard_value appbrief_brief
"""

PATH_INVENTORY_SPL = """| inputlookup appbrief_paths
| search slug="YOUR_APP_SLUG"
| table slug title platform path source_url source_party updated_utc brief_url
"""

SIGNER_SPL = """index=YOUR_ENDPOINT_INDEX sourcetype=YOUR_SIGNED_PROCESS_SOURCETYPE earliest=-30d
| eval appbrief_platform="Windows", appbrief_process=FileName, appbrief_signer=Signer
| where isnotnull(SHA256) AND isnotnull(appbrief_signer)
| lookup appbrief_signers platform AS appbrief_platform process_name AS appbrief_process signer AS appbrief_signer OUTPUTNEW match_json AS appbrief_match
| where isnotnull(appbrief_match)
| mvexpand appbrief_match
| spath input=appbrief_match path=slug output=appbrief_slug
| spath input=appbrief_match path=title output=appbrief_title
| spath input=appbrief_match path=guard_kind output=appbrief_guard_kind
| spath input=appbrief_match path=guard_value output=appbrief_guard_value
| spath input=appbrief_match path=source_url output=appbrief_source
| table _time host SHA256 appbrief_process appbrief_signer FolderPath appbrief_slug appbrief_title appbrief_guard_kind appbrief_guard_value appbrief_source
"""


def render(processes_csv: str, domains_csv: str,
           applications_csv: str = "", paths_csv: str = "",
           signers_csv: str = "") -> dict[str, str]:
    """Return files relative to ``feeds/splunk/`` from the reviewed source feeds.

    Image-prefix and image-glob selectors use Splunk WILDCARD lookup semantics.
    They are triage leads: Splunk's ``*`` can cross directory separators, whereas
    some source catalog globs are narrower. Verify the actual package and signer.
    """
    processes = _process_rows(processes_csv)
    domains = _domain_rows(domains_csv)
    applications = _application_rows(applications_csv) if applications_csv else []
    paths = _path_rows(paths_csv) if paths_csv else []
    signers = _signer_rows(signers_csv) if signers_csv else []
    image_rows = []
    command_rows = []
    for row in processes:
        kind, value = row["guard_kind"], row["guard_value"]
        metadata = {key: row[key] for key in IMAGE_FIELDS if key not in ("image_path",)}
        if kind in ("image_path_prefix", "image_path_glob", "image_path_exact"):
            if kind != "image_path_glob" and any(char in value for char in "*?"):
                raise ValueError("processes: wildcard in literal image-path guard")
            pattern = (value + "*" if kind == "image_path_prefix" else
                       value.replace("?", "*") if kind == "image_path_glob" else value)
            image_rows.append({"image_path": pattern, **metadata})
        elif kind == "command_line_contains":
            if "*" in value or "?" in value:
                raise ValueError("processes: wildcard in literal command-line guard")
            command_rows.append({
                "command_line": f"*{value}*",
                **{key: row[key] for key in COMMAND_FIELDS if key != "command_line"},
            })
    output = {
        "lookups/appbrief_process_names.csv": _csv(_matched(processes), PROCESS_LOOKUP_FIELDS),
        "lookups/appbrief_guarded_images.csv": _csv(_matched(image_rows), IMAGE_LOOKUP_FIELDS),
        "lookups/appbrief_guarded_commands.csv": _csv(_matched(command_rows), COMMAND_LOOKUP_FIELDS),
        "lookups/appbrief_domains.csv": _csv(_matched(domains), DOMAIN_LOOKUP_FIELDS),
        "default/transforms.conf": TRANSFORMS + (APPLICATION_TRANSFORM if applications_csv else "")
                                   + (PATH_TRANSFORM if paths_csv else "")
                                   + (SIGNER_TRANSFORM if signers_csv else ""),
        "examples/windows_image_presence.spl": WINDOWS_IMAGE_SPL,
        "examples/windows_command_presence.spl": WINDOWS_COMMAND_SPL,
        "examples/windows_process_leads.spl": PROCESS_LEADS_SPL,
        "examples/network_domain_leads.spl": NETWORK_SPL,
    }
    if applications_csv:
        output["lookups/appbrief_applications.csv"] = _csv(applications, APPLICATION_FIELDS)
        output["examples/application_enrichment.spl"] = APPLICATION_ENRICH_SPL
    if paths_csv:
        output["lookups/appbrief_paths.csv"] = _csv(paths, PATH_FIELDS)
        output["examples/path_inventory.spl"] = PATH_INVENTORY_SPL
    if signers_csv:
        output["lookups/appbrief_signers.csv"] = _csv(_matched(signers), SIGNER_LOOKUP_FIELDS)
        output["examples/windows_same_image_signer.spl"] = SIGNER_SPL
    return output
