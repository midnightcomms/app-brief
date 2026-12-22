"""A chart refresh must update the chart page's UTC timestamp."""

from __future__ import annotations

import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from ranked_catalog import load, markdown, research_key, research_links  # noqa: E402


class RankedTimestampTests(unittest.TestCase):
    def test_completed_chart_uses_latest_chart_or_research_time(self) -> None:
        _, records = load()
        links = research_links(records)
        record = next(item for item in records if research_key(item) in links)
        checked = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        rendered = markdown(record, checked, links)
        metadata = yaml.safe_load(rendered.split("---", 2)[1])
        self.assertEqual(metadata["updated_utc"], max(checked, links[research_key(record)]["reviewed_utc"]))


if __name__ == "__main__":
    unittest.main()
