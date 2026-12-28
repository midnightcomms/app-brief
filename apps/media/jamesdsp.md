---
title: JamesDSP
slug: jamesdsp
category: media
summary: Open-source audio effect processor for Pipewire
vendor: Tim Schneeberger
website: https://github.com/Audio4Linux/JDSP4Linux
chart_aliases:
- source_type: linux
  source_id: me.timschneeberger.jdsp4linux
  name: JamesDSP
  identity_source: https://flathub.org/apps/me.timschneeberger.jdsp4linux
  corroboration_source: https://github.com/flathub/me.timschneeberger.jdsp4linux/blob/master/me.timschneeberger.jdsp4linux.yaml
  scope_note: Exact ranked Flathub me.timschneeberger.jdsp4linux Linux desktop package; other channels
    need separate endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact me.timschneeberger.jdsp4linux Flathub desktop Flatpak; other distribution builds may use
    different executable paths.
  source: https://flathub.org/apps/me.timschneeberger.jdsp4linux
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: jamesdsp
      role: Native executable image
      source: https://github.com/Audio4Linux/JDSP4Linux/blob/b585084bee22fcd1f07580d5be76a176a0b595ec/src/src.pro
      source_party: first-party
    paths:
    - value: /app/bin/jamesdsp
      role: Exact installed executable path for this Flatpak
      source: https://github.com/Audio4Linux/JDSP4Linux/blob/b585084bee22fcd1f07580d5be76a176a0b595ec/src/src.pro
      source_party: first-party
recent_research: []
---

# JamesDSP

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=JamesDSP). The reviewed NVD search returned no exact current CPE for JamesDSP scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/me.timschneeberger.jdsp4linux) and [package manifest](https://github.com/flathub/me.timschneeberger.jdsp4linux/blob/master/me.timschneeberger.jdsp4linux.yaml) establish the ranked Linux desktop identity. JamesDSP is a PipeWire audio-effect processor ported from an Android project. The exact Flathub manifest builds the pinned upstream qmake project, where TARGET is jamesdsp and the install target is BINDIR under PREFIX. The declared Flatpak command is jamesdsp.

## Operating system support

This card covers Linux through the exact Flathub desktop package me.timschneeberger.jdsp4linux. No additional desktop operating system was established from the sources reviewed for this exact product.

## Endpoint footprint

The Flatpak manifest declares jamesdsp and builds the pinned qmake project. Its src/src.pro sets TARGET to jamesdsp and installs that target to BINDIR under PREFIX; [Flatpak's standard build systems](https://docs.flatpak.org/en/latest/manifests.html#supported-build-systems) set the application installation prefix to /app, producing /app/bin/jamesdsp. This is a build-rule-derived path, not an observation of an installed package. Confirm the path against an installed package before expanding to non-Flatpak Linux builds. Confirm the Flatpak ref, installation scope, remote, commit, and process lineage. A process hit is a presence lead, not proof of authorization.

## Network telemetry

The manifest grants network sharing, but its principal activity is local PipeWire audio processing. No fixed remote service hostname was established; use the package ref and process path to identify local presence.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [Flathub listing](https://flathub.org/apps/me.timschneeberger.jdsp4linux) attributes this package to Tim Schneeberger. The [listed application icon](https://dl.flathub.org/media/me/timschneeberger/jdsp4linux/3a041701932b73db42f4cb3f31959896/icons/128x128/me.timschneeberger.jdsp4linux.png) is a visual identity cue, not an endpoint detector. Publisher attribution on a store listing does not by itself prove that the exact Flatpak ID is vendor controlled. The incorporated entity, founding year, and origin country were not independently established in this package review.

## Analyst notes

Use the exact Flatpak ID me.timschneeberger.jdsp4linux with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** System audio processing can access or alter local audio streams and may affect recording or conferencing behavior. Review PipeWire permissions and update ownership.

**Questions and evidence to request.** Why is audio processing needed on this endpoint? Which streams can it affect? Who manages presets, updates, and troubleshooting for calls and recordings? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article in the six months before this review was verified for this exact application. This is a coverage statement, not a safety claim.

## Sources

- [Product or publisher homepage](https://github.com/Audio4Linux/JDSP4Linux) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/me.timschneeberger.jdsp4linux) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/me.timschneeberger.jdsp4linux/blob/master/me.timschneeberger.jdsp4linux.yaml) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Upstream executable install rule](https://github.com/Audio4Linux/JDSP4Linux/blob/b585084bee22fcd1f07580d5be76a176a0b595ec/src/src.pro) (First party; executable build/install behavior, matched to the manifest source; reviewed 2026-12-28 UTC)
- [Flatpak manifest build-system documentation](https://docs.flatpak.org/en/latest/manifests.html#supported-build-systems) (Third party; application installation prefix behavior; reviewed 2026-12-28 UTC)
