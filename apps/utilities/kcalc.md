---
title: KCalc
slug: kcalc
category: utilities
summary: KDE scientific calculator with statistics, logic, precision, and result history.
vendor: KDE community / KDE e.V.
website: https://apps.kde.org/kcalc/
chart_aliases:
- source_type: linux
  source_id: org.kde.kcalc
  name: KCalc
  identity_source: https://flathub.org/apps/org.kde.kcalc
  corroboration_source: https://github.com/KDE/kcalc/blob/master/CMakeLists.txt
  scope_note: Exact stable Flathub org.kde.kcalc package. Distribution and other release channels need separate
    endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact org.kde.kcalc Flathub desktop Flatpak; other packaging can use different executable paths.
  source: https://flathub.org/apps/org.kde.kcalc
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: kcalc
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/org.kde.kcalc/blob/master/org.kde.kcalc.json
      source_party: third-party
    paths:
    - value: /app/bin/kcalc
      role: Upstream CMake installs the kcalc target to the target bindir
      source: https://github.com/KDE/kcalc/blob/master/CMakeLists.txt
      source_party: first-party
    - value: ~/.var/app/org.kde.kcalc/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# KCalc

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=KCalc). The reviewed NVD search returned no exact current CPE for KCalc scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/org.kde.kcalc) and [exact package manifest](https://github.com/flathub/org.kde.kcalc/blob/master/org.kde.kcalc.json) establish the Linux desktop product identity. KCalc is KDE’s graphical scientific calculator. It supports trigonometric, statistical, and logical calculations, user-defined precision, result recall, and copy/paste. The exact chart identity is the KDE-verified `org.kde.kcalc` Flatpak rather than another desktop calculator.

## Operating system support

This card covers the **Linux** desktop Flatpak `org.kde.kcalc`. The [package listing](https://flathub.org/apps/org.kde.kcalc) and [manifest](https://github.com/flathub/org.kde.kcalc/blob/master/org.kde.kcalc.json) establish that OS and channel. Other Linux distribution builds may differ. Native Windows and macOS endpoint indicators were not verified for this exact package and are not claimed here.

## Endpoint footprint

The current manifest declares `org.kde.kcalc`, command `kcalc`, and a CMake build of the KCalc application. Under the Flatpak app prefix, `/app/bin/kcalc` is the expected launch image. Because the process name is short, confirm image path and exact installed Flatpak ref, especially when distinguishing distribution packages. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/org.kde.kcalc/`; that folder is context rather than an executable indicator.

## Network telemetry

The manifest does not grant shared network access and the calculation workflow is local. No exclusive product network destination was established. Any outbound event needs independent process attribution.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/org.kde.kcalc/blob/master/org.kde.kcalc.json) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

KDE community develops KCalc, and KDE e.V. is a Germany-based nonprofit formed in 1997 according to the KDE timeline. Its calculator icon and screenshots appear in the KDE and Flathub catalogs.

## Analyst notes

Use the exact Flatpak ID `org.kde.kcalc` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** The app has little direct network exposure, but users can paste sensitive financial or engineering figures into its display or clipboard.

**Questions and evidence to request.** Confirm package provenance and update owner, clipboard policy for sensitive calculations, permitted desktop environment, software inventory method, and removal procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://apps.kde.org/kcalc/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.kde.kcalc) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/org.kde.kcalc/blob/master/org.kde.kcalc.json) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://invent.kde.org/utilities/kcalc) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [KDE community timeline](https://timeline.kde.org/) (First party; KDE e.V. history; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/KDE/kcalc/blob/master/CMakeLists.txt) (First party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
