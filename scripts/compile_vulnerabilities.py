#!/usr/bin/env python3
"""Compile reviewed product CPE families and a downloaded NVD CVE snapshot."""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode

import yaml

from catalog import APPS, ROOT, VULNERABILITIES, read_markdown, six_month_cutoff

REVIEW = ROOT / "data" / "cpe_review.yml"


def family(criteria: str) -> str | None:
    parts = criteria.split(":")
    if len(parts) < 5 or parts[0:2] != ["cpe", "2.3"]:
        return None
    return ":".join(parts[2:5])


def vulnerable_families(configurations: list[dict]) -> set[str]:
    found: set[str] = set()

    def visit(node: dict) -> None:
        for match in node.get("cpeMatch", []):
            if match.get("vulnerable"):
                name = family(match.get("criteria", ""))
                if name:
                    found.add(name)
        for child in [*node.get("nodes", []), *node.get("children", [])]:
            visit(child)

    for configuration in configurations:
        visit(configuration)
    return found


def cvss(vulnerability: dict) -> tuple[float | None, str | None, str | None]:
    metrics = vulnerability.get("metrics", {})
    for key, version in (("cvssMetricV40", "4.0"), ("cvssMetricV31", "3.1"),
                         ("cvssMetricV30", "3.0"), ("cvssMetricV2", "2.0")):
        options = metrics.get(key, [])
        if not options:
            continue
        metric = next((item for item in options if item.get("type") == "Primary"), options[0])
        data = metric["cvssData"]
        score = data.get("baseScore")
        severity = data.get("baseSeverity") or metric.get("baseSeverity")
        if score is not None and not severity:
            severity = ("NONE" if score == 0 else "LOW" if score < 4 else
                        "MEDIUM" if score < 7 else "HIGH" if score < 9 else "CRITICAL")
        return score, version, severity
    return None, None, None


def summary(vulnerability: dict) -> str:
    descriptions = vulnerability.get("descriptions", [])
    english = next((item["value"] for item in descriptions if item.get("lang") == "en"), "Description unavailable in NVD")
    clean = re.sub(r"\s+", " ", english).strip()
    if len(clean) <= 360:
        return clean
    return clean[:357].rsplit(" ", 1)[0] + "…"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--snapshot-dir", type=Path, required=True)
    parser.add_argument("--checked-utc", help="UTC timestamp at which the NVD collection ended")
    args = parser.parse_args()
    manifest = args.snapshot_dir / "manifest.json"
    checked = (args.checked_utc or
               (json.loads(manifest.read_text(encoding="utf-8"))["checked_utc"] if manifest.exists() else None) or
               datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    checked_date = datetime.fromisoformat(checked.replace("Z", "+00:00")).date()
    cutoff = six_month_cutoff(checked_date)
    reviews = yaml.safe_load(REVIEW.read_text(encoding="utf-8"))
    profiles = {meta["slug"]: meta for path in sorted(APPS.rglob("*.md")) for meta, _ in [read_markdown(path)]}
    if set(reviews) != set(profiles):
        raise ValueError("CPE review must contain exactly one entry per application")
    results: dict[str, dict] = {}
    by_family: dict[str, set[str]] = {}
    for slug, meta in profiles.items():
        review = reviews[slug]
        candidates = json.loads((args.snapshot_dir / "cpes" / f"{slug}.json").read_text(encoding="utf-8"))
        available = {name for row in candidates["products"]
                     if not row["cpe"].get("deprecated")
                     for name in [family(row["cpe"]["cpeName"])] if name}
        selected = review.get("families", [])
        if review["status"] == "matched" and (not selected or any(name not in available for name in selected)):
            raise ValueError(f"{slug}: selected CPE family not verified in NVD search")
        if review["status"] == "not-found" and selected:
            raise ValueError(f"{slug}: no-match review cannot have CPE families")
        if review.get("historical_only", False) not in (True, False) or (review.get("historical_only") and review["status"] != "not-found"):
            raise ValueError(f"{slug}: historical-only review requires no current CPE family")
        if not review.get("scope_note"):
            raise ValueError(f"{slug}: scope note is required")
        identifiers = ["cpe:2.3:" + name + ":*:*:*:*:*:*:*:*" for name in selected]
        search_term = review.get("search_term", meta["title"])
        source = "https://services.nvd.nist.gov/rest/json/cpes/2.0?" + urlencode({"keywordSearch": search_term})
        results[slug] = {"cpe": {"status": review["status"], "identifiers": identifiers,
                                 "source": source, "scope_note": review["scope_note"]}, "cves": []}
        if review.get("historical_only"):
            results[slug]["cpe"]["historical_only"] = True
        for name in selected:
            by_family.setdefault(name, set()).add(slug)
    cve_files = sorted((args.snapshot_dir / "cves").glob("*.json"))
    if not cve_files:
        raise ValueError("NVD CVE snapshot is empty")
    seen_ids: set[str] = set()
    for path in cve_files:
        data = json.loads(path.read_text(encoding="utf-8"))
        for row in data.get("vulnerabilities", []):
            vulnerability = row["cve"]
            cve_id = vulnerability["id"]
            if cve_id in seen_ids or vulnerability.get("vulnStatus", "").lower() == "rejected":
                continue
            seen_ids.add(cve_id)
            published = vulnerability["published"][:10]
            if not cutoff.isoformat() <= published <= checked_date.isoformat():
                continue
            matching = vulnerable_families(vulnerability.get("configurations", []))
            slugs = {slug for name in matching for slug in by_family.get(name, ())}
            if not slugs:
                continue
            score, version, severity = cvss(vulnerability)
            item = {"id": cve_id, "published_utc": published, "summary": summary(vulnerability),
                    "score": score, "score_version": version, "severity": severity}
            for slug in slugs:
                results[slug]["cves"].append(item)
    for item in results.values():
        item["cves"].sort(key=lambda row: (row["published_utc"], row["id"]), reverse=True)
    document = {"checked_utc": checked, "window_start_utc": cutoff.isoformat(),
                "source": "https://services.nvd.nist.gov/rest/json/cves/2.0", "products": results}
    VULNERABILITIES.write_text(yaml.safe_dump(document, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")
    print(f"Wrote {len(results)} product reviews and {sum(len(item['cves']) for item in results.values())} product CVE links")


if __name__ == "__main__":
    main()
