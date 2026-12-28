---
title: MakeMKV
slug: makemkv
category: media
summary: Desktop DVD and Blu-ray reader that preserves disc video, audio, subtitles, chapters, and metadata in Matroska files.
vendor: GuinpinSoft inc
website: https://www.makemkv.com/
chart_aliases:
- source_type: linux
  source_id: com.makemkv.MakeMKV
  name: MakeMKV
  identity_source: https://flathub.org/apps/com.makemkv.MakeMKV
  corroboration_source: https://github.com/flathub/com.makemkv.MakeMKV/blob/master/com.makemkv.MakeMKV.yaml
  scope_note: Exact community-maintained Flathub desktop package; manifest launches makemkv and a 2026 exact-package report observes /app/bin/makemkvcon. The package is not verified or supported by the upstream vendor; verify installed revision and binary paths locally.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: Linux
  scope: Reviewed community-maintained Flathub desktop package com.makemkv.MakeMKV; endpoint selectors below apply only to that Flatpak.
  source: https://flathub.org/api/v2/appstream/com.makemkv.MakeMKV
  source_party: third-party
- name: Windows
  scope: First-party desktop release; Windows image and installed path were not reviewed for this card.
  source: https://www.makemkv.com/download/
  source_party: first-party
- name: macOS
  scope: First-party desktop release; Mac bundle image and installed path were not reviewed for this card.
  source: https://www.makemkv.com/download/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: makemkv
      role: Main GUI command declared by the exact Flatpak manifest
      source: https://github.com/flathub/com.makemkv.MakeMKV/blob/master/com.makemkv.MakeMKV.yaml
      source_party: third-party
    - value: makemkvcon
      role: Disc-processing command observed inside the exact Flatpak package in a 2026 issue
      source: https://github.com/flathub/com.makemkv.MakeMKV/issues/123
      source_party: third-party
    paths:
    - value: /app/bin/makemkvcon
      role: Exact Flatpak-contained disc-processing executable observed in a 2026 v2.0.0 report
      source: https://github.com/flathub/com.makemkv.MakeMKV/issues/123
      source_party: third-party
    - value: /app/bin/makemkv
      role: Main GUI image path derived from the manifest command and its Flatpak /app/bin PATH
      source: https://github.com/flathub/com.makemkv.MakeMKV/blob/master/com.makemkv.MakeMKV.yaml
      source_party: third-party
recent_research: []
---

# MakeMKV

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=MakeMKV). NVD search did not establish an exact CPE for the reviewed MakeMKV product. Similar names and other editions are excluded.

## Application brief

[MakeMKV](https://www.makemkv.com/) reads DVD and Blu-ray discs, including some protected discs, and remuxes selected video, audio, subtitle, chapter, and metadata streams into Matroska files without re-encoding the streams. It can also serve decrypted video to a compatible player. This gives it access to optical drive devices and potentially large local media files. The [Flathub catalog record](https://flathub.org/api/v2/appstream/com.makemkv.MakeMKV) establishes the exact Linux desktop app ID `com.makemkv.MakeMKV`, names GuinpinSoft inc as upstream developer, and lists current version 2.1.0. The [Flathub app page](https://flathub.org/apps/com.makemkv.MakeMKV) explicitly labels this package **community-provided and unverified by GuinpinSoft**; the package's provenance and permissions need separate review from the upstream product.

## Operating system support

The [vendor download page](https://www.makemkv.com/download/) offers MakeMKV for **Windows, macOS, and Linux**. The current vendor page lists Windows x86, x64 and ARM64; macOS Intel and Apple silicon; and Linux x86, amd64, armhf and arm64. This brief's presence selectors cover the specific **Linux Flathub** package only. They do not establish the image path for vendor Windows or macOS installers, or for a source-built Linux installation. The vendor says its macOS build is not Apple-signed; do not treat this as a signer claim about the Flathub package or the Windows executable.

## Endpoint footprint

The [exact Flatpak manifest](https://github.com/flathub/com.makemkv.MakeMKV/blob/master/com.makemkv.MakeMKV.yaml) declares `command: makemkv`, places `/app/bin` on `PATH`, builds `makemkv-oss` from the vendor source archive, and installs `makemkv-bin` with `PREFIX=/app`. This supports `makemkv` as the graphical process name and `/app/bin/makemkv` as its package-derived image path. A [2026 issue for the same app ID](https://github.com/flathub/com.makemkv.MakeMKV/issues/123) records the separate executable `/app/bin/makemkvcon` executing inside the Flathub container for v2.0.0. That is an observed package-specific path, but the current catalog lists v2.1.0; verify the local version before relying on exact path or behavior. The [manifest](https://github.com/flathub/com.makemkv.MakeMKV/blob/master/com.makemkv.MakeMKV.yaml) also grants access to `~/.MakeMKV` and `xdg-videos`. The user folder is configuration context, not a stable process-image selector. A native build may use the same binary names, so require the Flatpak app ID or `/app` package context when possible.

The separately distributed macOS edition has no reviewed process and installed image path in this package-scoped brief.

## Network telemetry

MakeMKV's [vendor description](https://www.makemkv.com/) includes on-demand video streaming, and the [Flatpak manifest](https://github.com/flathub/com.makemkv.MakeMKV/blob/master/com.makemkv.MakeMKV.yaml) grants network access. Neither source establishes a fixed product-exclusive destination domain. Investigate network connections with the owning process, Flatpak ID, stream listener, user action, and destination. A connection to `makemkv.com` alone may be a web visit or update check, so it is not a presence selector here.

## Signing certificates

**GuinpinSoft inc** is the upstream developer name in the Flathub metadata, while the reviewed Flatpak is community-maintained. No current Authenticode signer, Apple Team ID, or Linux package-signing leaf/fingerprint was sampled. The vendor [download page](https://www.makemkv.com/download/) says its macOS build is not signed by Apple; this does not identify a Windows or Flathub signer. Verify executable hashes, Flatpak remote/ref/revision and any other-channel signatures on the endpoint.

## Company and iconography

The product and [Flathub listing](https://flathub.org/apps/com.makemkv.MakeMKV) attribute MakeMKV to **GuinpinSoft inc**. An [independent software directory](https://www.snapfiles.com/publishers/7151001.html) has listed the publisher since April 2012, but that is not an incorporation or founding date. Public sources reviewed here do not establish a reliable legal founding year or country of origin; historical accounts disagree about location. The [Flathub record](https://flathub.org/api/v2/appstream/com.makemkv.MakeMKV) hosts the package icon and screenshots, which show an optical-disc conversion interface. The unverified community package can carry familiar branding, so iconography is not authenticity proof.

## Analyst notes

The app processes untrusted disc structures and ISO images and can access optical devices and video output folders. The [vendor revision history](https://www.makemkv.com/download/) says v2.1.0 fixed v2.0.0 crashes on unprotected discs, incorrect BD+ processing, and a Linux optical-drive hang. A [Flathub issue](https://github.com/flathub/com.makemkv.MakeMKV/issues/123) describes a 2.0.0 segmentation fault on a Blu-ray ISO; it is a reliability report, not evidence of exploitable compromise. Assess disc provenance, installed revision, Flatpak permissions and resulting media-file destinations during investigations.

## TPRM intake considerations

**Potential risk.** The app can read protected media and save decrypted content, which raises licensing and data-handling questions depending on the organization's use and jurisdiction. The Flatpak has device, file, and network permissions, and Flathub says its package is not vendor-verified. Disc/ISO parsing and optional streaming create content and network attack surfaces.

**Questions and evidence to request.** Establish approved business purpose and media rights, authorized installation channel and package maintainer, license terms and key handling, accepted disc and ISO sources, optical-device permissions, permitted output folders and retention, streaming exposure and network controls, update ownership, installed ref/revision, package provenance, security contact, and removal procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:44:38Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware campaign or confirmed security vulnerability affecting the official MakeMKV product or this exact Flathub package was verified in the past six months. The [October 2026 Flathub issue](https://github.com/flathub/com.makemkv.MakeMKV/issues/123) and [December vendor fixes](https://www.makemkv.com/download/) describe reliability defects; they do not establish malicious exploitation.

## Sources

- [Vendor product functions and supported platforms](https://www.makemkv.com/) (First party; product scope; reviewed 2026-12-28 UTC)
- [Vendor download channels, release notes and macOS signing statement](https://www.makemkv.com/download/) (First party; current upstream version; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop identity, publisher label, icon and bundle](https://flathub.org/api/v2/appstream/com.makemkv.MakeMKV) (Third party; exact Linux package; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest, command, build and permissions](https://github.com/flathub/com.makemkv.MakeMKV/blob/master/com.makemkv.MakeMKV.yaml) (Third party; exact Linux package; reviewed 2026-12-28 UTC)
- [Flathub 2.0.0 user report with exact /app/bin/makemkvcon path](https://github.com/flathub/com.makemkv.MakeMKV/issues/123) (Third party; historical exact-package endpoint observation; reviewed 2026-12-28 UTC)
- [Independent publisher directory with first listing date](https://www.snapfiles.com/publishers/7151001.html) (Third party; publisher history, not legal founding; reviewed 2026-12-28 UTC)
