"""Deterministic SIEM lookup feeds derived only from validated, reviewed briefs."""

from __future__ import annotations

import csv
import hashlib
import io
import json
from collections.abc import Iterable

from catalog import certificate_signer, publisher_facts, source_party

PROCESS_COLUMNS = ("slug", "title", "category", "platform", "platform_code", "process_name",
                   "guard_kind", "guard_value", "source_url", "source_party", "updated_utc", "brief_url")
DOMAIN_COLUMNS = ("slug", "title", "category", "domain", "source_url", "source_party",
                  "updated_utc", "brief_url")
SIGNER_COLUMNS = ("slug", "title", "category", "platform", "process_name", "signer",
                  "guard_kind", "guard_value", "source_url", "source_party", "updated_utc", "brief_url")
PATH_COLUMNS = ("slug", "title", "category", "platform", "platform_code", "path", "source_url",
                "source_party", "updated_utc", "brief_url")
APPLICATION_COLUMNS = ("slug", "title", "category", "vendor", "website", "presence_mode",
                       "supported_os", "updated_utc", "brief_url", "publisher_year", "publisher_country",
                       "publisher_source_url", "publisher_source_party", "publisher_country_source_url",
                       "publisher_country_source_party", "publisher_fact_scope", "publisher_entity",
                       "cpe_status", "cve_count", "signing_status")


def _common(meta: dict) -> dict[str, str]:
    return {"slug": meta["slug"], "title": meta["title"], "category": meta["category"],
            "updated_utc": meta["updated_utc"],
            "brief_url": f"https://midnightcomms.github.io/app-brief/apps/{meta['slug']}/index.html"}


def _evidence(meta: dict, item: dict) -> dict[str, str]:
    return {"source_url": item["source"], "source_party": source_party(item, meta)}


def _csv(columns: tuple[str, ...], rows: Iterable[dict]) -> str:
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, columns, lineterminator="\n", extrasaction="raise")
    writer.writeheader()
    for row in sorted(rows, key=lambda row: tuple(str(row[column]).casefold() for column in columns)):
        writer.writerow(row)
    return output.getvalue()


def _windows_guards(meta: dict, process_name: str) -> list[tuple[str, str]]:
    if not meta.get("windows_process_path_guard", False):
        return [("none", "")]
    guarded = []
    for item in meta["indicators"]["paths"]:
        if not item.get("detect", True):
            continue
        path = item["value"]
        if path.lower().endswith(".exe") and not path.lower().endswith("\\" + process_name.lower()):
            continue
        kind = ("image_path_glob" if "*" in path else
                "image_path_exact" if path.lower().endswith(".exe") else "image_path_prefix")
        guarded.append((kind, path))
    return guarded


def canonical_feeds(found: list[tuple[dict, str]]) -> dict[str, str]:
    """Build portable CSV lookups; never promote charts or context-only indicators."""
    publishers = publisher_facts()
    processes: list[dict] = []
    domains: list[dict] = []
    signers: list[dict] = []
    paths: list[dict] = []
    applications: list[dict] = []
    for meta, _ in found:
        common = _common(meta)
        for item in meta["indicators"]["binaries"]:
            if not item.get("detect", True):
                continue
            for guard_kind, guard_value in _windows_guards(meta, item["value"]):
                processes.append({**common, "platform": "Windows", "platform_code": "Win",
                                  "process_name": item["value"], "guard_kind": guard_kind,
                                  "guard_value": guard_value, **_evidence(meta, item)})
        for platform, inventory in meta.get("platform_indicators", {}).items():
            platform_code = {"macOS": "Mac", "Linux": "Lin"}[platform]
            for item in inventory.get("processes", []):
                if not item.get("detect", True):
                    continue
                guard_kind = ("image_path_exact" if item.get("image_path_guard") else
                              "command_line_contains" if item.get("require_marker") else "none")
                guard_value = item.get("image_path_guard") or (
                    item.get("command_line_marker", "") if item.get("require_marker") else "")
                processes.append({**common, "platform": platform, "platform_code": platform_code,
                                  "process_name": item["value"], "guard_kind": guard_kind,
                                  "guard_value": guard_value, **_evidence(meta, item)})
            for item in inventory.get("paths", []):
                if item.get("detect", True):
                    paths.append({**common, "platform": platform, "platform_code": platform_code,
                                  "path": item["value"], **_evidence(meta, item)})
        for item in meta["indicators"]["paths"]:
            if item.get("detect", True):
                paths.append({**common, "platform": "Windows", "platform_code": "Win",
                              "path": item["value"], **_evidence(meta, item)})
        for item in meta["indicators"]["domains"]:
            if item.get("detect", True) and not item["value"].startswith("*."):
                domains.append({**common, "domain": item["value"].lower(), **_evidence(meta, item)})
        review = meta["signing_review"]
        if review["status"] == "certificate":
            signer_items = [({"name": certificate_signer(cert["subject"]), "source": cert["source"],
                              "source_party": source_party(cert, meta)})
                            for cert in meta["indicators"]["certificates"]]
        elif review["status"] == "signer-observed":
            signer_items = [item for item in review["signers"] if item.get("queryable", True)]
        else:
            signer_items = []
        for process in processes:
            if process["slug"] != meta["slug"] or process["platform"] != "Windows":
                continue
            for signer in signer_items:
                signers.append({**common, "platform": "Windows", "process_name": process["process_name"],
                                "signer": signer["name"], "guard_kind": process["guard_kind"],
                                "guard_value": process["guard_value"], **_evidence(meta, signer)})
        publisher = publishers.get(meta["vendor"])
        if publisher is None:
            raise ValueError(f"publisher facts: missing {meta['vendor']}")
        cpe = meta["cpe"]
        applications.append({**common, "vendor": meta["vendor"], "website": meta["website"],
                             "presence_mode": meta.get("presence_mode", "endpoint"),
                             "supported_os": "; ".join(item["name"] for item in meta["supported_os"]),
                             "publisher_year": publisher.get("year") or "",
                             "publisher_country": publisher["country"],
                             "publisher_source_url": publisher["source"],
                             "publisher_source_party": publisher["source_party"],
                             "publisher_country_source_url": publisher.get("country_source", publisher["source"]),
                             "publisher_country_source_party": publisher.get("country_source_party", publisher["source_party"]),
                             "publisher_fact_scope": publisher.get("fact_scope", "organization"),
                             "publisher_entity": publisher.get("entity", meta["vendor"]),
                             "cpe_status": cpe["status"],
                             "cve_count": len(meta["cve_snapshot"]["cves"]),
                             "signing_status": review["status"]})
    return {"feeds/processes.csv": _csv(PROCESS_COLUMNS, processes),
            "feeds/domains.csv": _csv(DOMAIN_COLUMNS, domains),
            "feeds/signers.csv": _csv(SIGNER_COLUMNS, signers),
            "feeds/paths.csv": _csv(PATH_COLUMNS, paths),
            "feeds/applications.csv": _csv(APPLICATION_COLUMNS, applications)}


def expected_feeds(found: list[tuple[dict, str]]) -> dict[str, str]:
    """Canonical CSV plus provider-ready queries and lookup configuration."""
    from integrations import kql, logscale, splunk

    files = canonical_feeds(found)
    processes = files["feeds/processes.csv"]
    domains = files["feeds/domains.csv"]
    signers = files["feeds/signers.csv"]
    for provider, rendered in (("defender", kql.render(processes, domains, signers)),
                               ("logscale", logscale.render(processes, domains)),
                               ("splunk", splunk.render(processes, domains,
                                                        files["feeds/applications.csv"],
                                                        files["feeds/paths.csv"],
                                                        signers))):
        for name, content in rendered.items():
            if not name or name.startswith("/") or ".." in name.split("/") or not content.endswith("\n"):
                raise ValueError(f"invalid {provider} integration artifact: {name}")
            full_name = f"feeds/{provider}/{name}"
            if full_name in files:
                raise ValueError(f"duplicate integration artifact: {full_name}")
            files[full_name] = content
    files["feeds/manifest.json"] = json.dumps({
        "schema_version": 1,
        "last_brief_updated_utc": max(meta["updated_utc"] for meta, _ in found),
        "files": {name.removeprefix("feeds/"): {
            "url": "https://midnightcomms.github.io/app-brief/" + name,
            "sha256": hashlib.sha256(content.encode("utf-8")).hexdigest(),
            "bytes": len(content.encode("utf-8")),
            **({"rows": len(content.splitlines()) - 1} if name.endswith(".csv") else {}),
        } for name, content in sorted(files.items())},
    }, ensure_ascii=False, separators=(",", ":")) + "\n"
    return files
