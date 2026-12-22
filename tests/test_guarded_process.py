"""A shared interpreter must never become an unqualified presence rule."""

from __future__ import annotations

import sys
import re
import unittest
from copy import deepcopy
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from catalog import (kql, logscale, posix_image_path_regex, read_markdown, sigma,
                     validate_profile, validate_windows_path_guard, vulnerability_snapshot)
from lint import logscale_errors


class GuardedProcessTests(unittest.TestCase):
    def test_exact_macos_image_path_guard_is_required_in_every_detection_language(self):
        path = Path(__file__).resolve().parents[1] / "apps/endpoint-security/eset-endpoint-security.md"
        profile, _ = read_markdown(path)
        snapshot = vulnerability_snapshot()
        product = snapshot["products"][profile["slug"]]
        profile["cpe"] = product["cpe"]
        profile["cve_snapshot"] = {
            "checked_utc": product.get("checked_utc", snapshot["checked_utc"]),
            "window_start_utc": product.get("window_start_utc", snapshot["window_start_utc"]),
            "source": snapshot["source"], "cves": product["cves"],
            "cve_basis": product.get("cve_basis", "cpe"),
        }
        profile["signing_review"] = {"status": "not-established"}
        # This regression checks the image guard, independent of an unrelated
        # CVE snapshot's age. Publication still uses the strict default.
        validate_profile(path, profile, allow_stale_cve=True)

        expected = "/Applications/ESET Endpoint Security.app/Contents/MacOS/odscan"
        query = kql(profile)["eset-endpoint-security-macos-process.kql"]
        self.assertIn(f'FileName =~ "odscan" and FolderPath =~ "{expected}"', query)
        self.assertNotIn('FileName in~ ("odscan")', query)

        rule = yaml.safe_load(sigma(profile)["eset-endpoint-security-macos-process.yml"])
        self.assertEqual(rule["detection"]["condition"], "selection_guarded_1")
        self.assertEqual(rule["detection"]["selection_guarded_1"], {"Image": expected})

        log_query = logscale(profile)["eset-endpoint-security-macos-process.logscale"]
        self.assertIn(posix_image_path_regex(expected), log_query)
        self.assertEqual(logscale_errors("eset-endpoint-security-macos-process.logscale", log_query), [])
        self.assertRegex(expected, posix_image_path_regex(expected))
        self.assertNotRegex("/Applications/ESET Cyber Security.app/Contents/MacOS/odscan",
                            posix_image_path_regex(expected))

        invalid = deepcopy(profile)
        invalid["platform_indicators"]["macOS"]["processes"][-1]["image_path_guard"] = (
            "/Applications/ESET Cyber Security.app/Contents/MacOS/odscan")
        with self.assertRaisesRegex(ValueError, "image_path_guard needs an exact listed macOS executable path"):
            validate_profile(path, invalid, allow_stale_cve=True)

    def test_signer_presence_uses_only_endpoint_binary_signers(self):
        profile = {
            "title": "Example Agent", "slug": "example-agent", "category": "endpoint-security",
            "indicators": {
                "binaries": [{"value": "Agent.exe"}], "paths": [], "domains": [], "certificates": [],
            },
            "signing_review": {"status": "signer-observed", "signers": [
                {"name": "Example Code Publisher", "queryable": True},
                {"name": "Mac Team ID ABCDE12345", "queryable": False},
                {"name": "Example Installer Signer", "queryable": False},
            ]},
        }
        query = kql(profile)["example-agent-signer-presence.kql"]
        self.assertIn('Signer in~ ("Example Code Publisher")', query)
        self.assertNotIn("Mac Team ID", query)
        self.assertNotIn("Example Installer Signer", query)
        profile["signing_review"]["signers"][0]["queryable"] = False
        self.assertNotIn("example-agent-signer-presence.kql", kql(profile))

    def test_logscale_macos_bundle_path_matches_child_image_not_similar_bundle(self):
        image = "/Applications/Unzip One.app/Contents/MacOS/UnzipOneHelper"
        bundle = posix_image_path_regex("/Applications/Unzip One.app")
        extension = posix_image_path_regex(
            "/Applications/Unzip One.app/Contents/PlugIns/UnzipOne.appex")
        executable = posix_image_path_regex(image)
        self.assertRegex(image, bundle)
        self.assertNotRegex("/Applications/Unzip One.appx/Contents/MacOS/UnzipOneHelper", bundle)
        self.assertNotRegex("/Applications/Other.app/Contents/MacOS/UnzipOneHelper", bundle)
        self.assertRegex(
            "/Applications/Unzip One.app/Contents/PlugIns/UnzipOne.appex/Contents/MacOS/UnzipOne",
            extension,
        )
        self.assertNotRegex(
            "/Applications/Unzip One.app/Contents/PlugIns/UnzipOne.appex-old/Contents/MacOS/UnzipOne",
            extension,
        )
        self.assertRegex(image, executable)
        self.assertNotRegex(image + "-old", executable)

        profile = {
            "title": "Unzip One", "slug": "unzip-one", "category": "utilities",
            "indicators": {"binaries": [], "paths": [], "domains": []},
            "platform_indicators": {"macOS": {
                "processes": [{"value": "UnzipOneHelper", "source": "https://example.org/process"}],
                "paths": [{"value": "/Applications/Unzip One.app", "source": "https://example.org/path"}],
            }},
        }
        query = logscale(profile)["unzip-one-macos-path.logscale"]
        self.assertIn(bundle, query)
        self.assertEqual(logscale_errors("unzip-one-macos-path.logscale", query), [])
        profile["platform_indicators"]["macOS"]["processes"][0].update({
            "command_line_marker": "/UnzipOneHelper.app/Contents/MacOS/UnzipOneHelper",
            "require_marker": True,
        })
        guarded_query = logscale(profile)["unzip-one-macos-path.logscale"]
        self.assertIn(bundle, guarded_query)

    def test_windows_user_profile_glob_matches_real_install_paths(self):
        profile = {
            "title": "Example Desktop", "slug": "example-desktop", "category": "developer-tools",
            "updated": "2026-12-10", "windows_process_path_guard": True,
            "signing_review": {"status": "not-established"},
            "indicators": {
                "binaries": [{"value": "Desktop.exe", "source": "https://example.org/binary"}],
                "paths": [{"value": r"C:\Users\*\AppData\Local\Example\app-*\Desktop.exe",
                           "source": "https://example.org/path"}],
                "domains": [], "certificates": [],
            },
        }
        real_image = r"C:\Users\Alice\AppData\Local\Example\app-3.6.1\Desktop.exe"
        other_image = r"C:\Users\Alice\AppData\Local\Other\app-3.6.1\Desktop.exe"

        query = kql(profile)["example-desktop-path.kql"]
        self.assertIn('FolderPath startswith "C:\\\\Users\\\\"', query)
        self.assertIn('FolderPath contains "\\\\AppData\\\\Local\\\\Example\\\\app-"', query)
        self.assertIn('FolderPath endswith "\\\\Desktop.exe"', query)
        self.assertNotIn('\\\\*\\\\AppData', query)

        rule = yaml.safe_load(sigma(profile)["example-desktop-path.yml"])
        expression = rule["detection"]["selection_path"]["Image|re"][0]
        self.assertRegex(real_image, expression)
        self.assertNotRegex(other_image, expression)

        logscale_query = logscale(profile)["example-desktop-path.logscale"]
        expression = logscale_query.split("ImageFileName=/^(?:", 1)[1].split(")/i", 1)[0]
        self.assertRegex(real_image, "^" + expression)
        self.assertNotRegex(other_image, "^" + expression)
        self.assertEqual(logscale_errors("example-desktop-path.logscale", logscale_query), [])

    def test_query_generators_reject_multiline_comment_metadata(self):
        profile = {
            "title": "Example App",
            "slug": "example-app",
            "category": "utilities",
            "indicators": {"binaries": [], "paths": [], "domains": []},
        }
        for separator in ("\n", "\r", "\u0085", "\u2028", "\u2029"):
            profile["title"] = f"Example App{separator}DeviceProcessEvents"
            for generator in (kql, logscale):
                with self.subTest(separator=repr(separator), generator=generator.__name__):
                    with self.assertRaisesRegex(ValueError, "Application must be a single line"):
                        generator(profile)

    def test_path_guard_rejects_unreachable_process_branch(self):
        profile = {
            "windows_process_path_guard": True,
            "indicators": {
                "binaries": [{"value": "Agent.exe"}, {"value": "Updater.exe"}],
                "paths": [{"value": r"C:\Program Files\Vendor\Agent.exe"}],
            },
        }
        with self.assertRaisesRegex(ValueError, "Updater.exe has no matching Windows path guard"):
            validate_windows_path_guard(Path("example.md"), profile)
        profile["indicators"]["paths"].append({"value": "C:\\Program Files\\Vendor\\"})
        validate_windows_path_guard(Path("example.md"), profile)

    def test_generic_windows_image_requires_package_path_in_each_language(self):
        profile = {
            "title": "Example App",
            "slug": "guarded-windows",
            "category": "utilities",
            "updated": "2026-12-07",
            "windows_process_path_guard": True,
            "signing_review": {"status": "not-established"},
            "indicators": {
                "binaries": [{"value": "pdf.exe", "source": "https://example.org/process"}],
                "paths": [{"value": r"C:\Program Files\WindowsApps\Example.PDF_", "source": "https://example.org/path"}],
                "domains": [], "certificates": [],
            },
        }
        queries = kql(profile)
        self.assertIn('FolderPath startswith "C:\\\\Program Files\\\\WindowsApps\\\\Example.PDF_"',
                      queries["guarded-windows-process.kql"])
        self.assertIn('FolderPath startswith "C:\\\\Program Files\\\\WindowsApps\\\\Example.PDF_"',
                      queries["guarded-windows-signing.kql"])
        self.assertIn("InitiatingProcessFolderPath startswith",
                      queries["guarded-windows-network-activity.kql"])

        for name in ("guarded-windows-process.yml", "guarded-windows-network-activity.yml"):
            rule = yaml.safe_load(sigma(profile)[name])
            self.assertEqual(rule["detection"]["condition"], "selection_name and selection_path")
            self.assertEqual(rule["detection"]["selection_path"]["Image|startswith"],
                             [r"C:\Program Files\WindowsApps\Example.PDF_"])

        query = logscale(profile)["guarded-windows-process.logscale"]
        self.assertIn("Example\\.PDF_", query)
        self.assertEqual(logscale_errors("guarded-windows-process.logscale", query), [])

    def test_java_requires_the_product_jar_in_every_query_language(self):
        profile = {
            "title": "JDownloader",
            "slug": "guarded-example",
            "category": "download-managers",
            "updated": "2026-12-06",
            "signing_review": {"status": "not-established"},
            "indicators": {"binaries": [], "paths": [], "domains": [], "certificates": []},
            "platform_indicators": {"Linux": {
                "processes": [{"value": "java", "detect": True,
                               "command_line_marker": "/jdownloader/JDownloader.jar",
                               "require_marker": True, "source": "https://example.org/manifest"}],
                "paths": [{"value": "/app/bin/jd-wrapper", "detect": False,
                           "source": "https://example.org/manifest"}],
            }},
        }
        kql_files = kql(profile)
        query = kql_files["guarded-example-linux-process.kql"]
        self.assertIn('FileName =~ "java" and ProcessCommandLine contains "/jdownloader/JDownloader.jar"', query)
        self.assertNotIn("guarded-example-linux-path.kql", kql_files)

        rule = yaml.safe_load(sigma(profile)["guarded-example-linux-process.yml"])
        selection = rule["detection"]["selection_guarded_1"]
        self.assertEqual(rule["detection"]["condition"], "selection_guarded_1")
        self.assertEqual(selection["Image|endswith"], "/java")
        self.assertEqual(selection["CommandLine|contains"], "/jdownloader/JDownloader.jar")

        logscale_files = logscale(profile)
        self.assertIn("and CommandLine=", logscale_files["guarded-example-linux-process.logscale"])
        self.assertNotIn("guarded-example-linux-path.logscale", logscale_files)
        self.assertEqual(logscale_errors("guarded-example-linux-process.logscale",
                                         logscale_files["guarded-example-linux-process.logscale"]), [])


if __name__ == "__main__":
    unittest.main()
