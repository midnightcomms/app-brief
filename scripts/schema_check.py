#!/usr/bin/env python3
"""Fetch Microsoft's live Defender XDR advanced hunting schema before a batch."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://learn.microsoft.com/en-us/defender-xdr/"
PAGES = {
    "index": "advanced-hunting-schema-tables",
    "DeviceProcessEvents": "advanced-hunting-deviceprocessevents-table",
    "DeviceNetworkEvents": "advanced-hunting-devicenetworkevents-table",
    "DeviceFileCertificateInfo": "advanced-hunting-devicefilecertificateinfo-table",
}
REQUIRED = {
    "DeviceProcessEvents": {"Timestamp", "DeviceName", "FileName", "FolderPath", "SHA1", "ProcessCommandLine"},
    "DeviceNetworkEvents": {"Timestamp", "DeviceName", "InitiatingProcessFileName", "InitiatingProcessFolderPath", "RemoteUrl", "RemoteIP", "RemotePort", "Protocol"},
    "DeviceFileCertificateInfo": {"Timestamp", "DeviceName", "SHA1", "IsSigned", "IsTrusted", "Signer", "Issuer", "CertificateSerialNumber"},
}


class Tables(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.tables: list[list[list[str]]] = []
        self.table: list[list[str]] | None = None
        self.row: list[str] | None = None
        self.cell: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "table":
            self.table = []
        elif tag == "tr" and self.table is not None:
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.cell = []

    def handle_data(self, data: str) -> None:
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag in ("td", "th") and self.cell is not None and self.row is not None:
            self.row.append(" ".join("".join(self.cell).split()))
            self.cell = None
        elif tag == "tr" and self.row is not None and self.table is not None:
            self.table.append(self.row)
            self.row = None
        elif tag == "table" and self.table is not None:
            self.tables.append(self.table)
            self.table = None


def fetch(url: str) -> bytes:
    request = Request(url, headers={"User-Agent": "AppBrief-schema-check/1.0", "Accept": "text/html"})
    with urlopen(request, timeout=30) as response:
        if response.status != 200:
            raise RuntimeError(f"{url}: HTTP {response.status}")
        data = response.read(4_000_001)
    if len(data) > 4_000_000:
        raise RuntimeError(f"{url}: response exceeds 4 MB")
    return data


def check() -> dict:
    raw = {name: fetch(BASE + slug) for name, slug in PAGES.items()}
    index = raw["index"].decode("utf-8")
    for name, slug in PAGES.items():
        if name != "index" and slug not in index:
            raise RuntimeError(f"Microsoft schema index no longer links {name}")
    columns: dict[str, list[str]] = {}
    for name in REQUIRED:
        parser = Tables()
        parser.feed(raw[name].decode("utf-8"))
        tables = [table for table in parser.tables if table and table[0] and table[0][0].lower() == "column name"]
        if len(tables) != 1:
            raise RuntimeError(f"{name}: expected one column table, found {len(tables)}")
        names = {row[0] for row in tables[0][1:] if row}
        absent = REQUIRED[name] - names
        if absent:
            raise RuntimeError(f"{name}: missing columns: {', '.join(sorted(absent))}")
        columns[name] = sorted(names)
    return {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "source": BASE + PAGES["index"],
        "pages": {name: {"url": BASE + slug, "sha256": hashlib.sha256(raw[name]).hexdigest()} for name, slug in PAGES.items()},
        "columns": columns,
    }


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--output", type=Path, default=ROOT / "schema" / "current.json")
    args = cli.parse_args()
    result = check()  # Any network or parsing error aborts the batch.
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Checked Microsoft schema at {result['checked_at']}")
