#!/usr/bin/env python3
"""Render the reviewed NVD CPE/CVE snapshot into GitHub-readable app briefs."""

from __future__ import annotations

import argparse
import re
from datetime import datetime, timezone
from pathlib import Path

from catalog import APPS, read_markdown, vulnerability_sections, vulnerability_snapshot


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--slug", action="append", dest="slugs",
                        help="Only synchronize the named product; repeat for more products")
    args = parser.parse_args()
    selected = set(args.slugs or [])
    snapshot = vulnerability_snapshot()
    if selected:
        missing = selected - set(snapshot["products"])
        if missing:
            parser.error("unknown product slug(s): " + ", ".join(sorted(missing)))
    checked = snapshot["checked_utc"]
    date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    changed = 0
    for path in sorted(APPS.rglob("*.md")):
        meta, body = read_markdown(path)
        if selected and meta["slug"] not in selected:
            continue
        product = snapshot["products"][meta["slug"]]
        meta["cpe"] = product["cpe"]
        meta["cve_snapshot"] = {
            "checked_utc": product.get("checked_utc", checked),
            "window_start_utc": product.get("window_start_utc", snapshot["window_start_utc"]),
            "source": snapshot["source"],
            "cves": product["cves"],
            "cve_basis": product.get("cve_basis", "cpe"),
        }
        for key in ("count_status", "count_note"):
            if key in product:
                meta["cve_snapshot"][key] = product[key]
        cpe_section, cve_section = vulnerability_sections(meta)
        top_pattern = r"## CPE and vulnerability identity\n[\s\S]*?(?=\n## Application brief\n)"
        if re.search(top_pattern, body):
            body = re.sub(top_pattern, lambda _: cpe_section.rstrip() + "\n", body, count=1)
        else:
            body = body.replace("## Application brief\n", cpe_section + "\n## Application brief\n", 1)
        cve_pattern = r"## CVEs published in the past six months\n[\s\S]*?(?=\n## Threat intelligence and security research\n)"
        if re.search(cve_pattern, body):
            body = re.sub(cve_pattern, lambda _: cve_section.rstrip() + "\n", body, count=1)
        else:
            body = body.replace("## Threat intelligence and security research\n",
                                cve_section + "\n## Threat intelligence and security research\n", 1)
        raw = path.read_text(encoding="utf-8")
        front = raw.split("\n---\n", 1)[0]
        original_body = raw.split("\n---\n", 1)[1]
        if body == original_body:
            continue
        front = re.sub(r"updated: '[^']+'", f"updated: '{date}'", front, count=1)
        front = re.sub(r"updated_utc: '[^']+'", f"updated_utc: '{timestamp}'", front, count=1)
        path.write_text(front + "\n---\n" + body, encoding="utf-8")
        changed += 1
    print(f"Synchronized CPE/CVE sections in {changed} briefs")


if __name__ == "__main__":
    main()
