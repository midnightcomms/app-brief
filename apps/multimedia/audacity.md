---
title: Audacity
slug: audacity
category: multimedia
summary: Audio recording and editing application with plug-ins, effects, and multitrack projects.
vendor: Muse Group
website: https://www.audacityteam.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:19:34Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://www.audacityteam.org/download/
  source_party: first-party
- name: macOS
  scope: Audacity 4 macOS GUI image reviewed; prior 3.x uses a different bundle and executable name.
  source: https://www.audacityteam.org/download/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.audacityteam.Audacity
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: audacity
      role: Observed Audacity 4 macOS GUI executable; current major-version bundle
      source: https://forum.audacityteam.org/t/audacity-dont-start-after-installation-macos-26-7/154221
      source_party: third-party
    paths:
    - value: /Applications/Audacity 4.app/Contents/MacOS/audacity
      role: Observed Audacity 4 macOS GUI executable; current major-version bundle
      source: https://forum.audacityteam.org/t/audacity-dont-start-after-installation-macos-26-7/154221
      source_party: third-party
  Linux:
    processes:
    - value: audacity
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.audacityteam.Audacity/blob/master/org.audacityteam.Audacity.yaml
      source_party: third-party
    paths:
    - value: /app/bin/audacity
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.audacityteam.Audacity/blob/master/org.audacityteam.Audacity.yaml
      source_party: third-party
    - value: ~/.var/app/org.audacityteam.Audacity/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Audacity

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:audacityteam:audacity:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Audacity). NVD has the product family a:audacityteam:audacity; match affected versions to the installed Flathub build.

## Application brief

Audacity records and edits multitrack audio, imports many audio formats, applies effects, and exports finished files. It supports plug-ins and scripting; the reviewed Flatpak explicitly grants /tmp and host filesystem access and enables network sockets for local IPC. [Official product](https://www.audacityteam.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.audacityteam.Audacity) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://www.audacityteam.org/download/) (first-party).
- **macOS:** Audacity 4 macOS GUI image reviewed; prior 3.x uses a different bundle and executable name. [Source](https://forum.audacityteam.org/t/audacity-dont-start-after-installation-macos-26-7/154221) (Third party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.audacityteam.Audacity) (third-party).

## Endpoint footprint

A [macOS crash report for Audacity 4.0.0](https://forum.audacityteam.org/t/audacity-dont-start-after-installation-macos-26-7/154221) records process `audacity` at `/Applications/Audacity 4.app/Contents/MacOS/audacity`. The [current Homebrew cask](https://formulae.brew.sh/cask/audacity) still installs the `Audacity 4.app` bundle for 4.0.2. Do not use the older Audacity 3 image `/Applications/Audacity.app/Contents/MacOS/Audacity` as a current-version detector; its capitalized image and bundle identify a different release line.

The reviewed [Flatpak manifest](https://github.com/flathub/org.audacityteam.Audacity/blob/master/org.audacityteam.Audacity.yaml) declares `audacity` as its launch command. The Linux process inventory includes `audacity`, with executable path `/app/bin/audacity`. The Flatpak per-app data and configuration root is `~/.var/app/org.audacityteam.Audacity/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The Flatpak manifest says network sockets support IPC; that permission alone does not establish telemetry. Optional services or plug-ins can create other traffic. No stable Audacity runtime domain was promoted to an automatic network query.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Muse Group** [on the package listing](https://flathub.org/apps/org.audacityteam.Audacity) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Muse Group is Audacity's current publisher. Muse Group says it began operating in Cyprus in early 2021; its Ultimate Guitar predecessor dates to 1998. [Muse Group headquarters announcement](https://www.mu.se/posts/i125mfl9s1-muse-group-opens-its-headquarters-in-lim) (First party). The [Flathub package page](https://flathub.org/apps/org.audacityteam.Audacity) (Third party) displays the current application icon; confirm its version and branding against the installed package before using icon appearance as evidence.

## Analyst notes

Audacity originated in 1999 at Carnegie Mellon; Muse Group is the current publisher and traces its business lineage to Ultimate Guitar in 1998. Those dates describe different entities. The reviewed Linux and macOS executable inventories provide presence leads; confirm package provenance, version, and local context before attribution. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Identify approved recording and transcription workflows, classify recorded voices and client audio, assess plug-in provenance, confirm project sharing and retention, and verify the exact installed build before applying upstream-library CVEs.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-06 through 2026-12-06 UTC and associated with the mapped CPE family; checked 2026-12-06T18:55:02Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Audacity Flathub package and icon](https://flathub.org/apps/org.audacityteam.Audacity) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.audacityteam.Audacity/blob/master/org.audacityteam.Audacity.yaml) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://www.audacityteam.org/download/) (First party)
- [Publisher or project history](https://www.mu.se/about) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Audacity) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
