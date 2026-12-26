---
title: Filelight
slug: filelight
category: utilities
summary: KDE disk usage visualizer that scans folders and can delete unneeded files.
vendor: KDE community / KDE e.V.
website: https://apps.kde.org/filelight/
chart_aliases:
- source_type: linux
  source_id: org.kde.filelight
  name: Filelight
  identity_source: https://flathub.org/apps/org.kde.filelight
  corroboration_source: https://github.com/KDE/filelight/blob/master/src/CMakeLists.txt
  scope_note: Exact stable Flathub org.kde.filelight package. Distribution and other release channels need separate
    endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact org.kde.filelight Flathub desktop Flatpak; other packaging can use different executable paths.
  source: https://flathub.org/apps/org.kde.filelight
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: filelight
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/org.kde.filelight/blob/master/org.kde.filelight.json
      source_party: third-party
    paths:
    - value: /app/bin/filelight
      role: Upstream CMake builds and installs filelight to the target bindir
      source: https://github.com/KDE/filelight/blob/master/src/CMakeLists.txt
      source_party: first-party
    - value: ~/.var/app/org.kde.filelight/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Filelight

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Filelight). The reviewed NVD search returned no exact current CPE for Filelight scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/org.kde.filelight) and [exact package manifest](https://github.com/flathub/org.kde.filelight/blob/master/org.kde.filelight.json) establish the Linux desktop product identity. Filelight scans local, removable, or remote folders and displays disk usage as concentric rings. The Flathub page also describes viewing file details and deleting files from the visualization. The exact ranked package is KDE-verified `org.kde.filelight`, not a general storage-monitoring service.

## Operating system support

This card covers the **Linux** desktop Flatpak `org.kde.filelight`. The [package listing](https://flathub.org/apps/org.kde.filelight) and [manifest](https://github.com/flathub/org.kde.filelight/blob/master/org.kde.filelight.json) establish that OS and channel. Other Linux distribution builds may differ. Native Windows and macOS endpoint indicators were not verified for this exact package and are not claimed here.

## Endpoint footprint

The current exact manifest declares `org.kde.filelight`, KDE runtime, and command `filelight`. Flatpak’s command resolves from the application prefix, so `/app/bin/filelight` is the expected launch image. Verify the path and installed ref before declaring presence because distribution packages can use `/usr/bin/filelight` and unrelated files may share the short name. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/org.kde.filelight/`; that folder is context rather than an executable indicator.

## Network telemetry

Scanning remote-mounted folders can cause file-server access, but the package does not identify a vendor cloud endpoint. Filelight itself may enumerate an existing mount while the network client or kernel transport appears elsewhere. Correlate remote mount, process, and user action.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/org.kde.filelight/blob/master/org.kde.filelight.json) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

KDE community maintains Filelight; KDE e.V. is a Germany-based nonprofit formed in 1997 according to the KDE timeline. The product’s concentric-ring disk icon and screenshots are visible on KDE and Flathub pages.

## Analyst notes

Use the exact Flatpak ID `org.kde.filelight` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** The app can inventory directory names and sizes and delete files, including on remote or removable storage. The file tree may reveal confidential project names even without reading content.

**Questions and evidence to request.** Define permitted scan roots, deletion privileges, remote-mount access, logging of file operations, package channel, update owner, and recovery steps for accidental deletion.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://apps.kde.org/filelight/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.kde.filelight) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/org.kde.filelight/blob/master/org.kde.filelight.json) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://invent.kde.org/utilities/filelight) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [KDE community timeline](https://timeline.kde.org/) (First party; KDE e.V. history; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/KDE/filelight/blob/master/src/CMakeLists.txt) (First party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
