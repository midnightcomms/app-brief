---
title: RetroArch
slug: retroarch
category: gaming
summary: Cross-platform frontend for libretro emulator cores, game engines, and media playback.
vendor: libretro
website: https://www.retroarch.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:29:48Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://www.retroarch.com/platforms.html
  source_party: first-party
- name: macOS
  scope: Official macOS DMG build; upstream install and CLI guides identify the executable.
  source: https://www.retroarch.com/platforms.html
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.libretro.RetroArch
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: "RetroArch"
      role: "Official macOS DMG build; upstream install and CLI guides identify the executable."
      source: "https://github.com/libretro/docs/blob/master/docs/guides/cli-intro.md"
      source_party: "first-party"
      detect: true
    paths:
    - value: "/Applications/RetroArch.app/Contents/MacOS/RetroArch"
      role: "Upstream documented CLI path after copying the DMG app into Applications"
      source: "https://github.com/libretro/docs/blob/master/docs/guides/cli-intro.md"
      source_party: "first-party"
      detect: true
  Linux:
    processes:
    - value: retroarch
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.libretro.RetroArch/blob/master/org.libretro.RetroArch.json
      source_party: third-party
    paths:
    - value: /app/bin/retroarch
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.libretro.RetroArch/blob/master/org.libretro.RetroArch.json
      source_party: third-party
    - value: ~/.var/app/org.libretro.RetroArch/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# RetroArch

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:libretro:retroarch:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RetroArch). NVD has the product family a:libretro:retroarch; match affected versions to the installed Flathub build.

## Application brief

RetroArch loads separately packaged libretro cores to emulate consoles, run game engines, and manage local game content. Its core loader, content scanner, save states, shader pipeline, controller mapping, and optional online updater create a broader attack surface than a standalone game player. [Official product](https://www.retroarch.com/) (First party); [exact Flathub listing](https://flathub.org/apps/org.libretro.RetroArch) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://www.retroarch.com/platforms.html) (first-party).
- **macOS:** Official macOS DMG build; upstream install and CLI guides identify the executable. [Source](https://www.retroarch.com/platforms.html) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.libretro.RetroArch) (third-party).

## Endpoint footprint

**macOS inventory.** The upstream [macOS installation guide](https://github.com/libretro/docs/blob/master/docs/guides/install-macos.md) directs users to copy `RetroArch.app` into Applications, and its [CLI guide](https://github.com/libretro/docs/blob/master/docs/guides/cli-intro.md) explicitly names `/Applications/RetroArch.app/Contents/MacOS/RetroArch`. The native process and path apply to that official DMG layout; other distribution methods need separate checks.

The reviewed [Flatpak manifest](https://github.com/flathub/org.libretro.RetroArch/blob/master/org.libretro.RetroArch.json) declares `retroarch` as its launch command. The Linux process inventory includes `retroarch`, with executable path `/app/bin/retroarch`. The Flatpak per-app data and configuration root is `~/.var/app/org.libretro.RetroArch/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed Flatpak requests network access and can fetch cores, assets, or multiplayer data when those features are used. The destination depends on configuration and installed cores; no stable product-specific runtime hostname was promoted to a detection indicator.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **libretro** [on the package listing](https://flathub.org/apps/org.libretro.RetroArch) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

libretro is the entity used for this brief's founding or project history. The sourced project year is 2012; country of origin is Not established. [History source](https://www.retroarch.com/) (First party). The [Flathub package page](https://flathub.org/apps/org.libretro.RetroArch) (Third party) displays the current application icon; confirm its version and branding against the installed package before using icon appearance as evidence.

## Analyst notes

A process hit identifies the frontend, not a particular core or game. Inspect loaded core modules, content hashes, and Flatpak permissions before drawing conclusions. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Confirm approved content sources and game licensing, core provenance and update policy, controller/device access, and the unusually broad host filesystem permission in the reviewed Flatpak. Record whether network play and online updates are allowed.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-06 through 2026-12-06 UTC and associated with the mapped CPE family; checked 2026-12-06T18:55:02Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Upstream macOS installation guide](https://github.com/libretro/docs/blob/master/docs/guides/install-macos.md) (First party)
- [Upstream macOS CLI executable path](https://github.com/libretro/docs/blob/master/docs/guides/cli-intro.md) (First party)
- [RetroArch Flathub package and icon](https://flathub.org/apps/org.libretro.RetroArch) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.libretro.RetroArch/blob/master/org.libretro.RetroArch.json) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://www.retroarch.com/platforms.html) (First party)
- [Publisher or project history](https://www.retroarch.com/) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RetroArch) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
