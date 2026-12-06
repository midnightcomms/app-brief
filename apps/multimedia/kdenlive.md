---
title: Kdenlive
slug: kdenlive
category: multimedia
summary: Nonlinear video editor built on MLT and FFmpeg with XML project files and proxy clips.
vendor: KDE
website: https://kdenlive.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:19:34Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://kdenlive.org/en/download/
  source_party: first-party
- name: macOS
  scope: Kdenlive 26.08 macOS GUI image reviewed; package and location scoped.
  source: https://kdenlive.org/en/download/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.kde.kdenlive
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: kdenlive
      role: Observed Kdenlive 26.08 macOS GUI image
      source: https://discuss.kde.org/t/kdenlive-new-install-crashes-exiting-quick-setup-macos/49923
      source_party: third-party
    paths:
    - value: /Applications/kdenlive.app/Contents/MacOS/kdenlive
      role: Observed Kdenlive 26.08 macOS GUI image
      source: https://discuss.kde.org/t/kdenlive-new-install-crashes-exiting-quick-setup-macos/49923
      source_party: third-party
  Linux:
    processes:
    - value: kdenlive
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.kde.kdenlive/blob/master/org.kde.kdenlive.json
      source_party: third-party
    paths:
    - value: /app/bin/kdenlive
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.kde.kdenlive/blob/master/org.kde.kdenlive.json
      source_party: third-party
    - value: ~/.var/app/org.kde.kdenlive/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: CVE-2026-45184 – Popping calc on Kdenlive
  url: https://codeanlabs.com/2026/06/cve-2026-45184-popping-calc-on-kdenlive/
  published_utc: '2026-06-16'
  scope_note: Research on malicious project proxy parameters; fixed in 26.04.1. The CVE was published
    before the six-month NVD window.
---

# Kdenlive

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kdenlive). No exact current NVD CPE was returned for the reviewed Kdenlive product search; similar names and dependencies are excluded.

## Application brief

Kdenlive edits multitrack video and audio, applies effects, and renders via the MLT and FFmpeg stacks. Its .kdenlive XML project records media references and proxy clip settings; a June 2026 research report demonstrated code execution through crafted project proxy parameters in versions before 26.04.1. [Official product](https://kdenlive.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.kde.kdenlive) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://kdenlive.org/en/download/) (first-party).
- **macOS:** Kdenlive 26.08 macOS GUI image reviewed; package and location scoped. [Source](https://discuss.kde.org/t/kdenlive-new-install-crashes-exiting-quick-setup-macos/49923) (Third party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.kde.kdenlive) (third-party).

## Endpoint footprint

A [Kdenlive 26.08.0 macOS crash report](https://discuss.kde.org/t/kdenlive-new-install-crashes-exiting-quick-setup-macos/49923) records process `kdenlive` at `/Applications/kdenlive.app/Contents/MacOS/kdenlive`. The [current cask](https://formulae.brew.sh/cask/kdenlive) packages 26.08.3 as `kdenlive.app` at the same default location. Confirm package version and signer when attributing this common process name.

The reviewed [Flatpak manifest](https://github.com/flathub/org.kde.kdenlive/blob/master/org.kde.kdenlive.json) declares `kdenlive` as its launch command. The Linux process inventory includes `kdenlive`, with executable path `/app/bin/kdenlive`. The Flatpak per-app data and configuration root is `~/.var/app/org.kde.kdenlive/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Local editing and rendering do not require a fixed service endpoint. The reviewed Flatpak requests network and host filesystem access; media URLs, update mechanisms, or plug-ins can vary. No high-confidence network domain was promoted.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **KDE** [on the package listing](https://flathub.org/apps/org.kde.kdenlive) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

KDE is the entity used for this brief's founding or project history. The sourced project year is 1996; country of origin is Germany. [History source](https://kde.org/contact/) (First party). The [Flathub package page](https://flathub.org/apps/org.kde.kdenlive) (Third party) displays the current application icon; confirm its version and branding against the installed package before using icon appearance as evidence.

## Analyst notes

A Kdenlive process indicates the editor, not that a malicious project was opened. Correlate project-file source, version, and child process behavior for exploitation review. The reviewed Linux and macOS executable inventories provide presence leads; confirm package provenance, version, and local context before attribution. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Require patched versions, treat received project files as untrusted, restrict media and project sharing, review third-party effects, and confirm host filesystem and network permissions.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T18:55:02Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [CVE-2026-45184 – Popping calc on Kdenlive](https://codeanlabs.com/2026/06/cve-2026-45184-popping-calc-on-kdenlive/) (2026-06-16 UTC): Research on malicious project proxy parameters; fixed in 26.04.1. The CVE was published before the six-month NVD window.

## Sources

- [Kdenlive Flathub package and icon](https://flathub.org/apps/org.kde.kdenlive) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.kde.kdenlive/blob/master/org.kde.kdenlive.json) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://kdenlive.org/en/download/) (First party)
- [Publisher or project history](https://kde.org/contact/) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kdenlive) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
