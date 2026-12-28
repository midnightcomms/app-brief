---
title: 0 A.D.
slug: zero-ad
category: gaming
summary: Real-time strategy game
vendor: Wildfire Games
website: https://play0ad.com/
chart_aliases:
- source_type: linux
  source_id: com.play0ad.zeroad
  name: 0 A.D.
  identity_source: https://flathub.org/apps/com.play0ad.zeroad
  corroboration_source: https://github.com/flathub/com.play0ad.zeroad/blob/master/com.play0ad.zeroad.yaml
  scope_note: Exact ranked Flathub com.play0ad.zeroad Linux desktop package; other channels need separate
    endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact com.play0ad.zeroad Flathub desktop Flatpak; other distribution builds may use different
    executable paths.
  source: https://flathub.org/apps/com.play0ad.zeroad
  source_party: third-party
- name: Windows
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://play0ad.com/download/
  source_party: first-party
- name: macOS
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://play0ad.com/download/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: pyrogenesis
      role: Native executable image
      source: https://github.com/flathub/com.play0ad.zeroad/blob/master/com.play0ad.zeroad.yaml
      source_party: third-party
    paths:
    - value: /app/bin/pyrogenesis
      role: Exact installed executable path for this Flatpak
      source: https://github.com/flathub/com.play0ad.zeroad/blob/master/com.play0ad.zeroad.yaml
      source_party: third-party
    - value: /app/bin/0ad
      role: Package launcher or supporting launch script; context only
      source: https://github.com/flathub/com.play0ad.zeroad/blob/master/com.play0ad.zeroad.yaml
      source_party: third-party
      detect: false
recent_research: []
---

# 0 A.D.

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=0+A.D.). The reviewed NVD search returned no exact current CPE for 0 A.D. scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/com.play0ad.zeroad) and [package manifest](https://github.com/flathub/com.play0ad.zeroad/blob/master/com.play0ad.zeroad.yaml) establish the ranked Linux desktop identity. 0 A.D. is an open-source ancient-world real-time strategy game. The Flatpak manifest installs the native Pyrogenesis engine under /app/bin/pyrogenesis, a 0ad launch script, and game data under /app/share/games/0ad.

## Operating system support

This card covers Linux through the exact Flathub desktop package com.play0ad.zeroad. The [publisher platform page](https://play0ad.com/download/) also documents Windows and macOS desktop releases. Their endpoint executable names, install paths, and signing identities remain unreviewed here.

## Endpoint footprint

The manifest installs the native Pyrogenesis engine at /app/bin/pyrogenesis and a launch script at /app/bin/0ad. Prefer pyrogenesis as the process image; the script is launch context only. Confirm the Flatpak ref, installation scope, remote, commit, and process lineage. A process hit is a presence lead, not proof of authorization.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

Multiplayer and content retrieval can contact user-selected peers or community services. A server connection alone cannot distinguish this game from a browser or other client.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [Flathub listing](https://flathub.org/apps/com.play0ad.zeroad) attributes this package to Wildfire Games. The [listed application icon](https://dl.flathub.org/media/com/play0ad/zeroad/8cbbd104ba22d4cca64b172be62cb75d/icons/128x128/com.play0ad.zeroad.png) is a visual identity cue, not an endpoint detector. Publisher attribution on a store listing does not by itself prove that the exact Flatpak ID is vendor controlled. The incorporated entity, founding year, and origin country were not independently established in this package review.

## Analyst notes

Use the exact Flatpak ID com.play0ad.zeroad with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** Multiplayer, mods, and community content introduce external content and communication to a managed endpoint.

**Questions and evidence to request.** Are games and mods permitted? Which multiplayer servers or accounts are approved? Who manages updates and saved game data? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article in the six months before this review was verified for this exact application. This is a coverage statement, not a safety claim.

## Sources

- [Product or publisher homepage](https://play0ad.com/) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/com.play0ad.zeroad) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/com.play0ad.zeroad/blob/master/com.play0ad.zeroad.yaml) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Publisher platform support](https://play0ad.com/download/) (First party; Windows and macOS desktop availability; reviewed 2026-12-28 UTC)
