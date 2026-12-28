"""Render Defender XDR advanced-hunting lookups for the public AppBrief feeds.

Feed rows remain data in ``externaldata``. No CSV value is interpolated into KQL.
"""

from __future__ import annotations

import csv
from io import StringIO


BASE_URL = "https://midnightcomms.github.io/app-brief/feeds"
PROCESS_COLUMNS = (
    "slug", "title", "category", "platform", "platform_code", "process_name",
    "guard_kind", "guard_value", "source_url", "source_party", "updated_utc", "brief_url",
)
DOMAIN_COLUMNS = (
    "slug", "title", "category", "domain", "source_url", "source_party",
    "updated_utc", "brief_url",
)
SIGNER_COLUMNS = (
    "slug", "title", "category", "platform", "process_name", "signer",
    "guard_kind", "guard_value", "source_url", "source_party", "updated_utc", "brief_url",
)
GUARDS = {"none", "image_path_prefix", "image_path_glob", "image_path_exact",
          "command_line_contains"}


def _check_csv(content: str, columns: tuple[str, ...], *, guarded: bool) -> None:
    if not isinstance(content, str):
        raise ValueError("feed content must be text")
    rows = csv.DictReader(StringIO(content, newline=""))
    if tuple(rows.fieldnames or ()) != columns:
        raise ValueError("feed columns do not match the Defender lookup contract")
    for row in rows:
        if None in row or any(value is None for value in row.values()):
            raise ValueError("feed row has the wrong number of columns")
        if guarded:
            kind = row["guard_kind"]
            value = row["guard_value"]
            if kind not in GUARDS or (kind == "none" and value) or (kind != "none" and not value):
                raise ValueError("feed row has an invalid guard")


def _process_query() -> str:
    return f'''// AppBrief reviewed process leads. Choose a time window for your tenant.
// image_path_glob is matched by its fixed prefix only; use the per-app KQL for the full guard.
let AppBriefProcesses = externaldata(
    slug:string, title:string, category:string, platform:string, platform_code:string,
    process_name:string, guard_kind:string, guard_value:string, source_url:string,
    source_party:string, updated_utc:string, brief_url:string)
    [@"{BASE_URL}/processes.csv"]
    with (format="csv", ignoreFirstRecord=true)
    | where isnotempty(process_name)
    | extend JoinFileName=tolower(process_name);
DeviceProcessEvents
| where Timestamp > ago(7d)
| extend JoinFileName=tolower(FileName)
| join kind=inner AppBriefProcesses on JoinFileName
| extend GlobPrefix=tostring(split(guard_value, "*")[0])
| where guard_kind == "none"
    or (guard_kind == "image_path_prefix" and FolderPath startswith guard_value)
    or (guard_kind == "image_path_exact" and FolderPath =~ guard_value)
    or (guard_kind == "image_path_glob" and strlen(GlobPrefix) >= 8 and FolderPath startswith GlobPrefix)
    or (guard_kind == "command_line_contains" and ProcessCommandLine contains guard_value)
| extend MatchScope=case(guard_kind == "none", "name-only lead",
                         guard_kind == "image_path_glob", "partial glob: fixed-prefix lead",
                         "guarded lead")
| extend candidate_platform=platform
| project Timestamp, DeviceName, FileName, FolderPath, ProcessCommandLine,
          ['title'], slug, category, candidate_platform, MatchScope, guard_kind, guard_value,
          source_url, source_party, updated_utc, brief_url
'''


def _domain_query() -> str:
    return f'''// Exact-host network contacts are service leads, not proof of installation.
let AppBriefDomains = externaldata(
    slug:string, title:string, category:string, domain:string, source_url:string,
    source_party:string, updated_utc:string, brief_url:string)
    [@"{BASE_URL}/domains.csv"]
    with (format="csv", ignoreFirstRecord=true)
    | where isnotempty(domain)
    | extend HostKey=tolower(domain);
DeviceNetworkEvents
| where Timestamp > ago(7d) and isnotempty(RemoteUrl)
| extend ParsedHost=tostring(parse_url(RemoteUrl).Host)
| extend HostKey=tolower(iff(isempty(ParsedHost),
                            tostring(parse_url(strcat("https://", RemoteUrl)).Host),
                            ParsedHost))
| where isnotempty(HostKey)
| join kind=inner AppBriefDomains on HostKey
| project Timestamp, DeviceName, RemoteUrl, RemoteIP, RemotePort,
          InitiatingProcessFileName, ['title'], slug, category, domain,
          source_url, source_party, updated_utc, brief_url
'''


def _signer_query() -> str:
    return f'''// A signer match is an attribution lead; verify the installed image and certificate chain.
let AppBriefSigners = externaldata(
    slug:string, title:string, category:string, platform:string, process_name:string,
    signer:string, guard_kind:string, guard_value:string, source_url:string,
    source_party:string, updated_utc:string, brief_url:string)
    [@"{BASE_URL}/signers.csv"]
    with (format="csv", ignoreFirstRecord=true)
    | where isnotempty(signer) and isnotempty(process_name)
    | extend JoinFileName=tolower(process_name), JoinSigner=tolower(signer);
DeviceProcessEvents
| where Timestamp > ago(7d) and isnotempty(SHA1)
| extend JoinFileName=tolower(FileName)
| join kind=inner (
    DeviceFileCertificateInfo
    | where Timestamp > ago(30d) and isnotempty(SHA1)
    | summarize arg_max(Timestamp, Signer, Issuer, IsSigned, IsTrusted) by DeviceId, SHA1
    | project DeviceId, SHA1, Signer, Issuer, IsSigned, IsTrusted
  ) on DeviceId, SHA1
| extend JoinSigner=tolower(Signer)
| join kind=inner AppBriefSigners on JoinFileName, JoinSigner
| extend GlobPrefix=tostring(split(guard_value, "*")[0])
| where guard_kind == "none"
    or (guard_kind == "image_path_prefix" and FolderPath startswith guard_value)
    or (guard_kind == "image_path_exact" and FolderPath =~ guard_value)
    or (guard_kind == "image_path_glob" and strlen(GlobPrefix) >= 8 and FolderPath startswith GlobPrefix)
    or (guard_kind == "command_line_contains" and ProcessCommandLine contains guard_value)
| extend MatchScope=case(guard_kind == "none", "name-and-signer lead",
                         guard_kind == "image_path_glob", "partial glob: fixed-prefix-and-signer lead",
                         "guarded signer lead")
| extend candidate_platform=platform
| project Timestamp, DeviceName, FileName, FolderPath, SHA1, Signer, Issuer,
          IsSigned, IsTrusted, ['title'], slug, category, candidate_platform, MatchScope,
          guard_kind, guard_value, source_url, source_party, updated_utc, brief_url
'''


def render(processes_csv: str, domains_csv: str, signers_csv: str) -> dict[str, str]:
    """Return query downloads relative to ``feeds/defender/``.

    Checking the CSV contracts here makes a broken feed fail before publication.
    The returned queries contain only fixed, public feed URLs and KQL source text.
    """
    _check_csv(processes_csv, PROCESS_COLUMNS, guarded=True)
    _check_csv(domains_csv, DOMAIN_COLUMNS, guarded=False)
    _check_csv(signers_csv, SIGNER_COLUMNS, guarded=True)
    return {
        "process_lookup.kql": _process_query(),
        "domain_lookup.kql": _domain_query(),
        "signer_lookup.kql": _signer_query(),
    }
