---
title: melonDS
slug: melonds
category: gaming
summary: Nintendo DS and DSi emulator that runs local ROM images, firmware dumps, and save files.
vendor: Arisotura
website: https://melonds.kuribo64.net/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:59Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://melonds.kuribo64.net/downloads.php
  source_party: first-party
- name: macOS
  scope: Official macOS desktop build; upstream target and user reports identify the executable.
  source: https://melonds.kuribo64.net/downloads.php
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/net.kuribo64.melonDS
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: melonDS
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/net.kuribo64.melonDS/blob/master/net.kuribo64.melonDS.yml
      source_party: third-party
    paths:
    - value: /app/bin/melonDS
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/net.kuribo64.melonDS/blob/master/net.kuribo64.melonDS.yml
      source_party: third-party
    - value: ~/.var/app/net.kuribo64.melonDS/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: "melonDS"
      role: "macOS Qt bundle target and output name in upstream CMake configuration"
      source: https://github.com/melonDS-emu/melonDS/blob/master/src/frontend/qt_sdl/CMakeLists.txt
      source_party: first-party
    paths:
    - value: "/Applications/melonDS.app/Contents/MacOS/melonDS"
      role: "macOS executable path in an upstream issue report; upstream build declares matching bundle and image name"
      source: https://github.com/melonDS-emu/melonDS/issues/1525
      source_party: third-party
recent_research: []
---

# melonDS

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=melonDS). No exact current NVD CPE was returned for the reviewed melonDS product search; similar names and dependencies are excluded.

## Application brief

melonDS emulates Nintendo DS and DSi hardware, including graphics, audio, save media, input, and optional local wireless functions. Users supply ROMs and sometimes console firmware or NAND data; those files are separate from the emulator package. [Official product](https://melonds.kuribo64.net/) (First party); [exact Flathub listing](https://flathub.org/apps/net.kuribo64.melonDS) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://melonds.kuribo64.net/downloads.php) (first-party).
- **macOS:** Official macOS desktop build; upstream target and user reports identify the executable. [Source](https://melonds.kuribo64.net/downloads.php) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/net.kuribo64.melonDS) (third-party).

## Endpoint footprint

**macOS inventory:** The upstream [macOS CMake target](https://github.com/melonDS-emu/melonDS/blob/master/src/frontend/qt_sdl/CMakeLists.txt) (first party) builds a `melonDS` executable as a macOS bundle. A user-submitted macOS crash report confirms the `melonDS.app/Contents/MacOS/melonDS` image and `net.kuribo64.melonDS` identifier, although that report used a user-selected location ([issue](https://github.com/melonDS-emu/melonDS/issues/2035), third party). `/Applications/melonDS.app/Contents/MacOS/melonDS` is the standard-location path; use the image name and bundle ID to account for other install directories.

The reviewed [Flatpak manifest](https://github.com/flathub/net.kuribo64.melonDS/blob/master/net.kuribo64.melonDS.yml) declares `melonDS` as its launch command. The Linux process inventory includes `melonDS`, with executable path `/app/bin/melonDS`. The Flatpak per-app data and configuration root is `~/.var/app/net.kuribo64.melonDS/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed Flatpak grants network access, which can support multiplayer features or external services. No fixed melonDS runtime host was verified. Correlate outbound traffic with the launcher and user activity.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Arisotura** [on the package listing](https://flathub.org/apps/net.kuribo64.melonDS) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Arisotura is the entity used for this brief's founding or project history. The sourced product year is 2017; country of origin is Not established. [History source](https://melonds.kuribo64.net/comments.php?id=17) (First party). The [Flathub package page](https://flathub.org/apps/net.kuribo64.melonDS) (Third party) displays the current application icon; confirm its version and branding against the installed package before using icon appearance as evidence.

## Analyst notes

The first public melonDS release was March 2017. The developer profile lists a current location, but that alone does not establish country of origin at launch. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Check game and firmware licensing, source and integrity of imported ROMs, access to home-directory files, network-play policy, and ownership of updates and save-data retention.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T18:55:02Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [melonDS macOS CMake bundle target](https://github.com/melonDS-emu/melonDS/blob/master/src/frontend/qt_sdl/CMakeLists.txt) (First party)
- [melonDS Flathub package and icon](https://flathub.org/apps/net.kuribo64.melonDS) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/net.kuribo64.melonDS/blob/master/net.kuribo64.melonDS.yml) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://melonds.kuribo64.net/downloads.php) (First party)
- [Publisher or project history](https://melonds.kuribo64.net/comments.php?id=17) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=melonDS) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
