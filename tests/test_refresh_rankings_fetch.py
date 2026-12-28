"""Microsoft Store chart fetches recover from transient transport failures only."""

from __future__ import annotations

import json
import sys
import unittest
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


if __name__ == "__main__":
    unittest.main()
