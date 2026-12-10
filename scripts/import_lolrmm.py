#!/usr/bin/env python3
"""Import independently admitted LOLRMM identities as attributed Markdown leads.

The importer reads downloaded public JSON and homepage HTML. It never executes source
content or promotes source-reported indicators to detections. Fetch those two URLs
with read-only GET, inspect the files, then pass them to this script.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import unicodedata
from collections import defaultdict
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import json
import yaml
from lolrmm_sources import load_admissions, load_exclusions, source_visible

ROOT = Path(__file__).resolve().parents[1]
SOURCE_URL = "https://lolrmm.io/api/rmm_tools.json"
LICENSE_URL = "https://github.com/magicsword-io/LOLRMM/blob/main/LICENSE"
DEST = ROOT / "data" / "lolrmm_sources.yml"
CANDIDATES = ROOT / "rmm-candidates" / "rmm"

# Only confirmed product-family aliases. Similar vendors and generic launchers remain separate.
ALIASES = {
    "access-remote-pc": "remotepc",
    "ninjaone-formerly-ninjarmm": "ninjaone",
    "ninjarmm": "ninjaone",
    "connectwise-control": "screenconnect",
    "connectwise": "screenconnect",
    "splashtop-remote": "splashtop",
    "splashtop-beta": "splashtop",
    "msp360": "msp360-rmm",
    "level": "level-rmm",
    "manage-engine-desktop-central": "manageengine-endpoint-central",
    "centrastage-now-datto": "datto-rmm",
    "labteach-connectwise-automate": "connectwise-automate",
    "labtech-rmm-now-connectwise-automate": "connectwise-automate",
    "connectwise-automate-labtech": "connectwise-automate",
    "n-able-advanced-monitoring-agent": "n-able-n-sight",
    "kaseya-vsa": "kaseya-vsa",
    "tanium": "tanium-client",
    "tanium-deploy": "tanium-client",
    "webex-remote-access": "webex",
    "gotoassist-goto-resolve": "goto-resolve",
    "gotoassist": "goto-resolve",
    "gotoassist-agent-desktop-console": "goto-resolve",
    "stifler-2pint-software": "stifler-2pint",
    "remoteutilities": "remote-utilities",
    "remote-manipulator-system": "remote-utilities",
    "crosstec-remote-control": "netsupport-manager",
    "lite-manager": "litemanager",
    "netop-remote-control-aka-impero-connect": "impero-connect",
    "netop-remote-control-impero-connect": "impero-connect",
    "mionet-also-known-as-wd-anywhere-access": "mionet-wd-anywhere-access",
    "mionet-wd-anywhere-access": "mionet-wd-anywhere-access",
    # XSight replaced Pocket Controller; its endpoint identity is separate.
    "pocket-controller-soti-xsight": "soti-xsight",
    "ntr-remote": "ntrsupport-pro",
    "netviewer-gotomeet": "netviewer",
    "quest-kace-agent-formerly-dell-kace": "quest-kace-agent",
    "jump-desktop": "jump-desktop-connect",
    "aspia": "aspia-host",
    "fleetdeck-io": "fleetdeck",
    "freshservice": "freshservice-discovery-agent",
    "invgate": "invgate-assets",
    "ninite-pro-ninite-agent": "ninite-agent",
    "aweray": "sunlogin",
    "netop": "impero-connect",
    "isl-light": "isl-online",
    "goverlan": "goverlan-reach",
    "jump-cloud": "jumpcloud-agent",
    "dw-service": "dwservice",
    "laplink-everywhere": "syspectr",
    "n-able-remote-access-software": "n-able-take-control",
    "beanywhere": "n-able-take-control",
    "addigy": "addigy-agent",
    "beyondtrust-bomgar": "beyondtrust-remote-support",
    "landesk": "ivanti-endpoint-manager",
    "ehorus": "pandora-rc-ehorus",
    "vs-code-remote-tunnels": "visual-studio-code",
    "ivanti-remote-control": "ivanti-endpoint-manager",
    "comodo-rmm": "itarian",
    "rmm-247ithelp-com-connectwise": "screenconnect",
    "acronis-cyber-protect-remotix": "acronis-cyber-protect-connect",
    "barracuda": "barracuda-rmm",
}

class SourceLinks(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.by_name: dict[str, list[str]] = defaultdict(list)
        self.in_row = False
        self.in_link = False
        self.row_found = False
        self.href = ""
        self.label: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = dict(attrs)
        if tag == "tr":
            self.in_row, self.row_found = True, False
        if (tag == "a" and self.in_row and not self.row_found
                and (data.get("href") or "").startswith("/tools/")):
            self.in_link = True
            self.href = data["href"] or ""
            self.label = []

    def handle_data(self, data: str) -> None:
        if self.in_link:
            self.label.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "a" and self.in_link:
            self.in_link, self.row_found = False, True
            name = re.sub(r"\s+", " ", " ".join(self.label)).strip()
            if re.fullmatch(r"/tools/[a-z0-9-]+/", self.href):
                self.by_name[name].append("https://lolrmm.io" + self.href)
        if tag == "tr":
            self.in_row = False


def slugify(value: str) -> str:
    ascii_name = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode().lower()
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", ascii_name)).strip("-")


def clean_name(value: object) -> str:
    if not isinstance(value, str):
        raise ValueError("LOLRMM name must be text")
    value = re.sub(r"\s+", " ", value).strip()
    if not value or len(value) > 120 or any(ord(c) < 32 or c in "<>`" for c in value):
        raise ValueError(f"unsafe LOLRMM name: {value!r}")
    return value


def https_url(value: object) -> str | None:
    if not isinstance(value, str) or not value.startswith("https://") or len(value) > 500:
        return None
    parsed = urlsplit(value)
    if not parsed.hostname or parsed.username or parsed.password or parsed.fragment:
        return None
    return value


def source_os(values: object) -> list[str]:
    if not isinstance(values, list):
        return []
    mapped = []
    for raw in values:
        if not isinstance(raw, str):
            continue
        normalized = raw.strip().lower()
        label = {"windows": "Windows", "mac": "macOS", "macos": "macOS", "linux": "Linux"}.get(normalized)
        if label and label not in mapped:
            mapped.append(label)
    return mapped


def md_escape(value: str) -> str:
    return re.sub(r"([\\`*_{}\[\]()#+.!|>])", r"\\\1", value)


def main() -> None:
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--json", type=Path, required=True, help="LOLRMM /api/rmm_tools.json downloaded by read-only GET")
    cli.add_argument("--html", type=Path, required=True, help="LOLRMM homepage HTML downloaded by read-only GET")
    args = cli.parse_args()
    raw = args.json.read_bytes()
    feed = json.loads(raw)
    if not isinstance(feed, list):
        raise ValueError("LOLRMM feed must be a list")
    parser = SourceLinks()
    parser.feed(args.html.read_text(encoding="utf-8"))
    rmm_name_counts = defaultdict(int)
    for entry in feed:
        if isinstance(entry, dict) and entry.get("Category") == "RMM":
            rmm_name_counts[clean_name(entry.get("Name"))] += 1
    name_occurrences = defaultdict(int)
    reviewed = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    briefs = {}
    for path in (ROOT / "apps").glob("*/*.md"):
        meta = yaml.safe_load(path.read_text(encoding="utf-8").split("\n---\n", 1)[0][4:])
        briefs[meta["slug"]] = meta
    by_title = {slugify(meta["title"]): slug for slug, meta in briefs.items()}
    records = []
    for entry in feed:
        if not isinstance(entry, dict) or entry.get("Category") != "RMM":
            continue
        name = clean_name(entry.get("Name"))
        source_urls = parser.by_name.get(name)
        if not source_urls:
            raise ValueError(f"No LOLRMM detail page for {name}")
        if len(source_urls) != rmm_name_counts[name]:
            raise ValueError(f"Ambiguous LOLRMM detail pages for {name}")
        source_url = source_urls[name_occurrences[name]]
        name_occurrences[name] += 1
        raw_slug = slugify(name)
        if not raw_slug:
            raise ValueError(f"No slug for {name}")
        if raw_slug[0].isdigit():
            raw_slug = "rmm-" + raw_slug
        product_slug = ALIASES.get(raw_slug, raw_slug)
        brief_slug = product_slug if product_slug in briefs else by_title.get(raw_slug)
        details = entry.get("Details") if isinstance(entry.get("Details"), dict) else {}
        website = https_url(details.get("Website"))
        modified = entry.get("LastModified")
        if not isinstance(modified, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", modified):
            modified = None
        records.append({"name": name, "product_slug": product_slug,
                        "brief_slug": brief_slug, "source_urls": [source_url],
                        "website": website, "source_os_claims": source_os(details.get("SupportedOS")),
                        "source_last_modified": modified})
    if len(records) < 250:
        raise ValueError(f"LOLRMM RMM count unexpectedly low: {len(records)}")
    excluded = load_exclusions(records)
    admitted = load_admissions(records)
    if set(excluded) & set(admitted):
        raise ValueError("LOLRMM source cannot be both admitted and excluded")
    groups: dict[str, list[dict]] = defaultdict(list)
    for record in records:
        if not source_visible(record, admitted, excluded):
            continue
        groups[record["brief_slug"] or record["product_slug"]].append(record)
    candidates = {slug: members for slug, members in groups.items() if slug not in briefs}
    CANDIDATES.mkdir(parents=True, exist_ok=True)
    desired: set[Path] = set()
    for slug, members in sorted(candidates.items()):
        source_urls = list(dict.fromkeys(url for member in members for url in member["source_urls"]))
        identity_sources = list(dict.fromkeys((admitted[url]["evidence_url"], admitted[url]["evidence_party"])
                                                 for url in source_urls))
        identity_sources = [{"url": url, "party": party} for url, party in identity_sources]
        identity_reviewed = max(admitted[url]["reviewed_utc"] for url in source_urls)
        names = list(dict.fromkeys(member["name"] for member in members))
        os_claims = list(dict.fromkeys(os for member in members for os in member["source_os_claims"]))
        meta = {"title": names[0], "slug": slug, "category": "rmm", "status": "in-progress",
                "source_category": "RMM", "source_party": "third-party", "source": "LOLRMM",
                "source_names": names,
                "source_urls": source_urls, "source_record_count": len(members),
                "identity_evidence": identity_sources, "identity_reviewed_utc": identity_reviewed,
                "source_supported_os_claims": os_claims, "updated": reviewed[:10], "updated_utc": reviewed}
        os_text = ", ".join(os_claims) if os_claims else "Not established in the source entry"
        source_list = "\n".join(f"- [LOLRMM source record]({url}) (Third party)" for url in source_urls)
        identity_list = "\n".join(f"- [Independent product identity]({item['url']}) ({'First' if item['party'] == 'first-party' else 'Third'} party)"
                                  for item in identity_sources)
        aliases = ("Also listed as: " + ", ".join(md_escape(name) for name in names[1:]) + ".\n\n") if len(names) > 1 else ""
        body = (f"# {md_escape(names[0])}\n\n## Research status\n\n"
                "LOLRMM lists this entry as RMM. AppBrief independently reviewed the product identity; "
                "endpoint process and path, signer, network destination, company facts, and six-month CVE mapping remain unverified. "
                "This is an in-progress research lead and has no downloadable detection templates. "
                "Source classification is provisional until AppBrief completes product-specific endpoint research.\n\n"
                f"## Independent identity evidence\n\n{identity_list}\n\n"
                f"{aliases}## Source-listed operating systems\n\n{os_text}. These are source claims, not verified endpoint coverage.\n\n"
                "## Next research steps\n\nConfirm supported desktop builds, installed "
                "processes and paths, signer identity, network behavior, business facts, threat research, and "
                "NVD product mapping from independent evidence. Promote to `apps/<category>/` only after "
                "the publication linter accepts the sourced brief and generated detections.\n\n"
                f"## Credits and sources\n\n{source_list}\n- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)\n"
                "- [LOLRMM Apache-2.0 license](../../licenses/LOLRMM-LICENSE.txt) (Third party)\n")
        path = CANDIDATES / f"{slug}.md"
        path.write_text("---\n" + yaml.safe_dump(meta, sort_keys=False, allow_unicode=True) + "---\n\n" + body, encoding="utf-8")
        desired.add(path)
    for old in CANDIDATES.glob("*.md"):
        if old not in desired:
            old.unlink()
    snapshot = {"source": "LOLRMM", "source_url": SOURCE_URL,
                "source_license": LICENSE_URL, "source_sha256": hashlib.sha256(raw).hexdigest(),
                "reviewed_utc": reviewed, "source_rmm_record_count": len(records),
                "source_excluded_record_count": len(excluded),
                "source_admitted_record_count": len(admitted),
                "source_unreviewed_record_count": sum(not record["brief_slug"] and not any(
                    url in excluded or url in admitted for url in record["source_urls"])
                    for record in records),
                "records": records}
    DEST.write_text(yaml.safe_dump(snapshot, sort_keys=False, allow_unicode=True), encoding="utf-8")
    print(f"Imported {len(records)} RMM source records as {len(candidates)} identity-reviewed in-progress product cards; {len(groups) - len(candidates)} products have researched briefs; {len(excluded)} entries excluded; {snapshot['source_unreviewed_record_count']} hidden pending identity review")

if __name__ == "__main__":
    main()
