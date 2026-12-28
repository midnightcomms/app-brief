"""Microsoft Store chart fetches recover from transient transport failures only."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import refresh_rankings  # noqa: E402


URL = "https://www.microsoft.com/en-gb/store/top-free/apps/pc?skipitems=900"


def chart_payload(*, offset: int = 900, count: int = 50) -> bytes:
    locale = "en-gb"
    cards = [{"productId": f"AB{i:010d}", "title": f"App {i}",
              "pdpUri": f"https://www.microsoft.com/{locale}/p/app-{i}/AB{i:010d}"}
             for i in range(count)]
    payload = {"baseParams": {"locale": locale, "listName": "top-free",
                              "deviceType": "pc", "department": "apps"},
               "offset": offset, "productType": "apps", "totalProducts": 1000,
               "cards": cards}
    return b"<script>window.__List__=" + json.dumps(payload).encode() + b"</script>"


class MicrosoftPcChartFetchTests(unittest.TestCase):
    def test_retries_transient_http_status_before_parsing_valid_page(self) -> None:
        payload = chart_payload()
        with patch.object(refresh_rankings, "fetch_curl_bytes", side_effect=[
                RuntimeError(f"{URL}: unexpected HTTP status or response size"), payload]) as fetch, \
             patch.object(refresh_rankings, "_pace_store_request") as pace, \
             patch.object(refresh_rankings.time, "sleep") as sleep:
            country, offset, rows = refresh_rankings.pc_page(("gb", 900))
        self.assertEqual((country, offset, len(rows)), ("gb", 900, 50))
        self.assertEqual(rows[0]["rank"], 901)
        self.assertEqual(fetch.call_count, 2)
        self.assertEqual(pace.call_count, 2)
        self.assertEqual(fetch.call_args_list[0].args, (URL,))
        sleep.assert_called_once()

    def test_exhausted_http_failures_do_not_publish_a_partial_chart(self) -> None:
        failure = RuntimeError(f"{URL}: unexpected HTTP status or response size")
        with patch.object(refresh_rankings, "fetch_curl_bytes", side_effect=failure) as fetch, \
             patch.object(refresh_rankings, "_pace_store_request") as pace, \
             patch.object(refresh_rankings.time, "sleep"):
            with self.assertRaisesRegex(RuntimeError, "unexpected HTTP status"):
                refresh_rankings.pc_page(("gb", 900))
        self.assertEqual(fetch.call_count, 4)
        self.assertEqual(pace.call_count, 4)

    def test_changed_chart_identity_and_incomplete_page_still_fail_closed(self) -> None:
        for payload in (chart_payload(offset=850), chart_payload(count=39)):
            with self.subTest(payload=payload[:80]), patch.object(
                    refresh_rankings, "fetch_curl_bytes", return_value=payload), \
                 patch.object(refresh_rankings, "_pace_store_request"), \
                 patch.object(refresh_rankings.time, "sleep") as sleep:
                with self.assertRaisesRegex(ValueError, "incomplete or changed"):
                    refresh_rankings.pc_page(("gb", 900))
                sleep.assert_not_called()

    def test_transport_fallback_preserves_original_source_dates_and_files(self) -> None:
        old_time = (datetime.now(timezone.utc) - timedelta(days=5)).isoformat(
            timespec="seconds").replace("+00:00", "Z")
        windows = {"as_of_utc": old_time, "source": "Microsoft Store Top free Apps on PC",
                   "applications": [{}] * 1000}
        asia = {"as_of_utc": old_time, "source": "Asia desktop application charts",
                "applications": [{}] * 50}
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder)
            old_files = {}
            for kind, snapshot in (("windows", windows), ("asia", asia)):
                path = out / f"{kind}.json"
                path.write_text(json.dumps(snapshot) + "\n", encoding="utf-8")
                old_files[kind] = path.read_bytes()
            current = lambda as_of: {"as_of_utc": as_of, "applications": []}
            with patch.object(refresh_rankings, "OUT", out), \
                 patch.object(refresh_rankings, "windows_snapshot", side_effect=RuntimeError("curl exit 28")), \
                 patch.object(refresh_rankings, "asia_snapshot", side_effect=RuntimeError("curl exit 28")), \
                 patch.object(refresh_rankings, "mac_snapshot", side_effect=current), \
                 patch.object(refresh_rankings, "linux_snapshot", side_effect=current), \
                 patch.object(refresh_rankings, "desktop_snapshot", side_effect=lambda as_of, *_: current(as_of)), \
                 patch.object(refresh_rankings, "workplace_snapshot", side_effect=current), \
                 patch.object(refresh_rankings, "web_snapshot", side_effect=current), \
                 patch.object(refresh_rankings, "write_markdown"), \
                 patch.object(refresh_rankings, "write_asia_markdown") as write_asia, \
                 patch.object(sys, "argv", ["refresh_rankings.py", "--kind", "all"]):
                refresh_rankings.main()
            self.assertEqual((out / "windows.json").read_bytes(), old_files["windows"])
            self.assertEqual((out / "asia.json").read_bytes(), old_files["asia"])
            desktop = json.loads((out / "desktop.json").read_text(encoding="utf-8"))
            self.assertNotEqual(desktop["as_of_utc"], old_time)
            write_asia.assert_not_called()

    def test_old_or_wrong_cached_source_does_not_authorize_fallback(self) -> None:
        stale = (datetime.now(timezone.utc) - timedelta(days=15)).isoformat(
            timespec="seconds").replace("+00:00", "Z")
        now = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
        with tempfile.TemporaryDirectory() as folder, patch.object(refresh_rankings, "OUT", Path(folder)):
            path = Path(folder) / "windows.json"
            for source in ("Microsoft Store Top free Apps on PC", "Unrelated chart"):
                snapshot = {"as_of_utc": stale if source.startswith("Microsoft") else now,
                            "source": source, "applications": [{}] * 1000}
                path.write_text(json.dumps(snapshot), encoding="utf-8")
                with self.subTest(source=source), self.assertRaisesRegex(RuntimeError, "no recent verified cache"):
                    refresh_rankings.cached_snapshot("windows", now, RuntimeError("timeout"))


if __name__ == "__main__":
    unittest.main()
