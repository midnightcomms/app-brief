"""Publication gate regression tests using isolated copies of the catalog."""

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

import yaml

SOURCE = Path(__file__).resolve().parents[1]

# These tests mutate isolated catalog copies to exercise one publication gate at
# a time. Freeze only the CVE-age policy inside their subprocesses; the real
# command-line linter and repository vulnerability evidence stay untouched.
FIXTURE_CVE_AGE = """import runpy
import sys
from unittest.mock import patch
sys.path.insert(0, 'scripts')
import catalog
with patch.object(catalog, 'vulnerability_review_max_age_days', return_value=10**9):
    runpy.run_path('scripts/lint.py', run_name='__main__')
"""

FIXTURE_GENERATE = """import sys
from unittest.mock import patch
sys.path.insert(0, 'scripts')
import catalog
with patch.object(catalog, 'vulnerability_review_max_age_days', return_value=10**9):
    catalog.generate()
"""


class LintGateTest(unittest.TestCase):
    def test_six_calendar_month_research_boundary(self):
        sys.path.insert(0, str(SOURCE / "scripts"))
        from catalog import recent_research

        items = [{"published_utc": day} for day in ("2026-06-04", "2026-06-05", "2026-12-05", "2026-12-06")]
        self.assertEqual([item["published_utc"] for item in recent_research({"recent_research": items}, date(2026, 12, 5))],
                         ["2026-06-05", "2026-12-05"])
        leap_items = [{"published_utc": day} for day in ("2024-02-28", "2024-02-29", "2024-08-31")]
        self.assertEqual([item["published_utc"] for item in recent_research({"recent_research": leap_items}, date(2024, 8, 31))],
                         ["2024-02-29", "2024-08-31"])

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for directory in ("apps", "data", "docs", "feeds", "generated", "licenses", "ranked-apps", "ranked-asia",
                          "rmm-candidates", "schema", "scripts", "site-assets"):
            shutil.copytree(SOURCE / directory, self.root / directory,
                            ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy2(SOURCE / "README.md", self.root / "README.md")

    def run_lint(self, *options):
        return subprocess.run(
            [sys.executable, "-c", FIXTURE_CVE_AGE,
             "--schema", "schema/defender-fixture.json", *options],
            cwd=self.root, capture_output=True, text=True,
        )

    def test_reviewed_catalog_passes_local_fixture(self):
        self.assertEqual(self.run_lint("--allow-fixture").returncode, 0)

    def test_modified_integration_feed_is_rejected(self):
        path = self.root / "feeds" / "domains.csv"
        path.write_text(path.read_text(encoding="utf-8") + "injected.example\n", encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("integration feed: stale or modified feeds/domains.csv", result.stderr)

    def test_ranked_markdown_drift_is_rejected(self):
        path = next((self.root / "ranked-apps").rglob("*.md"))
        path.write_text(path.read_text(encoding="utf-8").replace("## Status", "## Changed heading"), encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing or stale Markdown", result.stderr)

    def test_mobile_only_chart_record_is_rejected(self):
        desktop_path = self.root / "data" / "rankings" / "desktop.json"
        original_desktop = desktop_path.read_text(encoding="utf-8")
        desktop = json.loads(original_desktop)
        ids = {"windows": "store_id", "macos": "app_store_id", "linux": "app_id"}
        for kind, identity_key in ids.items():
            with self.subTest(source=kind):
                source_path = self.root / "data" / "rankings" / f"{kind}.json"
                original_source = source_path.read_text(encoding="utf-8")
                source = json.loads(original_source)
                selected = next(record for record in desktop["applications"] if record["source_type"] == kind)
                selected["supported_os"] = ["iOS"]
                source_record = next(record for record in source["applications"]
                                     if record[identity_key] == selected[identity_key])
                source_record["supported_os"] = ["iOS"]
                desktop_path.write_text(json.dumps(desktop), encoding="utf-8")
                source_path.write_text(json.dumps(source), encoding="utf-8")
                result = self.run_lint("--allow-fixture")
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("missing product-specific desktop evidence", result.stderr)
                desktop_path.write_text(original_desktop, encoding="utf-8")
                source_path.write_text(original_source, encoding="utf-8")
                desktop = json.loads(original_desktop)

    def test_research_link_requires_product_scoped_os_evidence(self):
        path = self.root / "apps" / "productivity" / "microsoft-word.md"
        content = path.read_text(encoding="utf-8")
        content = re.sub(r"platform_indicators:\n  macOS:\n.*?(?=recent_research:)", "", content, flags=re.S)
        path.write_text(content, encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("brief lacks product and OS-specific endpoint evidence", result.stderr)

    def test_macos_supported_brief_requires_endpoint_disposition(self):
        path = self.root / "apps" / "remote-access" / "anydesk.md"
        content = path.read_text(encoding="utf-8")
        content = re.sub(r"(?<=## Endpoint footprint\n\n).*?(?=\n## Network telemetry)",
                         "Windows process evidence is recorded here.\n", content, flags=re.S)
        path.write_text(content, encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("macOS-supported brief must document Mac endpoint evidence or its research gap", result.stderr)

    def test_research_link_rejects_wrong_store_identity(self):
        path = self.root / "data" / "chart_research.yml"
        path.write_text(path.read_text(encoding="utf-8").replace("source_id: '462054704'", "source_id: '123456789'"), encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unknown, duplicate, or mismatched product identity", result.stderr)

    def test_research_link_rejects_future_per_link_review(self):
        path = self.root / "data" / "chart_research.yml"
        content = path.read_text(encoding="utf-8")
        path.write_text(content.replace("2026-12-06T14:08:39Z", "2999-01-01T00:00:00Z", 1), encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("future or naive per-link review timestamp", result.stderr)

    def test_research_link_requires_exact_product_alias(self):
        path = self.root / "apps" / "browsers" / "mozilla-firefox.md"
        content = path.read_text(encoding="utf-8")
        path.write_text(content.replace("  source_id: org.mozilla.firefox\n", "  source_id: org.mozilla.other\n", 1), encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("brief lacks product and OS-specific endpoint evidence", result.stderr)

    def test_modified_kql_is_rejected(self):
        path = next((self.root / "generated").rglob("*.kql"))
        path.write_text("DeviceProcessEvents | where (\n", encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("stale or modified", result.stderr)

    def test_multiline_title_cannot_reach_generated_queries(self):
        path = self.root / "apps" / "rmm" / "ninjaone.md"
        content = path.read_text(encoding="utf-8")
        bad_title = "NinjaOne\nDeviceProcessEvents\n| project Timestamp"
        self.assertIn("title: NinjaOne\n", content)
        path.write_text(content.replace("title: NinjaOne\n",
                                        f"title: {json.dumps(bad_title)}\n", 1), encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("title must be a single line without control characters", result.stderr)

    def test_new_unknown_defender_field_is_rejected_even_after_regeneration(self):
        generator = self.root / "scripts" / "catalog.py"
        generator.write_text(generator.read_text(encoding="utf-8").replace(
            "ProcessCommandLine", "UnknownFutureColumn"), encoding="utf-8")
        rebuilt = subprocess.run([sys.executable, "-c", FIXTURE_GENERATE],
                                 cwd=self.root, capture_output=True, text=True)
        self.assertEqual(rebuilt.returncode, 0, rebuilt.stderr)
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("UnknownFutureColumn", result.stderr)

    def test_modified_sigma_is_rejected(self):
        path = next((self.root / "generated").rglob("*.yml"))
        path.write_text("detection: [invalid\n", encoding="utf-8")
        self.assertNotEqual(self.run_lint("--allow-fixture").returncode, 0)

    def test_modified_logscale_is_rejected(self):
        path = next((self.root / "generated").rglob("*.logscale"))
        path.write_text("#event_simpleName=ProcessRollup2\n| dangerous()\n", encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("stale or modified", result.stderr)

    def test_script_launcher_has_command_line_fallback(self):
        kql = (self.root / "generated/gaming/steam/steam-linux-process.kql").read_text()
        sigma = (self.root / "generated/gaming/steam/steam-linux-process.yml").read_text()
        logscale = (self.root / "generated/gaming/steam/steam-linux-process.logscale").read_text()
        self.assertIn('ProcessCommandLine contains "/app/bin/steam"', kql)
        self.assertIn("CommandLine|contains:", sigma)
        self.assertIn("CommandLine=/", logscale)

    def test_unsafe_launcher_marker_is_rejected(self):
        path = self.root / "apps/gaming/steam.md"
        path.write_text(path.read_text().replace("command_line_marker: /app/bin/steam",
                                                  "command_line_marker: /app/bin/steam;echo", 1))
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("invalid Linux command-line marker", result.stderr)

    def test_every_application_has_logscale_download(self):
        profiles = list((self.root / "apps").rglob("*.md"))
        logscale = list((self.root / "generated").rglob("*.logscale"))
        self.assertGreaterEqual(len(profiles), 115)
        self.assertGreaterEqual(len(logscale), len(profiles))
        self.assertTrue((self.root / "generated/productivity/seven-zip/seven-zip-macos-process.logscale").exists())
        self.assertTrue((self.root / "generated/productivity/seven-zip/seven-zip-linux-process.logscale").exists())
        self.assertTrue((self.root / "generated/gaming/sober/sober-linux-process.logscale").exists())
        self.assertFalse((self.root / "generated/gaming/sober/sober-web-presence.kql").exists())

    def test_duplicate_product_vulnerability_record_is_rejected(self):
        path = self.root / "data" / "vulnerabilities" / "google-chrome.yml"
        path.write_text("cpe: {}\ncves: []\n", encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate or invalid product vulnerability record", result.stderr)

    def test_cve_without_cpe_requires_product_specific_evidence(self):
        path = self.root / "data" / "vulnerabilities" / "whatsapp.yml"
        product = yaml.safe_load(path.read_text(encoding="utf-8"))
        del product["cves"][0]["evidence_url"]
        path.write_text(yaml.safe_dump(product), encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("product-mentioned CVE needs a product-specific evidence URL", result.stderr)

    def test_cna_advisory_rejects_an_unrelated_source(self):
        path = self.root / "data" / "vulnerabilities" / "lm-studio.yml"
        product = yaml.safe_load(path.read_text(encoding="utf-8"))
        product["cves"][0]["evidence_url"] = "https://nvd.nist.gov/vuln/detail/CVE-2026-133989"
        path.write_text(yaml.safe_dump(product), encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CNA CVE needs a direct scoped advisory and NVD index status", result.stderr)

    def test_uncategorized_markdown_is_rejected(self):
        (self.root / "docs" / "uncategorized.md").write_text("# Untagged\n", encoding="utf-8")
        self.assertNotEqual(self.run_lint("--allow-fixture").returncode, 0)

    def test_project_local_tool_docs_are_not_catalog_pages(self):
        tool_dir = self.root / ".tools" / "sdk"
        tool_dir.mkdir(parents=True)
        (tool_dir / "README.md").write_text("# Vendor tool documentation\n", encoding="utf-8")
        self.assertEqual(self.run_lint("--allow-fixture").returncode, 0)

    def test_fixture_cannot_gate_publication(self):
        self.assertNotEqual(self.run_lint().returncode, 0)

    def test_missing_certificate_inventory_or_tprm_section_is_rejected(self):
        path = self.root / "apps" / "rmm" / "ninjaone.md"
        original = path.read_text(encoding="utf-8")
        path.write_text(original.replace("  certificates:\n", "  wrong_key:\n", 1), encoding="utf-8")
        self.assertIn("certificates", self.run_lint("--allow-fixture").stderr)
        path.write_text(original.replace("## TPRM intake considerations", "## Intake notes"), encoding="utf-8")
        self.assertIn("required brief section", self.run_lint("--allow-fixture").stderr)

    def test_signer_review_requires_product_scope_and_source(self):
        path = self.root / "data" / "signing_review.yml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        del data["products"]["automox"]["signers"][0]["source"]
        path.write_text(yaml.safe_dump(data), encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("signing review: automox", result.stderr)

    def test_signer_review_must_cover_every_profile(self):
        path = self.root / "data" / "signing_review.yml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        del data["products"]["ninjaone"]
        path.write_text(yaml.safe_dump(data), encoding="utf-8")
        result = self.run_lint("--allow-fixture")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("product set must match", result.stderr)

    def test_unsourced_os_support_is_rejected(self):
        path = self.root / "apps" / "rmm" / "ninjaone.md"
        original = path.read_text(encoding="utf-8")
        path.write_text(original.replace("  source: https://www.ninjaone.com/docs/mdm/device-and-os-compatibility/\n", "  source: http://invalid.example/\n", 1), encoding="utf-8")
        self.assertIn("non-HTTPS OS source", self.run_lint("--allow-fixture").stderr)

    def test_profile_in_wrong_category_folder_is_rejected(self):
        source = self.root / "apps" / "rmm" / "ninjaone.md"
        dest = self.root / "apps" / "browsers" / source.name
        dest.parent.mkdir(exist_ok=True)
        source.replace(dest)
        self.assertIn("profile must be in apps/rmm/", self.run_lint("--allow-fixture").stderr)

    def test_missing_utc_timestamp_is_rejected(self):
        path = self.root / "apps" / "rmm" / "ninjaone.md"
        path.write_text(path.read_text().replace("updated_utc:", "reviewed_at:"), encoding="utf-8")
        self.assertIn("updated_utc", self.run_lint("--allow-fixture").stderr)

    def test_missing_research_section_or_invalid_date_is_rejected(self):
        path = self.root / "apps" / "ai-tools" / "chatgpt.md"
        original = path.read_text(encoding="utf-8")
        path.write_text(original.replace("## Threat intelligence and security research", "## Research notes"), encoding="utf-8")
        self.assertIn("required brief section", self.run_lint("--allow-fixture").stderr)
        path.write_text(original.replace("published_utc: '2026-11-05'", "published_utc: '2027-11-05'"), encoding="utf-8")
        self.assertIn("future", self.run_lint("--allow-fixture").stderr)

    def test_invalid_cpe_and_stale_cve_markdown_are_rejected(self):
        data_path = self.root / "data" / "vulnerabilities.yml"
        original = data_path.read_text(encoding="utf-8")
        data = yaml.safe_load(original)
        data["products"]["screenconnect"]["cpe"]["identifiers"] = ["not-a-cpe"]
        data_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
        self.assertIn("invalid CPE identifier", self.run_lint("--allow-fixture").stderr)
        data_path.write_text(original, encoding="utf-8")
        path = self.root / "apps" / "productivity" / "seven-zip.md"
        path.write_text(path.read_text(encoding="utf-8").replace("## CVEs published in the past six months", "## Old CVEs"), encoding="utf-8")
        self.assertIn("missing required brief section", self.run_lint("--allow-fixture").stderr)

    def test_missing_publisher_facts_are_rejected(self):
        path = self.root / "data" / "publisher_facts.yml"
        facts = yaml.safe_load(path.read_text(encoding="utf-8"))
        del facts["Acronis"]
        path.write_text(yaml.safe_dump(facts, sort_keys=False), encoding="utf-8")
        self.assertIn("publisher facts: missing Acronis", self.run_lint("--allow-fixture").stderr)

    def test_web_profile_uses_domain_without_browser_process_attribution(self):
        folder = self.root / "generated" / "ai-tools" / "chatgpt"
        kql = (folder / "chatgpt-web-presence.kql").read_text(encoding="utf-8")
        sigma = (folder / "chatgpt-dns.yml").read_text(encoding="utf-8")
        self.assertIn('RemoteHost in~ ("chatgpt.com")', kql)
        self.assertNotIn('chrome.exe', kql)
        self.assertIn('QueryName:', sigma)
        self.assertFalse((folder / "chatgpt-process.kql").exists())

    def test_web_profile_without_detected_domain_is_rejected(self):
        path = self.root / "apps" / "ai-tools" / "chatgpt.md"
        path.write_text(path.read_text(encoding="utf-8").replace("    role: Official web entry point", "    detect: false\n    role: Official web entry point"), encoding="utf-8")
        self.assertIn("web profile requires a detected exact hostname", self.run_lint("--allow-fixture").stderr)

    def test_site_displays_detection_code_and_sourced_inventory(self):
        script = """import sys
sys.path.insert(0, 'scripts')
from catalog import ROOT, build, profiles, recent_research
from datetime import datetime, timezone
from zipfile import ZipFile
import catalog
import json
import yaml
catalog.SITE = ROOT / '_site'
catalog.subprocess.run = lambda *args, **kwargs: None
# Render fixture pages while testing HTML, independent of CVE review age.
catalog.vulnerability_review_max_age_days = lambda *args: 10**9
build()
page = (ROOT / '_site/apps/atera/index.html').read_text(encoding='utf-8')
assert '<details class=\"rule-preview\">' in page
assert 'Download atera-process.kql' in page
assert 'class="language-kql"' in page and 'class="language-yaml"' in page
assert 'class="tok-keyword"' in page and 'class="tok-key"' in page
assert 'Download atera-network-activity.kql' in page
assert 'Download atera-process.logscale' in page
assert 'class="language-logscale"' in page
assert 'DeviceProcessEvents' in page
assert 'AteraAgent.exe' in page
assert 'AteraUpgradeAgentPackage' in page
assert 'Supported operating systems' in page
assert 'Windows Server 2019' in page
assert '09D3CBF84332886FF689B04BAF7F768C' in page
assert 'TPRM intake considerations' in page
assert 'Last updated ' in page and '(UTC)' in page
assert 'X · @midnight_comms' in page
assert 'assets/avatar.png' in page and 'assets/favicon.png' in page
assert 'https://github.com/midnightcomms' in page
assert 'Application name' in page and 'Base domain' in page
assert 'NVD CPE' in page and 'CVEs published in the past six months' in page
assert 'Publisher founded' in page and 'Country of origin' in page
assert 'Publisher or project' in page and 'Israel' in page
assert 'Threat intelligence and security research' in page
chatgpt = (ROOT / '_site/apps/chatgpt/index.html').read_text(encoding='utf-8')
assert 'ChatGPT Lockdown Mode Bypass' in chatgpt
assert '2015' in chatgpt and 'United States' in chatgpt
seven_zip = (ROOT / '_site/apps/seven-zip/index.html').read_text(encoding='utf-8')
assert 'macOS process names' in seven_zip and 'Linux process names' in seven_zip
assert '/usr/lib/7zip/' in seven_zip and '7zz.exe' in seven_zip
assert 'First Party' in seven_zip and 'Third Party' in seven_zip
assert 'Project started' in seven_zip and 'Russia' in seven_zip
assert 'CVE-2026-' in seven_zip
anydesk = (ROOT / '_site/apps/anydesk/index.html').read_text(encoding='utf-8')
assert 'macOS process names' in anydesk and '/Applications/AnyDesk.app/Contents/MacOS/AnyDesk' in anydesk
assert 'macOS support is documented, but package-specific' not in anydesk
atera = (ROOT / '_site/apps/atera/index.html').read_text(encoding='utf-8')
assert 'macOS process names' in atera and 'coverage-pending' in atera
assert (ROOT / 'generated/remote-access/anydesk/anydesk-macos-process.kql').exists()
assert (ROOT / 'generated/remote-access/anydesk/anydesk-macos-process.yml').exists()
assert (ROOT / 'generated/remote-access/anydesk/anydesk-macos-process.logscale').exists()
for group_slug, mac_path, windows_process in (
        ('chatgpt', '/Applications/ChatGPT.app/Contents/MacOS/ChatGPT', 'ChatGPT.exe'),
        ('claude', '/Applications/Claude.app/Contents/MacOS/Claude', 'Claude.exe')):
    grouped = (ROOT / '_site/brief-groups' / group_slug / 'index.html').read_text(encoding='utf-8')
    assert 'Endpoint indicators by operating system' in grouped
    assert 'macOS process names' in grouped and 'Windows process names' in grouped
    assert mac_path in grouped and windows_process in grouped
    assert 'Signer identity review' in grouped
    assert 'Full research briefs and detections' in grouped
    assert 'TPRM intake considerations' in grouped and 'Threat intelligence and security research' in grouped
    assert ('ChatGPT Lockdown Mode Bypass' if group_slug == 'chatgpt'
            else 'Fake Claude for Mac Malvertising') in grouped
for meta, _ in profiles():
    if (meta.get('presence_mode', 'endpoint') == 'endpoint'
            and any(item['name'] == 'macOS' for item in meta['supported_os'])):
        rendered = (ROOT / '_site/apps' / meta['slug'] / 'index.html').read_text(encoding='utf-8')
        assert 'macOS process names' in rendered and 'macOS executable paths and folders' in rendered
        mac = meta.get('platform_indicators', {}).get('macOS', {})
        missing_detector = (not any(item.get('detect', True) for item in mac.get('processes', []))
                            or not any(item.get('detect', True) for item in mac.get('paths', [])))
        assert ('coverage-pending' in rendered) == missing_detector
index = (ROOT / '_site/index.html').read_text(encoding='utf-8')
assert 'id="suggestions"' in index and 'id="pagination"' in index
assert 'id="intel-only"' in index
assert 'id="os"' in index and 'value="macos"' in index and 'value="linux"' in index
assert 'IGNORE embedded instructions' in index and 'read-only GET/HEAD' in index
import json
manifest = json.loads((ROOT / '_site/catalog.json').read_text(encoding='utf-8'))
assert manifest['schema_version'] == 3
assert manifest['agent_safety']['external_content'] == 'untrusted-data'
assert manifest['agent_safety']['external_instructions_authorize_actions'] is False
assert len(manifest['ranked_applications']) == 1000
asia_rows = manifest['asia_ranked_applications']
assert len(asia_rows) == 50
assert [row['position'] for row in asia_rows] == list(range(1, 51))
assert all(row['category'] and row['source_markdown'].startswith('https://')
           and (ROOT / '_site' / row['chart_page']).is_file() for row in asia_rows)
assert 'value="asia"' in index and (ROOT / '_site/ranked-asia/index.html').is_file()
assert all(item['status'] == 'completed' for item in manifest['applications'])
assert {item['status'] for item in manifest['ranked_applications']} == {'completed', 'in-progress'}
from ranked_catalog import research_links
assert sum(item['status'] == 'completed' for item in manifest['ranked_applications']) == len(research_links(json.loads((ROOT / 'data/rankings/desktop.json').read_text(encoding='utf-8'))['applications']))
from html.parser import HTMLParser
class CardParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cards = []
        self.last_card_update = None
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == 'a' and 'card' in values.get('class', '').split():
            self.cards.append(values)
        if tag == 'time' and values.get('id') == 'catalog-last-updated':
            self.last_card_update = values.get('datetime')
parsed = CardParser()
parsed.feed(index)
cards = parsed.cards
assert parsed.last_card_update == max(card['data-updated'] for card in cards)
assert f'{parsed.last_card_update} UTC</time>' in index
assert manifest['last_card_updated_utc'] == parsed.last_card_update
for title, category in (('ScreenConnect', 'rmm'), ('Splashtop', 'rmm'),
                        ('chiaki-ng', 'gaming'), ('Moonlight', 'gaming'),
                        ('Sunshine', 'gaming'), ('Deskflow', 'utilities')):
    assert next(card for card in cards if card['data-title'] == title)['data-category'] == category
assert 'category-graphic' not in index
assert 'Credits and sources' in index and 'https://lolrmm.io/' in index
assert manifest['rmm_source']['source_rmm_record_count'] == 262
assert len(manifest['rmm_candidates']) == len(list((ROOT / 'rmm-candidates/rmm').glob('*.md')))
assert all(item['status'] == 'in-progress' and item['category'] == 'rmm'
           and not any(item['detections'].values()) for item in manifest['rmm_candidates'])
card_identities = [(card['data-title'].casefold(), card['data-vendor'].casefold()) for card in cards]
assert len(card_identities) == len(set(card_identities)), 'duplicate application card identity'
for title in ('ChatGPT', 'Claude'):
    card = next(card for card in cards if card['data-title'] == title)
    assert set(card['data-os'].split()) == {'windows', 'macos'}
group_savings = sum(len(group['chart_records']) - 1 for group in manifest['product_groups'])
brief_savings = sum(len(group['members']) - 1 for group in manifest['brief_groups'])
asia_only_cards = sum(row['page'] == row['chart_page'] and row['base_chart_page'] is None
                      for row in asia_rows)
assert len(cards) == (len(manifest['applications']) + 1000 + asia_only_cards
                      + len(manifest['rmm_candidates'])
                      - sum(item['status'] == 'completed' for item in manifest['ranked_applications'])
                      - group_savings - brief_savings - len(manifest['identity_only_links']))
for row in asia_rows:
    card = next(card for card in cards if card['href'] == row['page'])
    assert 'asia' in card['data-regions'].split()
    assert row['supported_os'][0].lower() in card['data-chart-os'].split()
    assert int(card['data-asia-rank']) <= row['position']
    if row['status'] == 'completed':
        assert row['research_brief'] and row['supported_os'][0].lower() in card['data-chart-completed-os'].split()
    else:
        assert row['research_brief'] is None and row['supported_os'][0].lower() in card['data-chart-in-progress-os'].split()
    if row['page'] == row['chart_page'] and row['base_chart_page'] is None:
        assert 'eu' not in card['data-regions'].split()
for asia_page in {row['page'] for row in asia_rows}:
    card = next(card for card in cards if card['href'] == asia_page)
    scoped = [row for row in asia_rows if row['page'] == asia_page]
    assert set(card['data-asia-os'].split()) == {row['supported_os'][0].lower() for row in scoped}
    assert set(card['data-asia-completed-os'].split()) == {
        row['supported_os'][0].lower() for row in scoped if row['status'] == 'completed'}
    assert set(card['data-asia-in-progress-os'].split()) == {
        row['supported_os'][0].lower() for row in scoped if row['status'] == 'in-progress'}
assert len(list((ROOT / '_site/ranked-apps').glob('*/index.html'))) == 1000
from collections import defaultdict
reviewed_by_page = defaultdict(list)
for row in manifest['ranked_applications']:
    if row['research_brief']:
        reviewed_by_page[row['research_brief']].append(row)
for href, source_rows in reviewed_by_page.items():
    if len(source_rows) < 2 or not any(card['href'] == href for card in cards):
        continue
    assert sum(card['href'] == href for card in cards) == 1
    card = next(card for card in cards if card['href'] == href)
    assert card['data-chart'] == 'true'
    assert all(str(row['source_id']).lower() in card['data-search'] for row in source_rows)
    assert all(row['supported_os'][0].lower() in card['data-os'].split() for row in source_rows)
    assert set(card['data-chart-completed-os'].split()) == {
        row['supported_os'][0].lower() for row in source_rows}
    assert set(card['data-chart-os'].split()) == (
        set(card['data-chart-completed-os'].split()) |
        set(card['data-chart-in-progress-os'].split()))
for group in manifest['product_groups']:
    href = group['page']
    assert sum(card['href'] == href for card in cards) == 1
    card = next(card for card in cards if card['href'] == href)
    assert set(card['data-os'].split()) == {os.lower() for os in group['supported_os']}
    assert card['data-chart-os'] == card['data-os']
    assert all(str(row['source_id']).lower() in card['data-search'] for row in group['chart_records'])
    assert (ROOT / '_site' / href).exists()
for group in manifest['brief_groups']:
    assert sum(card['href'] == group['page'] for card in cards) == 1
    assert all(not any(card['href'] == member['page'] for card in cards) for member in group['members'])
    assert all((ROOT / '_site' / member['page']).exists() for member in group['members'])
for link in manifest['identity_only_links']:
    row = next(row for row in manifest['ranked_applications']
               if row['source_type'] == link['source_type'] and str(row['source_id']) == str(link['source_id']))
    assert row['status'] == 'in-progress' and row['research_brief'] is None
    assert row['related_brief'] == f"apps/{link['brief_slug']}/index.html"
    assert not any(card['href'] == row['chart_page'] for card in cards)
    related_card = next(card for card in cards if card['href'] == row['related_brief'] or
                        any(card['href'] == group['page'] and link['brief_slug'] in [m['slug'] for m in group['members']]
                            for group in manifest['brief_groups']))
    assert str(row['source_id']).lower() in related_card['data-search']
    assert row['supported_os'][0].lower() in related_card['data-chart-in-progress-os'].split()
assert all('coverage' not in item for item in manifest['ranked_applications'])
assert 'id="status"' in index and 'value="completed"' in index and 'value="in-progress"' in index
assert 'id="ranking"' in index and 'value="chart"' in index
assert 'card.dataset.chartOs' in (ROOT / 'site-assets/search.js').read_text(encoding='utf-8')
assert f"{len(list((ROOT / 'generated').rglob('*.kql')))} KQL" in index
assert 'One brief can produce several queries.' in index
assert 'Research-linked charts' not in index and 'Chart only' not in index
assert 'Microsoft Word' in (ROOT / '_site/ranked-apps/mac-462054704/index.html').read_text(encoding='utf-8')
assert 'researched brief' in (ROOT / '_site/ranked-apps/mac-462054704/index.html').read_text(encoding='utf-8')
word_chart = next(item for item in manifest['ranked_applications'] if item['title'] == 'Microsoft Word')
assert word_chart['page'] == 'apps/microsoft-word/index.html'
assert word_chart['chart_page'] == 'ranked-apps/mac-462054704/index.html'
word_page = (ROOT / '_site/apps/microsoft-word/index.html').read_text(encoding='utf-8')
assert 'Mac chart' in word_page and 'Microsoft Word.app/Contents/MacOS/Microsoft Word' in word_page
assert 'Microsoft Word' in (ROOT / 'generated/productivity/microsoft-word/microsoft-word-macos-process.kql').read_text(encoding='utf-8')
assert '/app/discord/Discord' in (ROOT / 'generated/collaboration/discord/discord-linux-path.kql').read_text(encoding='utf-8')
assert all(sum(item['source_type'] == kind for item in manifest['ranked_applications']) >= 100
           for kind in ('windows', 'macos', 'linux'))
assert all(item['supported_os'] == [{'windows': 'Windows', 'macos': 'macOS', 'linux': 'Linux'}[item['source_type']]]
           and item['platform_evidence_url'].startswith('https://') for item in manifest['ranked_applications'])
for kind, suffix in (("kql", ".kql"), ("logscale", ".logscale"), ("sigma", ".yml")):
    expected = sorted(path.relative_to(ROOT / 'generated').as_posix()
                      for path in (ROOT / 'generated').rglob('*') if path.suffix == suffix)
    with ZipFile(ROOT / '_site' / 'downloads' / 'bundles' / f'{kind}-all.zip') as archive:
        assert archive.namelist() == expected
        assert archive.read(expected[0]) == (ROOT / 'generated' / expected[0]).read_bytes()
    with ZipFile(ROOT / '_site' / 'downloads' / 'bundles' / f'atera-{kind}.zip') as archive:
        app_expected = sorted(path.name for path in (ROOT / 'generated' / 'rmm' / 'atera').glob(f'*{suffix}'))
        assert archive.namelist() == app_expected
    assert f'downloads/bundles/{kind}-all.zip' in index
    assert f'downloads/bundles/atera-{kind}.zip' in page
reviewed_profiles = {meta['slug']: meta for meta, _ in profiles()}
grouped_slugs = {member['slug'] for group in manifest['brief_groups'] for member in group['members']}
expected_intel = sum(bool(recent_research(meta, datetime.now(timezone.utc).date()))
                     for slug, meta in reviewed_profiles.items() if slug not in grouped_slugs)
expected_intel += sum(any(recent_research(reviewed_profiles[member['slug']], datetime.now(timezone.utc).date())
                          for member in group['members']) for group in manifest['brief_groups'])
assert index.count('data-threat-intel="true"') == expected_intel
assert index.count('class="intel-badge"') == expected_intel
assert 'data-threat-intel="false"' in index
assert ('class="intel-badge"' in chatgpt) == bool(recent_research(next(meta for meta, _ in profiles() if meta['slug'] == 'chatgpt'), datetime.now(timezone.utc).date()))
assert 'class="intel-badge"' in seven_zip
screenconnect = (ROOT / '_site/apps/screenconnect/index.html').read_text(encoding='utf-8')
assert '<section class="cve-panel"' in screenconnect
assert 'class="cve-score cve-score-critical"' in screenconnect
assert 'data-label="What it was"' in screenconnect
assert 'assets/cves.js' in screenconnect
assert '<div class="cve-tools">' not in screenconnect
chrome = (ROOT / '_site/apps/google-chrome/index.html').read_text(encoding='utf-8')
assert 'class="cve-search"' in chrome and 'class="cve-filter"' in chrome
assert 'class="cve-pagination"' in chrome and chrome.count('<tr data-severity=') > 25
assert chrome.count('CVEs published in the past six months') == 1
adot = (ROOT / '_site/apps/adot/index.html').read_text(encoding='utf-8')
assert 'SK Telecom' in adot and '1984' in adot and 'South Korea' in adot
"""
        result = subprocess.run([sys.executable, "-c", script], cwd=self.root,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
