---
title: ZapZap
slug: zapzap
category: collaboration
summary: Unofficial multi-account WhatsApp Web desktop client built with PyQt6 and QtWebEngine.
vendor: Rafael Tosta
website: https://rtosta.com/zapzap/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:25:10Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://github.com/rafatosta/zapzap/releases/tag/7.5.1
  source_party: first-party
- name: macOS
  scope: Official 7.5.1 Intel and ARM DMGs; PyInstaller spec establishes the GUI executable in ZapZap.app.
  source: https://github.com/rafatosta/zapzap/releases/tag/7.5.1
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.rtosta.zapzap
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: ZapZap
      role: Main PyInstaller executable in project macOS bundle
      source: https://github.com/rafatosta/zapzap/blob/main/.github/packaging/macos/ZapZap.spec
      source_party: first-party
    paths:
    - value: /Applications/ZapZap.app/Contents/MacOS/ZapZap
      role: Project-built macOS GUI executable when installed in Applications
      source: https://github.com/rafatosta/zapzap/blob/main/.github/packaging/macos/ZapZap.spec
      source_party: first-party
  Linux:
    processes:
    - value: zapzap
      role: Reviewed Flathub launch process
      source: https://github.com/rafatosta/zapzap/blob/main/pyproject.toml
      source_party: first-party
      command_line_marker: /app/bin/zapzap
    paths:
    - value: /app/bin/zapzap
      role: Reviewed Flathub launch executable image
      source: https://github.com/rafatosta/zapzap/blob/main/pyproject.toml
      source_party: first-party
    - value: ~/.var/app/com.rtosta.zapzap/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# ZapZap

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ZapZap). No exact current NVD CPE was returned for the reviewed ZapZap product search; similar names and dependencies are excluded.

## Application brief

ZapZap embeds web.whatsapp.com in QtWebEngine and adds separate account profiles, desktop notifications, tray integration, downloads, theming and optional custom CSS or JavaScript. The reviewed Linux Flatpak builds the official Python wheel, whose pyproject.toml declares the zapzap console-script entry point. /app/bin/zapzap is a Python launcher; an EDR may record the interpreter as the executable image, so command-line and com.rtosta.zapzap package-ID corroboration matter. Current project release assets include Linux, Windows and macOS installers. [Official product](https://rtosta.com/zapzap/) (First party); [exact Flathub listing](https://flathub.org/apps/com.rtosta.zapzap) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://github.com/rafatosta/zapzap/releases/tag/7.5.1) (first-party).
- **macOS:** Official 7.5.1 Intel and ARM DMGs; PyInstaller spec establishes the GUI executable in ZapZap.app. [Source](https://github.com/rafatosta/zapzap/releases/tag/7.5.1) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.rtosta.zapzap) (third-party).

## Endpoint footprint

The [official 7.5.1 release](https://github.com/rafatosta/zapzap/releases/tag/7.5.1) includes Intel and ARM macOS DMGs. The [project PyInstaller spec](https://github.com/rafatosta/zapzap/blob/main/.github/packaging/macos/ZapZap.spec) names both the executable `ZapZap` and bundle `ZapZap.app`; its [build script](https://github.com/rafatosta/zapzap/blob/main/.github/packaging/macos/build.sh) packages that bundle into the DMG. The path assumes installation in `/Applications`; the Linux Flatpak uses a different Python launcher. (First party).

The reviewed [Flatpak manifest](https://github.com/flathub/com.rtosta.zapzap/blob/master/com.rtosta.zapzap.yaml) declares `zapzap` as its launch command. The Linux process inventory includes `zapzap`, with executable path `/app/bin/zapzap`. The Flatpak per-app data and configuration root is `~/.var/app/com.rtosta.zapzap/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The core web session connects to https://web.whatsapp.com/ and its service/media endpoints; account and media traffic may vary with WhatsApp Web and user-selected proxies. The launcher alone does not prove communications content, and WhatsApp service traffic alone does not prove ZapZap rather than a browser. Correlate the Python launcher command line, Flatpak ID, QtWebEngine child processes, and destination domain.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Rafael Tosta** [on the package listing](https://flathub.org/apps/com.rtosta.zapzap) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Rafael Tosta’s public ZapZap repository was created in January 2022 and describes a spare-time open-source project. His GitHub profile lists Brazil, supporting creator-location context rather than a legal headquarters claim. No incorporated publisher or verified code-signing certificate was established. The official project and Flathub show ZapZap branding and iconography; the app is expressly unofficial and not a Meta product. [History source](https://api.github.com/repos/rafatosta/zapzap) (Third Party). [Flathub package and icon](https://flathub.org/apps/com.rtosta.zapzap) (Third party).

## Analyst notes

The first-party pyproject.toml defines zapzap = zapzap.__main__:main, and the Flatpak manifest installs that wheel. The launcher may appear as Python in process telemetry; /app/bin/zapzap is the stronger command-line marker. The macOS PyInstaller spec establishes the `ZapZap` bundle executable, but no macOS signer subject was verified; the Windows image and signer were not inspected. NVD exact ZapZap product-name CPE and six-month CVE searches returned no matches; WhatsApp service CVEs are distinct from ZapZap findings. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Treat the client as an independent wrapper around a sensitive messaging session. Review business-message data classification, login and session-cookie retention, profile separation, downloaded attachments, notification text exposure, WebRTC and proxy settings, browser-engine patching, and custom CSS/JavaScript execution. The Linux Flatpak grants network, all devices, audio, documents, pictures and downloads. Verify compatibility with organization policy and WhatsApp terms; do not attribute a Meta signer to this package.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:00:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [ZapZap Flathub package and icon](https://flathub.org/apps/com.rtosta.zapzap) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.rtosta.zapzap/blob/master/com.rtosta.zapzap.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/rafatosta/zapzap/blob/main/pyproject.toml) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/rafatosta/zapzap/releases/tag/7.5.1) (First party)
- [Publisher or project history](https://api.github.com/repos/rafatosta/zapzap) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ZapZap) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
