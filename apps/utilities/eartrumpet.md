---
title: EarTrumpet
slug: eartrumpet
category: utilities
summary: Open-source Windows tray mixer for per-app volume, playback-device routing, and audio-device switching.
vendor: File-New-Project
website: https://eartrumpet.app/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Microsoft Store item 9NBLGGH516XP and its observed 40459File-New-Project.EarTrumpet WindowsApps package; Windows 10/11.
  source: https://github.com/File-New-Project/EarTrumpet
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: EarTrumpet.exe
    role: Main image observed in the Store package and declared in the publisher project manifest; require package-prefix guard
    source: https://ksanhonsan.com/eartrumpet-howtouse/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\40459File-New-Project.EarTrumpet_
    role: Version-independent Store package prefix observed on an installed Windows endpoint
    source: https://ksanhonsan.com/eartrumpet-howtouse/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# EarTrumpet

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=EarTrumpet). No exact CPE was verified for File-New-Project EarTrumpet Store item 9NBLGGH516XP.

## Application brief

[EarTrumpet](https://github.com/File-New-Project/EarTrumpet) is an open-source Windows audio control utility that adds a tray mixer with per-app volume, playback-device selection, device moves, hotkeys, and default device management. The [maintainer's installation link](https://github.com/File-New-Project/EarTrumpet) points to Microsoft Store item **9NBLGGH516XP**. It is a user interface over Windows audio sessions, not an equalizer, virtual audio driver, or microphone recorder. Store packages and experimental development builds should be inventoried separately.

## Operating system support

The [project README](https://github.com/File-New-Project/EarTrumpet) lists Windows 10 and Windows 11. No macOS or Linux build of this exact product was established.

## Endpoint footprint

A [third-party installation walkthrough](https://ksanhonsan.com/eartrumpet-howtouse/) links the exact Store ID and records `EarTrumpet.exe` inside `C:\Program Files\WindowsApps\40459File-New-Project.EarTrumpet_2.2.1.0_x86__1sdd7yawvg6ne\EarTrumpet\`. A [Microsoft engineering issue](https://github.com/microsoft/win32-app-isolation/issues/30) independently shows a newer `40459File-New-Project.EarTrumpet_` package and manifest entry `EarTrumpet\EarTrumpet.exe`; its example is a development build with a different family suffix. Generated hunts require both `EarTrumpet.exe` and the package prefix. Confirm architecture, family suffix, executable path, and signature on the deployed Store build.

## Network telemetry

The publisher's [privacy documentation](https://github.com/File-New-Project/EarTrumpet/blob/master/PRIVACY.md) describes optional crash diagnostics through Bugsnag, including exception and application state and possibly local application paths. Store update traffic and diagnostics are not unique to EarTrumpet, and no stable client-only destination hostname was verified. Network hits alone do not establish installation.

## Signing certificates

The [2023 Microsoft engineering manifest excerpt](https://github.com/microsoft/win32-app-isolation/issues/30) names package publisher `CN=File-New-Project, O=File-New-Project, L=Purcellville, S=Virginia, C=US` for an experimental build. This is package identity context, not a current leaf certificate or proof that a present Store binary is signed by that exact certificate. No certificate fingerprint is published as a detection selector; verify the installed package and file signature.

## Company and iconography

**File-New-Project** is the developer group identified by the [open-source repository](https://github.com/File-New-Project/EarTrumpet). Its README credits David Golden, Rafael Rivera, Dave Amenta, and contributors. A legal company founding year and country of origin were **not established**; the development manifest's US locality is a signing-identity field, not a corporate history source. The project credits its horn icon to Artjom Korman at The Noun Project; the Store icon is useful for user interviews but not binary attribution.

## Analyst notes

A guarded hit indicates the volume utility is installed or running; it does not mean audio was recorded, an application was muted, or output was redirected. Review running session, configured hotkeys, output devices, startup task, and approved software inventory. The package version and family suffix vary, so never match only a versioned directory. A copied `EarTrumpet.exe` outside the scoped package needs separate investigation.

## TPRM intake considerations

**Potential risk.** The app can see active audio sessions and change per-app output and levels. It may start with Windows, receive Store updates, and transmit diagnostic crash data under the [published privacy policy](https://github.com/File-New-Project/EarTrumpet/blob/master/PRIVACY.md). Its open-source dependencies and experimental channel require ordinary software supply-chain review.

**Questions and evidence to request.** Confirm package source and update channel, maintainer release and code-signing process, crash-report collection and retention, whether local application paths or user names can enter reports, startup behavior, dependency scanning, vulnerability disclosure contact, and the policy for audio routing in regulated workstations. Obtain a reference Store package inventory and signature baseline.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:40:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or vulnerability research story published in the reviewed six-month window was verified. Reports about Windows audio drivers are not automatically EarTrumpet findings.

## Sources

- [EarTrumpet maintainer repository](https://github.com/File-New-Project/EarTrumpet) (First party; product, Store link, OS, authors, icon)
- [Installed Store package and image walkthrough](https://ksanhonsan.com/eartrumpet-howtouse/) (Third party; Store ID, path, process)
- [Microsoft engineering manifest example](https://github.com/microsoft/win32-app-isolation/issues/30) (Third party; separate development package and manifest identity)
- [Publisher privacy documentation](https://github.com/File-New-Project/EarTrumpet/blob/master/PRIVACY.md) (First party; crash diagnostics)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=EarTrumpet) (Third party; CPE review)
