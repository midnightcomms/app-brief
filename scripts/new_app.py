#!/usr/bin/env python3
"""Create a reviewable Markdown intake draft from an app name or base domain."""

from __future__ import annotations

import argparse
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = re.compile(r"^[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?\.[a-z]{2,}$")


def main() -> None:
    cli = argparse.ArgumentParser()
    group = cli.add_mutually_exclusive_group(required=True)
    group.add_argument("--domain", help="Vendor base domain, for example example.com")
    group.add_argument("--name", help="Application or vendor name")
    cli.add_argument("--category", required=True, help="Catalog category, for example rmm")
    cli.add_argument("--website", help="Required for a name-only intake")
    cli.add_argument("--web", action="store_true", help="Draft a browser-only service profile")
    args = cli.parse_args()
    if args.domain and not DOMAIN.fullmatch(args.domain.lower()):
        cli.error("--domain must be a base DNS domain")
    if args.name and not args.website:
        cli.error("--website is required with --name")
    website = args.website or f"https://{args.domain.lower()}/"
    if not website.startswith("https://"):
        cli.error("website must use HTTPS")
    title = args.name or args.domain.split(".")[0].title()
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    category = re.sub(r"[^a-z0-9-]+", "-", args.category.lower()).strip("-")
    if not slug or not category:
        cli.error("name and category need letters or numbers")
    dest = ROOT / "drafts" / f"{slug}.md"
    if dest.exists() or any((ROOT / "apps").rglob(dest.name)):
        cli.error(f"profile already exists: {dest.name}")
    now = datetime.now(timezone.utc)
    meta = {"title": title, "slug": slug, "category": category, "website": website,
            "updated": now.date().isoformat(), "updated_utc": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "supported_os": [], "recent_research": [],
            "status": "draft", "indicators": {"binaries": [], "paths": [], "domains": [], "certificates": []}}
    if args.web:
        host = urlparse(website).hostname
        if not host or not DOMAIN.fullmatch(host.lower()):
            cli.error("--web requires an HTTPS website with a DNS hostname")
        meta["presence_mode"] = "web"
        meta["supported_os"] = [{"name": "Browser-based access", "scope": "Confirm supported browsers and devices before publication.", "source": website}]
        meta["indicators"]["domains"] = [{"value": host.lower(), "role": "Official web entry point; verify before publication", "source": website}]
    footprint_note = "Document native client binaries only when supported by product-specific evidence. Shared browsers do not identify an installed web service." if args.web else "Add vendor-documented binary names and installation paths to front matter. Record version, platform, and exceptions here."
    network_note = "Verify the exact web entry hostname and document its limits; it is not a complete backend allowlist." if args.web else "Add documented agent destinations to front matter. Set `detect: false` on console, download, or ambiguous domains."
    signing_note = "No local signing certificate can be assigned to browser access; document separately verified native clients if present." if args.web else "Add a sourced signer subject or record that none is established. The generated signing hunt will inspect observed certificates."
    body = f"""# {title}

## CPE and vulnerability identity

Review the exact product in the NVD CPE dictionary, including platform and component scope. Add the reviewed mapping to `data/vulnerabilities.yml`, then run `scripts/sync_vulnerabilities.py`.

## Application brief

Add a sourced description of the product and its management capabilities.

## Endpoint footprint

{footprint_note}

## Operating system support

Add each supported operating system under `supported_os` in front matter with its product or agent scope and a vendor source. Distinguish agent-based support from MDM, mobile apps, and agentless integrations.

## Network telemetry

{network_note}

## Signing certificates

{signing_note}

## Company and iconography

Add publisher, parent company if applicable, and a source for the current logo or brand guide. Link to assets rather than copying them.

## Analyst notes

Explain likely benign uses, false positives, and what corroborating evidence is needed.

## TPRM intake considerations

Describe the vendor's access to endpoints and data, potential risk, and questions for security, privacy, legal, resilience, and exit planning. Link to vendor evidence and distinguish unanswered questions from verified controls.

## CVEs published in the past six months

Use the NVD CPE-associated CVE snapshot for the six calendar months ending on the review date. Record the count, descriptions, scores, and any unscored CVEs in `data/vulnerabilities.yml`, then synchronize this section.

## Threat intelligence and security research

Add reviewed security or malware research published in the past six calendar months, including the article title, publication date, direct HTTPS link, and a precise scope note. If no stories have been reviewed, state that clearly.

## Sources

- [Vendor website]({website})
"""
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("---\n" + yaml.safe_dump(meta, sort_keys=False) + "---\n\n" + body, encoding="utf-8")
    print(f"Created {dest}. Review evidence, complete required metadata, then move to apps/{category}/.")


if __name__ == "__main__":
    main()
