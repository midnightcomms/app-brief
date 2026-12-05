#!/usr/bin/env python3
"""Build the catalog and derive presence hunts from reviewed Markdown profiles."""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import uuid
from datetime import date
from pathlib import Path

import yaml
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
APPS = ROOT / "apps"
GENERATED = ROOT / "generated"
SITE = ROOT / "_site"
NAMESPACE = uuid.UUID("4e2a4e2d-2efb-48ea-b6ab-f4cfb3f9d36d")
SLUG = re.compile(r"^[a-z][a-z0-9-]*$")
DOMAIN = re.compile(r"^(?:\*\.)?[a-z0-9.-]+\.[a-z]{2,}$")
FILE = re.compile(r"^[A-Za-z0-9._-]+\.exe$", re.I)
MD = MarkdownIt("commonmark", {"html": False}).enable("table")


def read_markdown(path: Path) -> tuple[dict, str]:
    raw = path.read_text(encoding="utf-8")
    if not raw.startswith("---\n"):
        raise ValueError(f"{path}: missing YAML front matter")
    parts = raw.split("\n---\n", 1)
    if len(parts) != 2:
        raise ValueError(f"{path}: unclosed YAML front matter")
    meta = yaml.safe_load(parts[0][4:])
    if not isinstance(meta, dict) or not isinstance(meta.get("category"), str) or not meta["category"].strip():
        raise ValueError(f"{path}: category is required")
    return meta, parts[1]


def validate_profile(path: Path, meta: dict) -> None:
    for key in ("title", "slug", "category", "summary", "vendor", "website", "updated"):
        if not isinstance(meta.get(key), str) or not meta[key].strip():
            raise ValueError(f"{path}: {key} is required")
    if meta["slug"] != path.stem or not SLUG.fullmatch(meta["slug"]):
        raise ValueError(f"{path}: slug must match filename")
    if not SLUG.fullmatch(meta["category"]):
        raise ValueError(f"{path}: category must be a lowercase slug")
    try:
        date.fromisoformat(meta["updated"])
    except ValueError as exc:
        raise ValueError(f"{path}: updated must be YYYY-MM-DD") from exc
    if not meta["website"].startswith("https://"):
        raise ValueError(f"{path}: website must use HTTPS")
    indicators = meta.get("indicators")
    if not isinstance(indicators, dict):
        raise ValueError(f"{path}: indicators mapping is required")
    if not indicators.get("binaries"):
        raise ValueError(f"{path}: at least one sourced executable is required")
    for kind in ("binaries", "paths", "domains"):
        items = indicators.get(kind, [])
        if not isinstance(items, list):
            raise ValueError(f"{path}: indicators.{kind} must be a list")
        seen: set[str] = set()
        for item in items:
            if not isinstance(item, dict) or not isinstance(item.get("value"), str):
                raise ValueError(f"{path}: invalid {kind} indicator")
            if not isinstance(item.get("source"), str) or not item["source"].startswith("https://"):
                raise ValueError(f"{path}: every {kind} indicator needs an HTTPS source")
            if not isinstance(item.get("role"), str) or not item["role"].strip():
                raise ValueError(f"{path}: every {kind} indicator needs a role")
            if "detect" in item and not isinstance(item["detect"], bool):
                raise ValueError(f"{path}: detect must be true or false")
            value = item["value"]
            if value.lower() in seen:
                raise ValueError(f"{path}: duplicate {kind} indicator {value}")
            seen.add(value.lower())
            if any(c in value for c in "\r\n\x00"):
                raise ValueError(f"{path}: control character in indicator")
            if kind == "binaries" and not FILE.fullmatch(value):
                raise ValueError(f"{path}: invalid Windows executable {value}")
            if kind == "domains" and not DOMAIN.fullmatch(value):
                raise ValueError(f"{path}: invalid domain {value}")
            if kind == "paths" and (not re.match(r"^[A-Z]:\\", value, re.I) or '"' in value):
                raise ValueError(f"{path}: invalid Windows path {value}")


def profiles() -> list[tuple[dict, str]]:
    found = []
    for path in sorted(APPS.glob("*.md")):
        meta, body = read_markdown(path)
        validate_profile(path, meta)
        headings = ("## Application brief", "## Endpoint footprint", "## Network telemetry", "## Signing certificates", "## Company and iconography", "## Analyst notes")
        if any(heading not in body for heading in headings):
            raise ValueError(f"{path}: missing required brief section")
        found.append((meta, body))
    return found


def detected(meta: dict, kind: str) -> list[dict]:
    return [x for x in meta["indicators"].get(kind, []) if x.get("detect", True)]


def q(value: str) -> str:
    return json.dumps(value, ensure_ascii=True)


def kql(meta: dict) -> dict[str, str]:
    slug = meta["slug"]
    names = [x["value"] for x in detected(meta, "binaries")]
    paths = [x["value"] for x in detected(meta, "paths")]
    domains = [x["value"] for x in detected(meta, "domains")]
    if not names:
        return {}
    name_list = ", ".join(map(q, names))
    prefix = f"// Application: {meta['title']}\n// Category: {meta['category']}\n// Purpose: presence hunting, not a maliciousness verdict\n"
    out = {
        f"{slug}-process.kql": prefix +
        "DeviceProcessEvents\n| where Timestamp > ago(30d)\n"
        f"| where FileName in~ ({name_list})\n"
        "| project Timestamp, DeviceName, FileName, FolderPath, SHA1, ProcessCommandLine\n",
        f"{slug}-signing.kql": prefix +
        "DeviceProcessEvents\n| where Timestamp > ago(30d)\n"
        f"| where FileName in~ ({name_list}) and isnotempty(SHA1)\n"
        "| join kind=leftouter (DeviceFileCertificateInfo\n"
        "    | project SHA1, IsSigned, IsTrusted, Signer, Issuer, CertificateSerialNumber\n"
        ") on SHA1\n"
        "| project Timestamp, DeviceName, FileName, FolderPath, SHA1, IsSigned, IsTrusted, Signer, Issuer, CertificateSerialNumber\n",
    }
    if paths:
        clauses = " or ".join(f"FolderPath startswith {q(p)}" for p in paths)
        out[f"{slug}-path.kql"] = prefix + "DeviceProcessEvents\n| where Timestamp > ago(30d)\n" + f"| where FileName in~ ({name_list}) and ({clauses})\n" + "| project Timestamp, DeviceName, FileName, FolderPath, SHA1\n"
    if domains:
        clauses = " or ".join(
            f"RemoteHost endswith {q(d[1:])}" if d.startswith("*.")
            else f"(RemoteHost =~ {q(d)} or RemoteHost endswith {q('.' + d)})"
            for d in domains
        )
        out[f"{slug}-network.kql"] = prefix + "DeviceNetworkEvents\n| where Timestamp > ago(30d)\n" + f"| where InitiatingProcessFileName in~ ({name_list})\n" + "| extend RemoteHost = iff(RemoteUrl contains \"://\", tostring(parse_url(RemoteUrl).Host), RemoteUrl)\n" + f"| where {clauses}\n" + "| project Timestamp, DeviceName, InitiatingProcessFileName, InitiatingProcessFolderPath, RemoteUrl, RemoteIP, RemotePort, Protocol\n"
    return out


def sigma(meta: dict) -> dict[str, str]:
    slug = meta["slug"]
    names = [x["value"] for x in detected(meta, "binaries")]
    domains = [x["value"] for x in detected(meta, "domains")]
    paths = [x["value"] for x in detected(meta, "paths")]
    out: dict[str, str] = {}
    common = {
        "status": "experimental",
        "author": "AppBrief",
        "date": meta["updated"],
        "references": sorted({x["source"] for kind in ("binaries", "domains") for x in meta["indicators"].get(kind, [])}),
        "falsepositives": ["Authorized administrative deployment; verify against the organization's approved RMM inventory."],
        "level": "informational",
    }
    if names:
        rule = {
            "title": f"{meta['title']} Agent Process Presence",
            "id": str(uuid.uuid5(NAMESPACE, slug + ":process")),
            "description": f"Finds Windows processes associated with {meta['title']} for application inventory and threat hunting.",
            **common,
            "logsource": {"category": "process_creation", "product": "windows"},
            "detection": {"selection": {"Image|endswith": ["\\" + name for name in names]}, "condition": "selection"},
        }
        out[f"{slug}-process.yml"] = yaml.safe_dump(rule, sort_keys=False, allow_unicode=True)
        if paths:
            path_rule = {
                "title": f"{meta['title']} Agent Path Presence",
                "id": str(uuid.uuid5(NAMESPACE, slug + ":path")),
                "description": f"Finds {meta['title']} process images in documented installation paths.",
                **common,
                "logsource": {"category": "process_creation", "product": "windows"},
                "detection": {
                    "selection_name": {"Image|endswith": ["\\" + name for name in names]},
                    "selection_path": {"Image|startswith": paths},
                    "condition": "selection_name and selection_path",
                },
            }
            out[f"{slug}-path.yml"] = yaml.safe_dump(path_rule, sort_keys=False, allow_unicode=True)
    if domains:
        exact = [d for d in domains if not d.startswith("*.")]
        suffix = [d[1:] for d in domains if d.startswith("*.")]
        detection = {}
        if exact:
            detection["selection_exact"] = {"QueryName": exact}
        if suffix:
            detection["selection_subdomain"] = {"QueryName|endswith": suffix}
        detection["condition"] = " or ".join(detection)
        rule = {
            "title": f"{meta['title']} DNS Presence",
            "id": str(uuid.uuid5(NAMESPACE, slug + ":dns")),
            "description": f"Finds DNS lookups associated with {meta['title']}; correlate with the agent process before attribution.",
            **common,
            "logsource": {"category": "dns_query", "product": "windows"},
            "detection": detection,
        }
        out[f"{slug}-dns.yml"] = yaml.safe_dump(rule, sort_keys=False, allow_unicode=True)
    return out


def expected_files(meta: dict) -> dict[str, str]:
    slug = meta["slug"]
    return {f"{slug}/{name}": content for name, content in {**kql(meta), **sigma(meta)}.items()}


def generate() -> None:
    all_files = {name: content for meta, _ in profiles() for name, content in expected_files(meta).items()}
    if GENERATED.exists():
        shutil.rmtree(GENERATED)
    for name, content in all_files.items():
        path = GENERATED / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    print(f"Generated {len(all_files)} detection downloads")


def page(title: str, body: str, asset_prefix: str, search: bool = False) -> str:
    script = f'<script defer src="{asset_prefix}assets/search.js"></script>' if search else ""
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="referrer" content="no-referrer"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self'; style-src 'self'; script-src 'self'; connect-src 'none'; base-uri 'none'; form-action 'none'; object-src 'none'">
<title>{html.escape(title)} | AppBrief</title><link rel="icon" type="image/svg+xml" href="{asset_prefix}assets/favicon.svg"><link rel="stylesheet" href="{asset_prefix}assets/site.css">{script}</head>
<body><header><a class="brand" href="{asset_prefix}index.html">AppBrief</a><span>Evidence-led application presence</span></header>
<main>{body}</main><footer>Read-only catalog · Verify indicators against your environment before use. · <a href="{asset_prefix}schema-provenance.json">Schema check</a></footer></body></html>'''


def build() -> None:
    subprocess.run([sys.executable, str(ROOT / "scripts" / "lint.py")], check=True)
    found = profiles()
    if SITE.exists():
        shutil.rmtree(SITE)
    (SITE / "apps").mkdir(parents=True)
    (SITE / "downloads").mkdir(parents=True)
    shutil.copytree(ROOT / "site-assets", SITE / "assets")
    cards = []
    categories = sorted({m["category"] for m, _ in found})
    for meta, body in found:
        slug = meta["slug"]
        downloads = expected_files(meta)
        dl = "".join(f'<li><a download href="../../downloads/{html.escape(name)}">{html.escape(Path(name).name)}</a></li>' for name in sorted(downloads))
        article = f'<p class="eyebrow">{html.escape(meta["category"])}</p><article>{MD.render(body)}</article><section><h2>Detection downloads</h2><ul>{dl}</ul></section>'
        dest = SITE / "apps" / slug
        dest.mkdir()
        (dest / "index.html").write_text(page(meta["title"], article, "../../"), encoding="utf-8")
        for name, content in downloads.items():
            path = SITE / "downloads" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        search_text = " ".join([meta["title"], meta["vendor"], meta["summary"], *[x["value"] for kind in ("binaries", "domains") for x in meta["indicators"].get(kind, [])]])
        cards.append(f'<a class="card" href="apps/{slug}/index.html" data-category="{html.escape(meta["category"])}" data-search="{html.escape(search_text.lower(), quote=True)}"><span class="eyebrow">{html.escape(meta["category"])}</span><strong>{html.escape(meta["title"])}</strong><span>{html.escape(meta["summary"])}</span></a>')
    options = "".join(f'<option value="{html.escape(c)}">{html.escape(c.upper())}</option>' for c in categories)
    home = f'<section class="hero"><p class="eyebrow">APPLICATION PRESENCE CATALOG</p><h1>Find the software behind the signal.</h1><p>Source-linked application briefs and downloadable presence hunts for defenders.</p></section><section class="controls"><label>Search <input id="search" type="search" placeholder="Name, vendor, domain, binary"></label><label>Category <select id="category"><option value="">All categories</option>{options}</select></label></section><p id="count" role="status"></p><section class="grid" id="cards">{"".join(cards)}</section><p class="footnote">Initial cohort follows G2’s 2026 five-product RMM selection; this is not a market-share ranking. <a href="https://learn.g2.com/best-rmm-software">Selection source</a></p>'
    (SITE / "index.html").write_text(page("Catalog", home, "", search=True), encoding="utf-8")
    shutil.copy2(ROOT / "schema" / "current.json", SITE / "schema-provenance.json")
    (SITE / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built {len(found)} application pages")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("generate", "build"))
    args = parser.parse_args()
    (generate if args.action == "generate" else build)()
