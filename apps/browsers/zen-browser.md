---
title: Zen
slug: zen-browser
category: browsers
summary: Firefox-based browser with vertical tabs, spaces, profiles, and extensions.
vendor: Zen Team
website: https://zen-browser.app/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:09Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://zen-browser.app/download/
  source_party: first-party
- name: macOS
  scope: Official desktop build; version-scoped Mac image evidence is listed below.
  source: https://zen-browser.app/download/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/app.zen_browser.zen
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: zen
      role: Reviewed Flathub launch process
      source: https://github.com/zen-browser/flatpak/blob/main/launch-script.sh
      source_party: third-party
    paths:
    - value: /app/zen/zen
      role: Reviewed Flathub launch executable image
      source: https://github.com/zen-browser/flatpak/blob/main/launch-script.sh
      source_party: third-party
    - value: ~/.var/app/app.zen_browser.zen/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: zen
      role: Zen Browser Mac native process reported for version 1.20.1b
      source: https://github.com/zen-browser/desktop/issues/13930
      source_party: third-party
    paths:
    - value: /Applications/Zen.app/Contents/MacOS/zen
      role: Homebrew-installed Zen Mac executable observed in project issue
      source: https://github.com/zen-browser/desktop/issues/13930
      source_party: third-party
    - value: /Applications/Zen Browser.app/Contents/MacOS/zen
      role: Alternate older Zen Browser bundle name observed in project issue; context only
      source: https://github.com/zen-browser/desktop/issues/11201
      source_party: third-party
      detect: false
recent_research:
- title: 'Zen Browser release notes: security fixes in 1.24.3b'
  url: https://zen-browser.app/release-notes/1.24.3b
  published_utc: '2026-11-17'
  scope_note: The project lists security fixes; verify the installed Flatpak revision and affected
    Firefox engine version.
---

# Zen

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Zen). No exact current NVD CPE was returned for the reviewed Zen product search; similar names and dependencies are excluded.

## Application brief

Zen packages a Firefox-derived browser with spaces, vertical tabs, profiles, web-extension support, and browser update mechanisms. The reviewed Flatpak starts a shell launcher that execs /app/zen/zen with the package name; the native browser process is the detection target. Firefox engine fixes and Zen release cadence both matter for patch assessment. [Official product](https://zen-browser.app/) (First party); [exact Flathub listing](https://flathub.org/apps/app.zen_browser.zen) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://zen-browser.app/download/) (first-party).
- **macOS:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://zen-browser.app/download/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/app.zen_browser.zen) (third-party).

## Endpoint footprint

The project [publishes macOS builds](https://zen-browser.app/download/) (first-party). A [Zen Browser issue for version 1.20.1b](https://github.com/zen-browser/desktop/issues/13930) confirms the Homebrew-installed `/Applications/Zen.app/Contents/MacOS/zen` image; another [Mac issue](https://github.com/zen-browser/desktop/issues/11201) reports `/Applications/Zen Browser.app/Contents/MacOS/zen` for a differently named bundle (third-party; reviewed 2026-12-06T21:22:09Z). The latter path is context only because bundle naming varies by release and channel. Check actual bundle ID and installed path when a `zen` process appears.

The reviewed [Flatpak manifest](https://github.com/flathub/app.zen_browser.zen/blob/master/app.zen_browser.zen.yml) declares `launch-script.sh` as its launch command. The Linux process inventory includes `zen`, with executable path `/app/zen/zen`. The Flatpak per-app data and configuration root is `~/.var/app/app.zen_browser.zen/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Browser network events primarily reflect user destinations, extensions, sync, and update checks. Do not infer Zen infrastructure from arbitrary web destinations; tie traffic to /app/zen/zen and the Flatpak application ID.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Zen Team** [on the package listing](https://flathub.org/apps/app.zen_browser.zen) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The public Zen Browser desktop repository dates to March 2024. Zen Team is a project identity; incorporation and country of origin were not verified in the reviewed sources. The official site and Flathub listing provide current visual branding. [History source](https://api.github.com/repos/zen-browser/desktop) (Third Party). [Flathub package and icon](https://flathub.org/apps/app.zen_browser.zen) (Third party).

## Analyst notes

The exact reviewed launcher invokes /app/zen/zen; launch-script.sh is a wrapper and should not be used as the sole EDR FileName indicator. NVD reports CVE-2026-57501 with a 0.0 CVSS v3.1 score despite describing privileged file-URL handling; assess its affected versions and behavior independently of that numeric score. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review update lag versus upstream Firefox, extension policy, saved credentials, profile isolation, browser data retention, native messaging, and download controls. Distinguish the Flathub build from upstream installers when assessing version and patch status.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Verified NVD product mentions: at least 2.** These CVEs were published from 2026-06-06 through 2026-12-06 UTC and mention this product explicitly; checked 2026-12-06T19:32:56Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-45150](https://nvd.nist.gov/vuln/detail/CVE-2026-45150) | 2026-07-15 | Zen is a firefox-based browser. Prior to 1.19.13b, Zen Browser did not provide a persistent, clearly visible security notification when a webpage entered fullscreen mode, allowing an attacker-controlled page to hide the real browser UI and origin information, imitate a trusted website UI, and combine with long-domain URL eliding to spoof a trusted origin… | 6.3 (v4.0, MEDIUM) |
| [CVE-2026-57501](https://nvd.nist.gov/vuln/detail/CVE-2026-57501) | 2026-07-09 | Zen is a firefox-based browser. Prior to 1.21.5b, Zen's glance and split-view context-menu actions, Open link in glance and Split link in new tab, load a page-controlled link URL with the System principal instead of the originating page's principal, allowing a malicious web page to place a link to a file URL that can load with System privileges when… | 0.0 (v3.1, NONE) |

## Threat intelligence and security research

- [Zen Browser release notes: security fixes in 1.24.3b](https://zen-browser.app/release-notes/1.24.3b) (2026-11-17 UTC): The project lists security fixes; verify the installed Flatpak revision and affected Firefox engine version.

## Sources

- [Zen Flathub package and icon](https://flathub.org/apps/app.zen_browser.zen) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/app.zen_browser.zen/blob/master/app.zen_browser.zen.yml) (Third party)
- [Product-specific executable mapping](https://github.com/zen-browser/flatpak/blob/main/launch-script.sh) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://zen-browser.app/download/) (First party)
- [Publisher or project history](https://api.github.com/repos/zen-browser/desktop) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Zen) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
