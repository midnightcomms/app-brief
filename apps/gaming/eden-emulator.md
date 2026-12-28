---
title: Eden
slug: eden-emulator
category: gaming
summary: Nintendo Switch emulator
vendor: Eden Contributors
website: https://eden-emu.dev/
chart_aliases:
- source_type: linux
  source_id: dev.eden_emu.eden
  name: Eden
  identity_source: https://flathub.org/apps/dev.eden_emu.eden
  corroboration_source: https://github.com/flathub/dev.eden_emu.eden/blob/master/dev.eden_emu.eden.yml
  scope_note: Exact ranked Flathub dev.eden_emu.eden Linux desktop package; other channels need separate
    endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact dev.eden_emu.eden Flathub desktop Flatpak; other distribution builds may use different
    executable paths.
  source: https://flathub.org/apps/dev.eden_emu.eden
  source_party: third-party
- name: Windows
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://git.eden-emu.dev/eden-emu/eden/releases
  source_party: first-party
- name: macOS
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://git.eden-emu.dev/eden-emu/eden/releases
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: eden
      role: Native process image at a product-specific Flatpak path
      source: https://git.eden-emu.dev/eden-emu/eden/src/tag/v0.2.1/src/yuzu/CMakeLists.txt
      source_party: first-party
    paths:
    - value: /app/bin/eden
      role: Native GUI target installed by pinned upstream CMake build
      source: https://git.eden-emu.dev/eden-emu/eden/src/tag/v0.2.1/src/yuzu/CMakeLists.txt
      source_party: first-party
      detect: true
    - value: /app/bin/eden-launcher
      role: Flatpak shell wrapper that invokes eden; context only
      source: https://github.com/flathub/dev.eden_emu.eden/blob/master/dev.eden_emu.eden.yml
      source_party: third-party
      detect: false
recent_research: []
---

# Eden

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Eden+emulator). The reviewed NVD search returned no exact current CPE for Eden scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/dev.eden_emu.eden) and [package manifest](https://github.com/flathub/dev.eden_emu.eden/blob/master/dev.eden_emu.eden.yml) establish the ranked Linux desktop identity. Eden is a Nintendo Switch emulator with configurable rendering, input, and multiplayer functions. The ranked Flatpak builds the emulator and installs a separate eden-launcher script in /app/bin as its declared command.

## Operating system support

This card covers Linux through the exact Flathub desktop package dev.eden_emu.eden. The [publisher platform page](https://git.eden-emu.dev/eden-emu/eden/releases) also documents Windows and macOS desktop releases. Their endpoint executable names, install paths, and signing identities remain unreviewed here.

## Endpoint footprint

The manifest installs /app/bin/eden-launcher, whose pinned source script invokes eden. The pinned upstream src/yuzu/CMakeLists.txt names the native yuzu target output eden and installs that target; with the Flatpak /app prefix the native executable is /app/bin/eden. Use the native eden image and path for presence; the shell launcher is context only. Confirm the installed ref, remote, commit, and process lineage before attributing a hit.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

The package grants network access for possible multiplayer or update use. Destinations vary by feature and server; verify the exact Flatpak ref and launcher before attributing traffic.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [Flathub listing](https://flathub.org/apps/dev.eden_emu.eden) attributes this package to Eden Contributors. The [listed application icon](https://dl.flathub.org/media/dev/eden_emu/eden/75d26d912728e2da9badbb72b734120a/icons/128x128/dev.eden_emu.eden.png) is a visual identity cue, not an endpoint detector. Publisher attribution on a store listing does not by itself prove that the exact Flatpak ID is vendor controlled. The incorporated entity, founding year, and origin country were not independently established in this package review.

## Analyst notes

Use the exact Flatpak ID dev.eden_emu.eden with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** Game ROMs, firmware, mods, and online connections need a rights and provenance review. Emulation workloads can consume substantial compute and graphics resources.

**Questions and evidence to request.** Are emulator use and game assets authorized? Where are games and firmware stored? Are multiplayer and mods permitted, and who maintains updates? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article in the six months before this review was verified for this exact application. This is a coverage statement, not a safety claim.

## Sources

- [Product or publisher homepage](https://eden-emu.dev/) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/dev.eden_emu.eden) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/dev.eden_emu.eden/blob/master/dev.eden_emu.eden.yml) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Publisher platform support](https://git.eden-emu.dev/eden-emu/eden/releases) (First party; Windows and macOS desktop availability; reviewed 2026-12-28 UTC)
- [Pinned upstream launcher/install rule](https://git.eden-emu.dev/eden-emu/eden/src/tag/v0.2.1/src/yuzu/CMakeLists.txt) (First party; process image or interpreter behavior; reviewed 2026-12-28 UTC)
