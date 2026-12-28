---
title: DuckStation
slug: duckstation
category: gaming
summary: PlayStation emulator distributed on Linux as an upstream AppImage repackaged for Flatpak.
vendor: Stenzek
website: https://www.duckstation.org/
chart_aliases:
- source_type: linux
  source_id: org.duckstation.DuckStation
  name: DuckStation
  identity_source: https://flathub.org/apps/org.duckstation.DuckStation
  corroboration_source: https://github.com/flathub/org.duckstation.DuckStation/blob/master/org.duckstation.DuckStation.yml
  scope_note: Exact Flathub org.duckstation.DuckStation desktop Flatpak. Other channels require a separate endpoint
    review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact Flathub org.duckstation.DuckStation desktop Flatpak; other Linux packaging may use different paths.
  source: https://flathub.org/apps/org.duckstation.DuckStation
  source_party: third-party
- name: Windows
  scope: Upstream native distribution; this brief does not claim a verified endpoint selector for that channel.
  source: https://www.duckstation.org/
  source_party: first-party
- name: macOS
  scope: Upstream native distribution; this brief does not claim a verified endpoint selector for that channel.
  source: https://www.duckstation.org/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: duckstation-qt
      role: Exact Flatpak launch name linked to the upstream AppImage AppRun
      source: https://github.com/flathub/org.duckstation.DuckStation/blob/master/org.duckstation.DuckStation.yml
      source_party: third-party
    paths:
    - value: /app/bin/duckstation-qt
      role: Manifest creates symlink to AppImage AppRun here
      source: https://github.com/flathub/org.duckstation.DuckStation/blob/master/org.duckstation.DuckStation.yml
      source_party: third-party
    - value: /app/squashfs-root/AppRun
      role: Manifest symlink target; AppImage launcher context only
      source: https://github.com/flathub/org.duckstation.DuckStation/blob/master/org.duckstation.DuckStation.yml
      source_party: third-party
      detect: false
    - value: ~/.var/app/org.duckstation.DuckStation/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: 'DuckStation: PlayStation emulator released in version v0.1-11752'
  url: https://playingtux.com/en/articles/2026/08/duckstation-v01-11752-released/
  published_utc: '2026-08-29'
  scope_note: Independent release analysis describes parser overflow and updater traversal fixes; the currently
    reviewed Flatpak manifest packages a later v0.1-12640 AppImage.
  third_party: true
---

# DuckStation

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=DuckStation). The reviewed NVD search returned no exact current CPE for DuckStation scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[DuckStation](https://www.duckstation.org/) emulates the original PlayStation, including save states, display enhancements, controller support, and game-library management. The [Flathub manifest](https://github.com/flathub/org.duckstation.DuckStation/blob/master/org.duckstation.DuckStation.yml) does not compile source: it repackages Stenzek’s architecture-specific AppImage. Users must supply their own BIOS and game media; those assets are not the application binary.

## Operating system support

This card covers the **Linux** Flathub package `org.duckstation.DuckStation`. [The listing](https://flathub.org/apps/org.duckstation.DuckStation) and [manifest](https://github.com/flathub/org.duckstation.DuckStation/blob/master/org.duckstation.DuckStation.yml) establish the package and delivery channel. [Windows](https://www.duckstation.org/), [macOS](https://www.duckstation.org/) are upstream distribution channels. Their executable paths and signers are outside this Flatpak selector.

## Endpoint footprint

The exact manifest extracts the upstream AppImage, links its `AppRun` to `/app/bin/duckstation-qt`, and declares `command: duckstation-qt`. Treat that name as the package launcher selector; AppRun may re-exec an internal binary, so confirm runtime process tree and Flatpak ref before making an image-name-only rule. The per-user Flatpak data directory is context only; confirm the installed ref, remote, commit, and executable path before attributing a process hit.

The upstream macOS distribution is separate from this Flatpak; its executable path remains a research gap in this review.

## Network telemetry

The Flatpak grants shared network access; upstream features include optional achievements and updates. Neither the product site nor manifest establishes an exclusive destination hostname for this package. Pair any destination with the exact Flatpak process tree and feature configuration.

## Signing certificates

No Linux executable leaf certificate or product-specific signer subject was verified for this Flatpak. The [manifest](https://github.com/flathub/org.duckstation.DuckStation/blob/master/org.duckstation.DuckStation.yml) establishes a package source and build rule, not a code-signing leaf. Confirm the configured Flatpak remote and installed commit for package provenance.

## Company and iconography

The project and official download site identify Stenzek as the developer. A legal corporate publisher, founding year, and country were not verified. Flathub uses DuckStation’s duck-head logo; the same brand can appear on downloads for several operating systems.

## Analyst notes

The AppImage repackaging means Flatpak source provenance and upstream artifact provenance both matter. The package revision and upstream AppImage version should be checked independently, especially when reviewing parser fixes.

## TPRM intake considerations

**Potential risk.** Emulated disc images, BIOS files, cheats, and network-enabled features introduce untrusted file parsing and content provenance questions.

**Questions and evidence to request.** Confirm approved BIOS/game ownership, source of images and patches, update channel, optional network features, filesystem access, artifact verification, and whether game software is permitted on managed systems.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [DuckStation: PlayStation emulator released in version v0.1-11752](https://playingtux.com/en/articles/2026/08/duckstation-v01-11752-released/) — 2026-08-29 UTC. Independent release analysis describes parser overflow and updater traversal fixes; the currently reviewed Flatpak manifest packages a later v0.1-12640 AppImage.

## Sources

- [Publisher or project page](https://www.duckstation.org/) (First party; function and publisher identity; reviewed 2026-12-28 UTC)
- [Exact Flathub listing](https://flathub.org/apps/org.duckstation.DuckStation) (Third party; package identity, icon, summary, and delivery channel; reviewed 2026-12-28 UTC)
- [Exact Flathub manifest](https://github.com/flathub/org.duckstation.DuckStation/blob/master/org.duckstation.DuckStation.yml) (Third party; launch command, install rules, permissions, and source version; reviewed 2026-12-28 UTC)
- [Upstream source or project documentation](https://www.duckstation.org/install) (First party; implementation and product scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; /app prefix and per-app data directory; reviewed 2026-12-28 UTC)
- [DuckStation: PlayStation emulator released in version v0.1-11752](https://playingtux.com/en/articles/2026/08/duckstation-v01-11752-released/) (Third party; product-scoped security research; reviewed 2026-12-28 UTC)
