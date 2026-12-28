---
title: LosslessCut
slug: losslesscut
category: media
summary: Losslessly trim audio and video
vendor: Mikael Finstad
website: https://losslesscut.app/
chart_aliases:
- source_type: linux
  source_id: no.mifi.losslesscut
  name: LosslessCut
  identity_source: https://flathub.org/apps/no.mifi.losslesscut
  corroboration_source: https://github.com/flathub/no.mifi.losslesscut/blob/master/no.mifi.losslesscut.yaml
  scope_note: Exact ranked Flathub no.mifi.losslesscut Linux desktop package; other channels need separate
    endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact no.mifi.losslesscut Flathub desktop Flatpak; other distribution builds may use different
    executable paths.
  source: https://flathub.org/apps/no.mifi.losslesscut
  source_party: third-party
- name: Windows
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://losslesscut.app/docs/requirements
  source_party: first-party
- name: macOS
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://losslesscut.app/docs/requirements
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: losslesscut
      role: Native executable image
      source: https://github.com/flathub/no.mifi.losslesscut/blob/master/no.mifi.losslesscut.yaml
      source_party: third-party
    paths:
    - value: /app/lossless-cut/losslesscut
      role: Exact installed executable path for this Flatpak
      source: https://github.com/flathub/no.mifi.losslesscut/blob/master/no.mifi.losslesscut.yaml
      source_party: third-party
    - value: /app/bin/run.sh
      role: Package launcher or supporting launch script; context only
      source: https://github.com/flathub/no.mifi.losslesscut/blob/master/no.mifi.losslesscut.yaml
      source_party: third-party
      detect: false
recent_research:
- title: LosslessCut v3.70.0 release notes
  url: https://github.com/mifi/lossless-cut/releases/tag/v3.70.0
  published_utc: '2026-10-19'
  scope_note: Publisher release notes describe HTTP API browser-origin restrictions, Electron hardening,
    and an FFmpeg update. The ranked Flatpak lists application version 3.69.0; compare its bundled components
    before asserting affectedness.
---

# LosslessCut

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LosslessCut). The reviewed NVD search returned no exact current CPE for LosslessCut scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/no.mifi.losslesscut) and [package manifest](https://github.com/flathub/no.mifi.losslesscut/blob/master/no.mifi.losslesscut.yaml) establish the ranked Linux desktop identity. LosslessCut is a media trimming application that uses direct stream copy where possible to avoid re-encoding. This Flatpak packages an Electron binary under /app/lossless-cut and includes ffmpeg and ffprobe resources. Its generated launcher invokes the packaged native binary through zypak-wrapper.

## Operating system support

This card covers Linux through the exact Flathub desktop package no.mifi.losslesscut. The [publisher platform page](https://losslesscut.app/docs/requirements) also documents Windows and macOS desktop releases. Their endpoint executable names, install paths, and signing identities remain unreviewed here.

## Endpoint footprint

The manifest copies the packed Electron distribution into /app/lossless-cut, then generates /app/bin/run.sh with a zypak-wrapper invocation of /app/lossless-cut/losslesscut. The native-image selector is losslesscut at that exact path. Confirm the Flatpak ref, installation scope, remote, commit, and process lineage. A process hit is a presence lead, not proof of authorization.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

The reviewed manifest does not grant network sharing. Local media import, ffmpeg child execution, and output files are the primary telemetry for this package.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [Flathub listing](https://flathub.org/apps/no.mifi.losslesscut) attributes this package to Mikael Finstad. The [listed application icon](https://dl.flathub.org/media/no/mifi/losslesscut/c8be0bbab09e48dcf2b3a160d15efe89/icons/128x128/no.mifi.losslesscut.png) is a visual identity cue, not an endpoint detector. Publisher attribution on a store listing does not by itself prove that the exact Flatpak ID is vendor controlled. The incorporated entity, founding year, and origin country were not independently established in this package review.

## Analyst notes

Use the exact Flatpak ID no.mifi.losslesscut with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** Parsing externally supplied audio and video files can expose media-processing components. Output and source files may contain sensitive recordings. The exact Flathub listing reports 3.69.0, while upstream 3.70.0 release notes describe HTTP API and Electron hardening. Review the installed package and component versions before assessing exposure.

**Questions and evidence to request.** What media sources and storage locations are allowed? Are ffmpeg components updated with the application? What retention and deletion policy applies to edited recordings? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-28 through 2026-12-28 UTC and mention this product explicitly; checked 2026-12-28T14:02:43Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-19352](https://nvd.nist.gov/vuln/detail/CVE-2026-19352) | 2026-08-09 | A vulnerability was determined in mifi lossless-cut up to 3.69.0. Affected by this issue is some unknown functionality of the file src/main/httpServer.ts of the component Built-in HTTP API Service. Executing a manipulation can lead to server-side request forgery. The attack requires access to the local network. This attack is characterized by high… | 1.3 (v4.0, LOW) |

## Threat intelligence and security research

- [LosslessCut v3.70.0 release notes](https://github.com/mifi/lossless-cut/releases/tag/v3.70.0) (2026-10-19; first party). Publisher release notes describe HTTP API browser-origin restrictions, Electron hardening, and an FFmpeg update. The ranked Flatpak lists application version 3.69.0; compare its bundled components before asserting affectedness.

## Sources

- [Product or publisher homepage](https://losslesscut.app/) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/no.mifi.losslesscut) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/no.mifi.losslesscut/blob/master/no.mifi.losslesscut.yaml) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Publisher platform support](https://losslesscut.app/docs/requirements) (First party; Windows and macOS desktop availability; reviewed 2026-12-28 UTC)
- [Publisher release notes: LosslessCut v3.70.0 release notes](https://github.com/mifi/lossless-cut/releases/tag/v3.70.0) (First party; scoped security finding; reviewed 2026-12-28 UTC)
