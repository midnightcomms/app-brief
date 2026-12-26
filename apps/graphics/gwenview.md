---
title: Gwenview
slug: gwenview
category: graphics
summary: KDE image viewer with browsing, metadata, rotation, crop, and annotation tools.
vendor: KDE community / KDE e.V.
website: https://apps.kde.org/gwenview/
chart_aliases:
- source_type: linux
  source_id: org.kde.gwenview
  name: Gwenview
  identity_source: https://flathub.org/apps/org.kde.gwenview
  corroboration_source: https://github.com/KDE/gwenview/blob/master/app/CMakeLists.txt
  scope_note: Exact stable Flathub org.kde.gwenview package. Distribution and other release channels need separate
    endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact org.kde.gwenview Flathub desktop Flatpak; other packaging can use different executable paths.
  source: https://flathub.org/apps/org.kde.gwenview
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gwenview
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/org.kde.gwenview/blob/master/org.kde.gwenview.json
      source_party: third-party
    paths:
    - value: /app/bin/gwenview
      role: Upstream CMake builds and installs gwenview to the target bindir
      source: https://github.com/KDE/gwenview/blob/master/app/CMakeLists.txt
      source_party: first-party
    - value: ~/.var/app/org.kde.gwenview/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Gwenview

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Gwenview). The reviewed NVD search returned no exact current CPE for Gwenview scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/org.kde.gwenview) and [exact package manifest](https://github.com/flathub/org.kde.gwenview/blob/master/org.kde.gwenview.json) establish the Linux desktop product identity. Gwenview is KDE’s image viewer and basic editor. It browses folders, reads image metadata, and offers common operations such as rotation, crop, and annotation. The chart identity is the KDE-verified `org.kde.gwenview` Flatpak, distinct from image codecs and the KDE runtime.

## Operating system support

This card covers the **Linux** desktop Flatpak `org.kde.gwenview`. The [package listing](https://flathub.org/apps/org.kde.gwenview) and [manifest](https://github.com/flathub/org.kde.gwenview/blob/master/org.kde.gwenview.json) establish that OS and channel. Other Linux distribution builds may differ. Native Windows and macOS endpoint indicators were not verified for this exact package and are not claimed here.

## Endpoint footprint

The exact manifest declares app ID `org.kde.gwenview` and launch command `gwenview`. Upstream CMake creates and installs a `gwenview` target; the expected Flatpak executable is `/app/bin/gwenview`. Confirm package origin and image path because distro packages will use another prefix. Files under the per-app Flatpak data root are context only. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/org.kde.gwenview/`; that folder is context rather than an executable indicator.

## Network telemetry

Viewing local images requires no vendor network service. Remote files may be opened through KDE file-access components or user-selected URLs, but no product-exclusive domain was found. Correlate any network event to process and remote-file action.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/org.kde.gwenview/blob/master/org.kde.gwenview.json) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

KDE community develops Gwenview; KDE e.V. is a Germany-based nonprofit formed in 1997 according to the KDE timeline. The Gwenview picture/eye style icon and screenshots are on the KDE and Flathub pages. Icon similarity alone is not a package indicator.

## Analyst notes

Use the exact Flatpak ID `org.kde.gwenview` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** Image decoders and metadata parsers process untrusted files. The app can browse and modify user images, potentially including sensitive photos or screenshots.

**Questions and evidence to request.** Identify approved image sources, write access and sharing needs, decoder dependency patching, metadata handling, package channel and update owner, and retention of edited images.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://apps.kde.org/gwenview/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.kde.gwenview) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/org.kde.gwenview/blob/master/org.kde.gwenview.json) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/KDE/gwenview/blob/master/app/CMakeLists.txt) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [KDE community timeline](https://timeline.kde.org/) (First party; KDE e.V. history; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/KDE/gwenview/blob/master/app/CMakeLists.txt) (First party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
