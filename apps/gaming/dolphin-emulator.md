---
title: Dolphin Emulator
slug: dolphin-emulator
category: gaming
summary: Nintendo GameCube, Wii, and Triforce emulator with game-file parsing and optional netplay.
vendor: Dolphin Emulator Project
website: https://dolphin-emu.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:59Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://dolphin-emu.org/download/
  source_party: first-party
- name: macOS
  scope: Official macOS desktop build; observed executable path is scoped to the standard Applications install.
  source: https://dolphin-emu.org/download/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.DolphinEmu.dolphin-emu
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: dolphin-emu
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.DolphinEmu.dolphin-emu/blob/master/org.DolphinEmu.dolphin-emu.yml
      source_party: third-party
    paths:
    - value: /app/bin/dolphin-emu
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.DolphinEmu.dolphin-emu/blob/master/org.DolphinEmu.dolphin-emu.yml
      source_party: third-party
    - value: ~/.var/app/org.DolphinEmu.dolphin-emu/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: "Dolphin"
      role: "macOS emulator image named by a third-party command-line integration; generic name, context only"
      source: https://github.com/vladfi1/phillip/blob/master/Readme.md
      source_party: third-party
      detect: false
    paths:
    - value: "/Applications/Dolphin.app/Contents/MacOS/Dolphin"
      role: "Observed macOS command-line executable for Dolphin Emulator; installation location may vary"
      source: https://github.com/vladfi1/phillip/blob/master/Readme.md
      source_party: third-party
recent_research:
- title: 'Dolphin Progress Report: Release 2609'
  url: https://dolphin-emu.org/blog/2026/09/24/dolphin-progress-report-release-2609/
  published_utc: '2026-09-24'
  scope_note: The project reports security fixes across 2606, 2606a, and 2609 and discusses its
    macOS build-machine incident; verify package revision and platform scope.
---

# Dolphin Emulator

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Dolphin+Emulator). No exact current NVD CPE was returned for the reviewed Dolphin Emulator product search; similar names and dependencies are excluded.

## Application brief

Dolphin loads game images, emulates console hardware, maps controllers, and supports save states, netplay, and optional updates. The reviewed Flatpak launches a shell wrapper that creates optional Discord IPC links before invoking the compiled dolphin-emu binary. The wrapper and emulator have distinct image paths. [Official product](https://dolphin-emu.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.DolphinEmu.dolphin-emu) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://dolphin-emu.org/download/) (first-party).
- **macOS:** Official macOS desktop build; observed executable path is scoped to the standard Applications install. [Source](https://dolphin-emu.org/download/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.DolphinEmu.dolphin-emu) (third-party).

## Endpoint footprint

**macOS inventory:** The project [ships a `Dolphin.app` macOS bundle](https://github.com/dolphin-emu/dolphin/blob/master/Readme.md) (first party). An independent Dolphin integration documents `/Applications/Dolphin.app/Contents/MacOS/Dolphin` as the executable ([integration README](https://github.com/vladfi1/phillip/blob/master/Readme.md), third party). The bare `Dolphin` process name is context only because it is shared with unrelated software; prefer the exact path plus the app bundle identifier when available. The bundle can be installed outside `/Applications`.

The reviewed [Flatpak manifest](https://github.com/flathub/org.DolphinEmu.dolphin-emu/blob/master/org.DolphinEmu.dolphin-emu.yml) declares `dolphin-emu-wrapper` as its launch command. The Linux process inventory includes `dolphin-emu`, with executable path `/app/bin/dolphin-emu`. The Flatpak per-app data and configuration root is `~/.var/app/org.DolphinEmu.dolphin-emu/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The Flathub maintainer documents network access for netplay, firmware updates, and optional telemetry. Those services have different destinations, so a network query should be attributed to the emulator process and selected feature instead of a generic domain.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Dolphin Emulator Project** [on the package listing](https://flathub.org/apps/org.DolphinEmu.dolphin-emu) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Dolphin began as a closed-source GameCube emulator in 2003 and became open source later; it is a community project rather than an identified incorporated vendor. The official project site and Flathub listing show its dolphin logo. [History source](https://dolphin-emu.org/docs/faq/) (First party). [Flathub package and icon](https://flathub.org/apps/org.DolphinEmu.dolphin-emu) (Third party).

## Analyst notes

The default command is dolphin-emu-wrapper, but the wrapper executes dolphin-emu. Generated presence hunts use the compiled emulator path /app/bin/dolphin-emu, not the shell wrapper. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Verify source and license of game images and firmware, controller and Bluetooth access, Discord IPC integration, network-play policy, and installed release security fixes. Treat downloaded games and save files as untrusted inputs.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:18:02Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Dolphin Progress Report: Release 2609](https://dolphin-emu.org/blog/2026/09/24/dolphin-progress-report-release-2609/) (2026-09-24 UTC): The project reports security fixes across 2606, 2606a, and 2609 and discusses its macOS build-machine incident; verify package revision and platform scope.

## Sources

- [Dolphin macOS executable path in integration documentation](https://github.com/vladfi1/phillip/blob/master/Readme.md) (Third party)
- [Dolphin Emulator Flathub package and icon](https://flathub.org/apps/org.DolphinEmu.dolphin-emu) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.DolphinEmu.dolphin-emu/blob/master/org.DolphinEmu.dolphin-emu.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/org.DolphinEmu.dolphin-emu/blob/master/org.DolphinEmu.dolphin-emu.yml) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://dolphin-emu.org/download/) (First party)
- [Publisher or project history](https://dolphin-emu.org/docs/faq/) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Dolphin+Emulator) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
