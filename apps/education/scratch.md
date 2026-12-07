---
title: Scratch
slug: scratch
category: education
summary: Scratch Foundation's offline block-programming editor for creating and sharing interactive projects.
vendor: Scratch Foundation
website: https://scratchfoundation.org/tools
chart_aliases:
- source_type: windows
  source_id: 9PFGJ25JL6X3
  name: Scratch 3
  identity_source: https://www.microsoft.com/bg-bg/p/scratch-3/9pfgj25jl6x3
  corroboration_source: https://github.com/scratchfoundation/scratch-desktop/blob/develop/docs/windows-build-matrix.md
  scope_note: The official Windows build matrix documents Store AppX and Scratch.exe, but the exact Store package folder for this chart ID was not verified.
- source_type: macos
  source_id: '1446785996'
  name: Scratch
  identity_source: https://apps.apple.com/hr/app/scratch/id1446785996
  corroboration_source: https://github.com/scratchfoundation/scratch-desktop/blob/develop/electron-builder.yaml
  scope_note: The official build config declares a Mac App Store target, but a process/path tied to App Store item 1446785996 was not verified.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:37:14Z'
supported_os:
- name: Windows
  scope: Official Scratch App for Windows 10 or later, including Store AppX and direct-download editions; the process name applies to the product build, not an observed exact Store folder.
  source: https://scratchfoundation.org/tools
  source_party: first-party
- name: macOS
  scope: Official Scratch App for macOS 10.13 or later; the Mac App Store listing is item 1446785996, but its main executable path was not verified.
  source: https://scratchfoundation.org/tools
  source_party: first-party
indicators:
  binaries:
  - value: Scratch.exe
    role: Official Windows Scratch Desktop foreground process across documented build channels; Store package path not established
    source: https://github.com/scratchfoundation/scratch-desktop/blob/develop/docs/windows-build-matrix.md
    source_party: first-party
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /Applications/Scratch 3.app
      role: User-reported macOS Scratch Desktop app bundle, not verified against exact Mac App Store item
      source: https://github.com/scratchfoundation/scratch-desktop/issues/570
      source_party: third-party
      detect: false
recent_research: []
---

# Scratch

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Scratch%20Desktop). No exact CPE for the official Scratch Desktop Windows or Mac App Store packages was verified; online Scratch, ScratchJr, and forks are excluded.

## Application brief

[Scratch](https://scratchfoundation.org/tools) is the Scratch Foundation's block-based creative coding environment for stories, games, and animations. The desktop app lets users create projects offline and save or load `.sb3` project files. The [official source repository](https://github.com/scratchfoundation/scratch-desktop) documents an Electron desktop build. The ranked Windows and macOS identities correspond to platform listings of Scratch, but the process and path indicators below have different evidence scopes and are not asserted as a specific Store package inventory.

## Operating system support

The [Foundation's tools page](https://scratchfoundation.org/tools) lists Windows 10+ and macOS 10.13+ for the Scratch App. This brief addresses those desktop systems. ChromeOS and Android support are separate app/distribution modes, and Linux forks or unofficial packages are not attributed to the official desktop app.

## Endpoint footprint

The [official Windows build matrix](https://github.com/scratchfoundation/scratch-desktop/blob/develop/docs/windows-build-matrix.md) identifies `Scratch.exe` as the foreground process and lists a Store AppX build beside MSI and NSIS variants. It does not publish the exact Microsoft Store package family for chart item `9PFGJ25JL6X3`; a match on `Scratch.exe` needs installed package, version, path, and publisher confirmation. A same-named file alone is not sufficient.

For Mac, the [official Electron packaging config](https://github.com/scratchfoundation/scratch-desktop/blob/develop/electron-builder.yaml) declares product name `Scratch 3`, app ID `edu.mit.scratch.scratch-desktop`, and a Mac App Store target. A [user report in the official repository](https://github.com/scratchfoundation/scratch-desktop/issues/570) gives `/Applications/Scratch 3.app` and that bundle ID for a macOS 14.5 build; it does not state Mac App Store item `1446785996`, so the path is context only. The [repository README](https://github.com/scratchfoundation/scratch-desktop) documents sandbox telemetry data at `~/Library/Containers/edu.mit.scratch.scratch-desktop/Data/Library/Application Support/Scratch/telemetry.json` for a Mac App Store build; this is a configuration/data lead, not an executable detector.

## Network telemetry

The editor can run offline. Online project sharing, update checks, and optional telemetry may create network events, but no stable hostname unique to the desktop executable was verified. A visit to `scratch.mit.edu` can be browser activity and does not prove the app is installed. Correlate any network events with package identity and a reviewed process path.

## Signing certificates

The [Windows build matrix](https://github.com/scratchfoundation/scratch-desktop/blob/develop/docs/windows-build-matrix.md) says the Store AppX is re-signed by Microsoft Store after submission; its private package publisher identity and a leaf certificate for an installed `Scratch.exe` were not verified. The Mac App Store listing names Scratch Foundation as seller, but no current macOS Developer ID or Mac App Store certificate fingerprint was established. Verify signatures locally by build and channel.

## Company and iconography

The Scratch Foundation [describes its 2013 founding as Code-to-Learn Foundation](https://medium.com/scratchteam-blog/we-re-changing-our-name-5150e73c6dd9) and 2015 name change; it is a **U.S. nonprofit** with a [Boston-area address in its public materials](https://www.scratchfoundation.org/s/Scratch-15th-Anniversary-Sponsor-Deck.pdf). The [official tools page](https://scratchfoundation.org/tools) and [Store listing](https://apps.apple.com/hr/app/scratch/id1446785996) show the current orange Scratch cat imagery. The icon identifies branding only, not package provenance.

## Analyst notes

The Windows process name is first-party documented, but chart item `9PFGJ25JL6X3` remains in progress until a current AppX package process/path observation ties it to that exact ID. The macOS chart item is also in progress because the observed bundle path is not tied to item `1446785996`. Keep classroom/child accounts and local files distinct from browser service telemetry.

## TPRM intake considerations

**Potential risk.** Project files can include student names, images, audio, and custom extensions. The desktop editor can be used offline, but projects shared online enter Scratch's moderated service; understand the boundary between local authoring and account-linked publication.

**Questions and evidence to request.** Confirm age/parental consent requirements, school account administration, student-data retention and deletion, project visibility and moderation, extension permissions, telemetry opt-in defaults, incident notification, subprocessors, update channel, offline deployment controls, and how projects and accounts are exported or removed. Request current Store package and signature evidence before approving endpoint detections.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story published in the six months before this review was verified for the official Scratch Desktop packages.

## Sources

- [Scratch Foundation tools and desktop OS requirements](https://scratchfoundation.org/tools) (First party)
- [Scratch Desktop official repository](https://github.com/scratchfoundation/scratch-desktop) (First party)
- [Official Windows build matrix](https://github.com/scratchfoundation/scratch-desktop/blob/develop/docs/windows-build-matrix.md) (First party)
- [Official Electron packaging config](https://github.com/scratchfoundation/scratch-desktop/blob/develop/electron-builder.yaml) (First party)
- [macOS installation path user report](https://github.com/scratchfoundation/scratch-desktop/issues/570) (Third party)
- [Windows Store item 9PFGJ25JL6X3](https://www.microsoft.com/bg-bg/p/scratch-3/9pfgj25jl6x3) (Third party)
- [Mac App Store item 1446785996](https://apps.apple.com/hr/app/scratch/id1446785996) (Third party)
- [Foundation founding history](https://medium.com/scratchteam-blog/we-re-changing-our-name-5150e73c6dd9) (First party)
