---
title: Cine
slug: cine
category: media
summary: Play your videos
vendor: Diego Povliuk
website: https://github.com/diegopvlk/Cine
chart_aliases:
- source_type: linux
  source_id: io.github.diegopvlk.Cine
  name: Cine
  identity_source: https://flathub.org/apps/io.github.diegopvlk.Cine
  corroboration_source: https://github.com/flathub/io.github.diegopvlk.Cine/blob/master/io.github.diegopvlk.Cine.json
  scope_note: Exact ranked Flathub io.github.diegopvlk.Cine Linux desktop package; other channels need
    separate endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact io.github.diegopvlk.Cine Flathub desktop Flatpak; other distribution builds may use different
    executable paths.
  source: https://flathub.org/apps/io.github.diegopvlk.Cine
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: python3
      role: Interpreter with required product-specific script-path marker
      source: https://github.com/diegopvlk/Cine/blob/bc651b5c982f2893b027f5ec9ce7063c9ebc9404/src/cine.in
      source_party: first-party
      command_line_marker: /app/bin/cine
      require_marker: true
    paths:
    - value: /app/bin/cine
      role: Meson-installed Python script; command-line marker, not a native image
      source: https://github.com/flathub/io.github.diegopvlk.Cine/blob/master/io.github.diegopvlk.Cine.json
      source_party: third-party
      detect: false
recent_research: []
---

# Cine

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Cine+video+app). The reviewed NVD search returned no exact current CPE for Cine scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/io.github.diegopvlk.Cine) and [package manifest](https://github.com/flathub/io.github.diegopvlk.Cine/blob/master/io.github.diegopvlk.Cine.json) establish the ranked Linux desktop identity. Cine is a Linux video player with an MPV-based playback engine, track selection, subtitles, and picture controls. Its Flatpak builds the upstream Meson source, whose src/meson.build installs the cine launcher in bindir under /app. The manifest also builds media helpers and installs yt-dlp.

## Operating system support

This card covers Linux through the exact Flathub desktop package io.github.diegopvlk.Cine. No additional desktop operating system was established from the sources reviewed for this exact product.

## Endpoint footprint

The manifest builds pinned Meson source. Its src/meson.build installs a generated cine script to /app/bin, and src/cine.in has a Python shebang. Hunt for a python3 process whose command line contains /app/bin/cine. The package also installs yt-dlp and other media helpers, which are not unique Cine selectors. Confirm the installed ref, remote, commit, and process lineage before attributing a hit.

## Network telemetry

The Flatpak grants network access and can play remote media URLs, but no stable application-owned endpoint is established by the manifest. Correlate the cine launch path with media input and any fetch helpers.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [Flathub listing](https://flathub.org/apps/io.github.diegopvlk.Cine) attributes this package to Diego Povliuk. The [listed application icon](https://dl.flathub.org/media/io/github/diegopvlk.Cine/a8195c04659d7ab0e887ffc00a1839ab/icons/128x128/io.github.diegopvlk.Cine.png) is a visual identity cue, not an endpoint detector. Publisher attribution on a store listing does not by itself prove that the exact Flatpak ID is vendor controlled. The incorporated entity, founding year, and origin country were not independently established in this package review.

## Analyst notes

Use the exact Flatpak ID io.github.diegopvlk.Cine with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** The player parses untrusted media and subtitles, with additional codecs and helper components. URL playback can reach unapproved hosts.

**Questions and evidence to request.** Which media sources and formats are allowed? Who updates MPV, subtitle and download helpers? Are media files and URLs subject to scanning and logging? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article in the six months before this review was verified for this exact application. This is a coverage statement, not a safety claim.

## Sources

- [Product or publisher homepage](https://github.com/diegopvlk/Cine) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/io.github.diegopvlk.Cine) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/io.github.diegopvlk.Cine/blob/master/io.github.diegopvlk.Cine.json) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Upstream executable install rule](https://github.com/diegopvlk/Cine/blob/bc651b5c982f2893b027f5ec9ce7063c9ebc9404/src/meson.build) (First party; executable build/install behavior, matched to the manifest source; reviewed 2026-12-28 UTC)
- [Pinned upstream launcher/install rule](https://github.com/diegopvlk/Cine/blob/bc651b5c982f2893b027f5ec9ce7063c9ebc9404/src/cine.in) (First party; process image or interpreter behavior; reviewed 2026-12-28 UTC)
