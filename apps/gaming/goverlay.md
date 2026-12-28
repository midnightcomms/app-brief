---
title: Goverlay
slug: goverlay
category: gaming
summary: Configure gaming overlays
vendor: Benjamim Gois
website: https://github.com/benjamimgois/goverlay
chart_aliases:
- source_type: linux
  source_id: io.github.benjamimgois.goverlay
  name: Goverlay
  identity_source: https://flathub.org/apps/io.github.benjamimgois.goverlay
  corroboration_source: https://github.com/flathub/io.github.benjamimgois.goverlay/blob/master/io.github.benjamimgois.goverlay.yml
  scope_note: Exact ranked Flathub io.github.benjamimgois.goverlay Linux desktop package; other channels
    need separate endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact io.github.benjamimgois.goverlay Flathub desktop Flatpak; other distribution builds may
    use different executable paths.
  source: https://flathub.org/apps/io.github.benjamimgois.goverlay
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: goverlay
      role: Native executable image
      source: https://github.com/benjamimgois/goverlay/blob/c1fa038356e991d2032b51220ac1d1ea278df217/Makefile
      source_party: first-party
    paths:
    - value: /app/libexec/goverlay
      role: Exact installed executable path for this Flatpak
      source: https://github.com/benjamimgois/goverlay/blob/c1fa038356e991d2032b51220ac1d1ea278df217/Makefile
      source_party: first-party
    - value: /app/bin/goverlay
      role: Package launcher or supporting launch script; context only
      source: https://github.com/flathub/io.github.benjamimgois.goverlay/blob/master/io.github.benjamimgois.goverlay.yml
      source_party: third-party
      detect: false
recent_research: []
---

# Goverlay

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Goverlay). The reviewed NVD search returned no exact current CPE for Goverlay scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/io.github.benjamimgois.goverlay) and [package manifest](https://github.com/flathub/io.github.benjamimgois.goverlay/blob/master/io.github.benjamimgois.goverlay.yml) establish the ranked Linux desktop identity. Goverlay is a Linux graphics configuration front end for MangoHud, vkBasalt, and related game overlay or scaling tools. Its install Makefile places the native goverlay program in /app/libexec and a launcher under /app/bin. Its Flatpak also installs the bgmod helper.

## Operating system support

This card covers Linux through the exact Flathub desktop package io.github.benjamimgois.goverlay. No additional desktop operating system was established from the sources reviewed for this exact product.

## Endpoint footprint

The manifest runs make install prefix=/app. The upstream Makefile installs the native goverlay binary to /app/libexec/goverlay and a launch script to /app/bin/goverlay. Prefer the native image and path; the wrapper is context only. Confirm the Flatpak ref, installation scope, remote, commit, and process lineage. A process hit is a presence lead, not proof of authorization.

## Network telemetry

The Flatpak grants network access, but no fixed product endpoint is established by the reviewed manifest. Look for the Flatpak ID, native process, helper execution, and game-specific context.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [Flathub listing](https://flathub.org/apps/io.github.benjamimgois.goverlay) attributes this package to Benjamim Gois. The [listed application icon](https://dl.flathub.org/media/io/github/benjamimgois.goverlay/1d6150782495df97eb8c2c79ba7ea238/icons/128x128/io.github.benjamimgois.goverlay.png) is a visual identity cue, not an endpoint detector. Publisher attribution on a store listing does not by itself prove that the exact Flatpak ID is vendor controlled. The incorporated entity, founding year, and origin country were not independently established in this package review.

## Analyst notes

Use the exact Flatpak ID io.github.benjamimgois.goverlay with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** Overlay configuration can modify gaming graphics behavior and spawn helpers. Review its need on managed endpoints and what game telemetry or overlays are permitted.

**Questions and evidence to request.** Which games and overlays are authorized? Who controls helper updates and configurations? Is performance telemetry or capture covered by policy? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article in the six months before this review was verified for this exact application. This is a coverage statement, not a safety claim.

## Sources

- [Product or publisher homepage](https://github.com/benjamimgois/goverlay) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/io.github.benjamimgois.goverlay) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/io.github.benjamimgois.goverlay/blob/master/io.github.benjamimgois.goverlay.yml) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Upstream executable install rule](https://github.com/benjamimgois/goverlay/blob/c1fa038356e991d2032b51220ac1d1ea278df217/Makefile) (First party; executable build/install behavior, matched to the manifest source; reviewed 2026-12-28 UTC)
