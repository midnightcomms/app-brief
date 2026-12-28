---
title: osu!
slug: osu
category: gaming
summary: Rhythm is just a *click* away!
vendor: ppy Pty Ltd
website: https://osu.ppy.sh
chart_aliases:
- source_type: linux
  source_id: sh.ppy.osu
  name: osu!
  identity_source: https://flathub.org/apps/sh.ppy.osu
  corroboration_source: https://github.com/flathub/sh.ppy.osu/blob/master/sh.ppy.osu.yaml
  scope_note: Exact ranked Flathub sh.ppy.osu Linux desktop package; other channels need separate endpoint
    review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact sh.ppy.osu Flathub desktop Flatpak; other distribution builds may use different executable
    paths.
  source: https://flathub.org/apps/sh.ppy.osu
  source_party: third-party
- name: Windows
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://github.com/ppy/osu/blob/master/README.md
  source_party: first-party
- name: macOS
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://github.com/ppy/osu/blob/master/README.md
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: osu!
      role: Native executable image
      source: https://github.com/flathub/sh.ppy.osu/blob/master/sh.ppy.osu.yaml
      source_party: third-party
    paths:
    - value: /app/bin/osu!
      role: Exact installed executable path for this Flatpak
      source: https://github.com/flathub/sh.ppy.osu/blob/master/sh.ppy.osu.yaml
      source_party: third-party
    - value: /app/bin/start-osu
      role: Package launcher or supporting launch script; context only
      source: https://github.com/flathub/sh.ppy.osu/blob/master/sh.ppy.osu.yaml
      source_party: third-party
      detect: false
recent_research: []
---

# osu!

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=osu%21). The reviewed NVD search returned no exact current CPE for osu! scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/sh.ppy.osu) and [package manifest](https://github.com/flathub/sh.ppy.osu/blob/master/sh.ppy.osu.yaml) establish the ranked Linux desktop identity. osu! is a rhythm game with online accounts, beatmaps, and multiplayer. This unofficial Flatpak extracts the upstream AppImage into /app/bin and installs start-osu, whose script executes the packaged osu! binary.

## Operating system support

This card covers Linux through the exact Flathub desktop package sh.ppy.osu. The [publisher platform page](https://github.com/ppy/osu/blob/master/README.md) also documents Windows and macOS desktop releases. Their endpoint executable names, install paths, and signing identities remain unreviewed here.

## Endpoint footprint

The manifest extracts the upstream AppImage into /app/bin and installs /app/bin/start-osu. The start-osu script explicitly execs /app/bin/osu!, making osu! the native-image selector for this package. Confirm the Flatpak ref, installation scope, remote, commit, and process lineage. A process hit is a presence lead, not proof of authorization.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

Account sign-in, multiplayer, beatmap downloads, and community content can contact osu! services and content hosts. Use the package identity and process with any network events.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [osu! privacy policy](https://osu.ppy.sh/legal/en/Privacy) identifies ppy Pty Ltd as the Australian entity operating the service. The ranked Flatpak is explicitly described as unofficial, so package publisher identity and game-company identity must be kept separate. The [listed osu! icon](https://flathub.org/apps/sh.ppy.osu) is visual branding, not an endpoint detector. An exact company incorporation year was not established.

## Analyst notes

Use the exact Flatpak ID sh.ppy.osu with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** Community-supplied beatmaps, account use, downloads, and an unofficial packaging channel are relevant to endpoint policy.

**Questions and evidence to request.** Are gaming and public accounts approved on this device? Which community content and download locations are allowed? Who updates the unofficial Flatpak? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article in the six months before this review was verified for this exact application. This is a coverage statement, not a safety claim.

## Sources

- [Product or publisher homepage](https://osu.ppy.sh) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/sh.ppy.osu) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/sh.ppy.osu/blob/master/sh.ppy.osu.yaml) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Publisher platform support](https://github.com/ppy/osu/blob/master/README.md) (First party; Windows and macOS desktop availability; reviewed 2026-12-28 UTC)
- [osu! privacy policy](https://osu.ppy.sh/legal/en/Privacy) (First party; Australian operating entity; reviewed 2026-12-28 UTC)
