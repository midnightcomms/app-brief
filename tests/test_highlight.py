"""Syntax color must never alter or execute detection source text."""

import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from highlight import highlight_code  # noqa: E402


class TextCollector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def visible_text(markup):
    parser = TextCollector()
    parser.feed(markup)
    return "".join(parser.parts)


class HighlightTest(unittest.TestCase):
    def test_all_generated_downloads_round_trip(self):
        for path in (ROOT / "generated").rglob("*"):
            if path.suffix not in (".kql", ".yml", ".logscale"):
                continue
            with self.subTest(path=path.name):
                source = path.read_text(encoding="utf-8")
                language = {".kql": "kql", ".yml": "yaml", ".logscale": "logscale"}[path.suffix]
                self.assertEqual(visible_text(highlight_code(source, language)), source)

    def test_kql_and_sigma_have_distinct_token_styles(self):
        kql = highlight_code('// note\nDeviceProcessEvents\n| where Timestamp > ago(30d) and FileName == "x.exe"\n', "kql")
        for token in ("tok-comment", "tok-table", "tok-keyword", "tok-function", "tok-number", "tok-string"):
            self.assertIn(token, kql)
        sigma = highlight_code('title: Example Rule\nreferences:\n- https://example.com/\ndetection:\n  condition: selection\n', "yaml")
        for token in ("tok-key", "tok-value", "tok-url"):
            self.assertIn(token, sigma)
        logscale = highlight_code('#event_simpleName=ProcessRollup2\n| ImageFileName=/\\\\7z\\.exe$/i\n| table([aid], limit=1000)\n', "logscale")
        for token in ("tok-key", "tok-string", "tok-function", "tok-number"):
            self.assertIn(token, logscale)

    def test_untrusted_text_is_escaped(self):
        source = '// <script>alert("x")</script>\n| where FileName == "<img src=x>"\n'
        rendered = highlight_code(source, "kql")
        self.assertNotIn("<script", rendered)
        self.assertNotIn("<img", rendered)
        self.assertEqual(visible_text(rendered), source)


if __name__ == "__main__":
    unittest.main()
