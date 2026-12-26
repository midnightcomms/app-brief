---
title: KolourPaint
slug: kolourpaint
category: graphics
summary: KDE raster paint and simple image editing application.
vendor: KDE community / KDE e.V.
website: https://apps.kde.org/kolourpaint/
chart_aliases:
- source_type: linux
  source_id: org.kde.kolourpaint
  name: KolourPaint
  identity_source: https://flathub.org/apps/org.kde.kolourpaint
  corroboration_source: https://github.com/KDE/kolourpaint/blob/master/CMakeLists.txt
  scope_note: Exact stable Flathub org.kde.kolourpaint package. Distribution and other release channels need separate
    endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact org.kde.kolourpaint Flathub desktop Flatpak; other packaging can use different executable paths.
  source: https://flathub.org/apps/org.kde.kolourpaint
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: kolourpaint
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/org.kde.kolourpaint/blob/master/org.kde.kolourpaint.json
      source_party: third-party
    paths:
    - value: /app/bin/kolourpaint
      role: Upstream CMake installs the kolourpaint target to the target bindir
      source: https://github.com/KDE/kolourpaint/blob/master/CMakeLists.txt
      source_party: first-party
    - value: ~/.var/app/org.kde.kolourpaint/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# KolourPaint

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=KolourPaint). The reviewed NVD search returned no exact current CPE for KolourPaint scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/org.kde.kolourpaint) and [exact package manifest](https://github.com/flathub/org.kde.kolourpaint/blob/master/org.kde.kolourpaint.json) establish the Linux desktop product identity. KolourPaint creates and edits raster images with shapes, text, selections, color picking, rotation, and basic effects. The exact ranked package is KDE-verified `org.kde.kolourpaint`, not a general image codec or another paint app.

## Operating system support

This card covers the **Linux** desktop Flatpak `org.kde.kolourpaint`. The [package listing](https://flathub.org/apps/org.kde.kolourpaint) and [manifest](https://github.com/flathub/org.kde.kolourpaint/blob/master/org.kde.kolourpaint.json) establish that OS and channel. Other Linux distribution builds may differ. Native Windows and macOS endpoint indicators were not verified for this exact package and are not claimed here.

## Endpoint footprint

The current Flathub manifest declares `org.kde.kolourpaint` and command `kolourpaint` and builds the upstream KDE project. The expected app image is `/app/bin/kolourpaint` in this Flatpak. Correlate the process and path with the installed ref; a distribution build may instead use `/usr/bin/kolourpaint`. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/org.kde.kolourpaint/`; that folder is context rather than an executable indicator.

## Network telemetry

Image editing is local and the package does not establish a unique product cloud endpoint. Files may originate from shared drives or later be uploaded by another client; attribute those transfers to the actual process.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/org.kde.kolourpaint/blob/master/org.kde.kolourpaint.json) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

KDE community develops KolourPaint, and KDE e.V. is a Germany-based nonprofit formed in 1997 according to the KDE timeline. Flathub and KDE show its paint palette icon and editor screenshot.

## Analyst notes

Use the exact Flatpak ID `org.kde.kolourpaint` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** The app can open and save sensitive screenshots or diagrams. Image formats exercise decoders, and broad file access may reach confidential directories if the user selects them.

**Questions and evidence to request.** Identify permitted image sources, file access and output locations, metadata handling, decoder dependency patching, package provenance, update owner, and retention of edited screenshots.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://apps.kde.org/kolourpaint/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.kde.kolourpaint) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/org.kde.kolourpaint/blob/master/org.kde.kolourpaint.json) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/KDE/kolourpaint) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [KDE community timeline](https://timeline.kde.org/) (First party; KDE e.V. history; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/KDE/kolourpaint/blob/master/CMakeLists.txt) (First party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
