---
title: GNOME Fonts
slug: gnome-font-viewer
category: utilities
summary: Linux desktop font previewer and installer for local typeface files and installed fonts.
vendor: The GNOME Project
website: https://apps.gnome.org/FontViewer/
chart_aliases:
- source_type: linux
  source_id: org.gnome.font-viewer
  name: Fonts
  identity_source: https://flathub.org/apps/org.gnome.font-viewer
  corroboration_source: https://apps.gnome.org/FontViewer/
  scope_note: GNOME's app page calls it Fonts while the Flathub identity and executable are org.gnome.font-viewer and gnome-font-viewer.
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Linux
  scope: Exact org.gnome.font-viewer Flathub package; other distribution builds can have different image paths.
  source: https://flathub.org/apps/org.gnome.font-viewer
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gnome-font-viewer
      role: Exact command declared by the reviewed org.gnome.font-viewer Flatpak manifest
      source: https://github.com/flathub/org.gnome.font-viewer/blob/master/org.gnome.font-viewer.json
      source_party: third-party
    paths:
    - value: /app/bin/gnome-font-viewer
      role: Flatpak application command from the Meson-installed GNOME package
      source: https://github.com/flathub/org.gnome.font-viewer/blob/master/org.gnome.font-viewer.json
      source_party: third-party
    - value: ~/.var/app/org.gnome.font-viewer/
      role: Flatpak per-app data directory, not an image path
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# GNOME Fonts

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:gnome:gnome-font-viewer:3.34.0:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=gnome-font-viewer). Historical family identity only; NVD's versioned entries stop at 3.34.0 while the reviewed Flathub manifest builds 50.0.

## Application brief

[GNOME Fonts](https://apps.gnome.org/FontViewer/) previews installed typefaces and opens a font file so a user can inspect it before installing it into their account. The exact [Flathub application `org.gnome.font-viewer`](https://flathub.org/apps/org.gnome.font-viewer) builds the upstream `gnome-font-viewer` source. It is a local font-file parser and installer rather than a network font service. Typeface metadata and the rendered glyph preview are the most relevant inputs when investigating suspicious execution.

## Operating system support

This card covers the **Linux** desktop Flatpak. The [GNOME product page](https://apps.gnome.org/FontViewer/) links the Flathub package. No native Windows or macOS release for this exact GNOME application was established; similarly named font viewers are separate products.

## Endpoint footprint

The [Flatpak manifest](https://github.com/flathub/org.gnome.font-viewer/blob/master/org.gnome.font-viewer.json) declares app ID `org.gnome.font-viewer`, command `gnome-font-viewer`, and a Meson build of upstream version 50.0. `/app/bin/gnome-font-viewer` is the launch image inside this package. The manifest grants `xdg-data/fonts:create`, allowing installation into the user's font collection, and desktop display/portal access. The per-app data root is context only; Flatpak remotes and package commits should be checked when attributing an endpoint event.

## Network telemetry

The reviewed manifest does not grant `--share=network`. Normal font preview and installation are local actions, so this card has no network indicator and no network-only detection. If traffic appears near a font-preview event, determine which process created it before attributing it to GNOME Fonts.

## Signing certificates

The GNOME project and Flathub app ID identify the source package but do not constitute an observed executable signing certificate. No current leaf signer, serial, or fingerprint was verified for the installed Flatpak. Validate the configured Flatpak remote, installed commit, and package provenance independently.

## Company and iconography

The [GNOME app page](https://apps.gnome.org/FontViewer/) identifies the community project and displays the stylized letterform/font icon. GNOME is an open-source project; its project history and country are recorded in the catalog's publisher facts and must not be read as the incorporation date of a standalone GNOME Fonts company. GNOME Fonts also differs from the operating system's generic font service.

## Analyst notes

The `gnome-font-viewer` basename is strongest with `/app/bin/gnome-font-viewer` and Flatpak ID `org.gnome.font-viewer`. A user may launch it by double-clicking a downloaded TTF/OTF file. Investigate that file's origin and hash alongside the process; the process alone does not establish a malicious font or exploitation.

## TPRM intake considerations

**Potential risk.** Font files are untrusted binary inputs to a parser. An older [GNOME Font Viewer 3.34.0 vulnerability](https://nvd.nist.gov/vuln/detail/CVE-2020-37011), published in January 2026, illustrates why font provenance and patch level matter, though it does not prove version 50.0 is affected. Installing fonts into a user profile can also persist unapproved assets and affect downstream document rendering.

**Questions and evidence to request.** Confirm approved package source and installed revision, policy for opening external font files, user-font install permissions, sandbox configuration, patch cadence for GNOME Fonts and FreeType/fontconfig dependencies, vulnerability reporting, rollback support, and cleanup of installed fonts at offboarding.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-10 through 2026-12-10 UTC and associated with the mapped CPE family; checked 2026-12-10T14:05:41Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific security or malware research published in the six-month window was verified. The historical font-file parsing advisory is outside that window and is linked above for intake context.

## Sources

- [GNOME Fonts product and icon](https://apps.gnome.org/FontViewer/) (First party; reviewed 2026-12-10 UTC)
- [Exact Flathub package](https://flathub.org/apps/org.gnome.font-viewer) (Third party; reviewed 2026-12-10 UTC)
- [Flathub manifest, command, permissions, and source revision](https://github.com/flathub/org.gnome.font-viewer/blob/master/org.gnome.font-viewer.json) (Third party; reviewed 2026-12-10 UTC)
- [NVD GNOME Font Viewer CPE family](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=gnome-font-viewer) (Third party; reviewed 2026-12-10 UTC)
- [NVD GNOME Font Viewer CVE search](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=gnome-font-viewer) (Third party; reviewed 2026-12-10 UTC)
- [Historical font parser advisory CVE-2020-37011](https://nvd.nist.gov/vuln/detail/CVE-2020-37011) (Third party; reviewed 2026-12-10 UTC)
