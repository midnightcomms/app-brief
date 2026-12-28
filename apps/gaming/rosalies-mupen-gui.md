---
title: Rosalie's Mupen GUI
slug: rosalies-mupen-gui
category: gaming
summary: Nintendo 64 emulator frontend built on Mupen64Plus with plugins and optional netplay.
vendor: Rosalie
website: https://github.com/Rosalie241/RMG
chart_aliases:
- source_type: linux
  source_id: com.github.Rosalie241.RMG
  name: Rosalie's Mupen GUI
  identity_source: https://flathub.org/apps/com.github.Rosalie241.RMG
  corroboration_source: https://github.com/flathub/com.github.Rosalie241.RMG/blob/master/com.github.Rosalie241.RMG.yml
  scope_note: Exact Flathub com.github.Rosalie241.RMG Linux desktop package; no other distribution is implied by
    these endpoint selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact com.github.Rosalie241.RMG Flathub desktop Flatpak. Other Linux distribution builds can have different
    paths.
  source: https://flathub.org/apps/com.github.Rosalie241.RMG
  source_party: third-party
- name: Windows
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://github.com/Rosalie241/RMG/blob/master/README.md
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: RMG
      role: Native GUI target installed by upstream CMake
      source: https://github.com/Rosalie241/RMG/blob/master/CMakeLists.txt
      source_party: first-party
    paths:
    - value: /app/bin/RMG
      role: CMake RMG_INSTALL_PATH is CMAKE_INSTALL_BINDIR when PORTABLE_INSTALL=OFF
      source: https://github.com/Rosalie241/RMG/blob/master/CMakeLists.txt
      source_party: first-party
    - value: ~/.var/app/com.github.Rosalie241.RMG/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Rosalie's Mupen GUI

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Rosalie%27s+Mupen+GUI). The reviewed NVD search returned no exact current CPE for Rosalie's Mupen GUI scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/com.github.Rosalie241.RMG) identifies `com.github.Rosalie241.RMG` as a Linux desktop package. [Its package manifest](https://github.com/flathub/com.github.Rosalie241.RMG/blob/master/com.github.Rosalie241.RMG.yml) supplies the executable build and launch scope. Rosalie’s Mupen GUI is a C++ frontend for Mupen64Plus. It coordinates emulator core, graphics, audio, input, cheat and game-profile plugins; optional netplay is a separate server interaction. The ranked identity is the native `com.github.Rosalie241.RMG` Flatpak rather than an arbitrary Mupen64Plus package.

## Operating system support

Verified desktop availability for this product: **Linux**, **Windows**. This card's endpoint selectors cover only the Linux Flathub package `com.github.Rosalie241.RMG`. The upstream README lists Windows and Linux downloads. No macOS desktop release was verified for this product; Windows process, path and signer evidence remain a separate research gap.

## Endpoint footprint

The manifest sets `PORTABLE_INSTALL=OFF` for the upstream CMake build and declares `command: RMG`. The upstream install rules place target `RMG` in `${CMAKE_INSTALL_BINDIR}`, yielding `/app/bin/RMG` under the Flatpak prefix. Core and graphics/audio/input plugins are installed separately under the package library tree; a generic plugin name should not be used as an application process selector.

Reviewed Linux process or launch evidence: `RMG`. Reviewed package paths: `/app/bin/RMG`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/com.github.Rosalie241.RMG/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

## Network telemetry

The manifest grants network access. Optional netplay can connect to a server supplied through a local or remote server-list JSON; destination hosts are user-selected and not a stable installation indicator. Inspect process, game session, and selected server together.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/com.github.Rosalie241.RMG/blob/master/com.github.Rosalie241.RMG.yml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

The Rosalie241 source project provides the frontend and release assets. The Flathub listing names Rosalie as developer and uses upstream project iconography. The [Flathub listing](https://flathub.org/apps/com.github.Rosalie241.RMG) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** Untrusted game ROMs, plugins, cheats, and optional netplay servers can introduce content and network exposure. USB/gamepad access and screenshots also merit endpoint review.

**Questions and evidence to request.** Define approved game and plugin sources, netplay server policy, controller permissions, update owner, storage and backup of saves, and whether Windows builds are separately approved.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No date-verified, product-specific security or malware article from the preceding six months was identified during this review. This is a coverage finding, not a claim that the product is safe.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/com.github.Rosalie241.RMG) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/com.github.Rosalie241.RMG/blob/master/com.github.Rosalie241.RMG.yml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Executable or launch rule](https://github.com/Rosalie241/RMG/blob/master/CMakeLists.txt) (First party; exact executable name or install location; reviewed 2026-12-28 UTC)
- [Publisher product page](https://github.com/Rosalie241/RMG) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Upstream Windows availability](https://github.com/Rosalie241/RMG/blob/master/README.md) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
- [Upstream download and netplay documentation](https://github.com/Rosalie241/RMG/blob/master/README.md) (First party; platform availability and user-selected server model; reviewed 2026-12-28 UTC)
