---
title: Apostrophe
slug: apostrophe
category: productivity
summary: Edit Markdown in style
vendor: Manuel Genovés
website: https://apps.gnome.org/Apostrophe/
chart_aliases:
- source_type: linux
  source_id: org.gnome.gitlab.somas.Apostrophe
  name: Apostrophe
  identity_source: https://flathub.org/apps/org.gnome.gitlab.somas.Apostrophe
  corroboration_source: https://github.com/flathub/org.gnome.gitlab.somas.Apostrophe/blob/master/org.gnome.gitlab.somas.Apostrophe.json
  scope_note: Exact ranked Flathub org.gnome.gitlab.somas.Apostrophe Linux desktop package; other channels
    need separate endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact org.gnome.gitlab.somas.Apostrophe Flathub desktop Flatpak; other distribution builds may
    use different executable paths.
  source: https://flathub.org/apps/org.gnome.gitlab.somas.Apostrophe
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
      source: https://gitlab.gnome.org/World/apostrophe/-/blob/52e56c81792b3927e2850acdc6c83e060b64febb/apostrophe.in
      source_party: first-party
      command_line_marker: /app/bin/apostrophe
      require_marker: true
    paths:
    - value: /app/bin/apostrophe
      role: Meson-installed Python script; command-line marker, not a native image
      source: https://github.com/flathub/org.gnome.gitlab.somas.Apostrophe/blob/master/org.gnome.gitlab.somas.Apostrophe.json
      source_party: third-party
      detect: false
recent_research: []
---

# Apostrophe

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Apostrophe). The reviewed NVD search returned no exact current CPE for Apostrophe scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/org.gnome.gitlab.somas.Apostrophe) and [package manifest](https://github.com/flathub/org.gnome.gitlab.somas.Apostrophe/blob/master/org.gnome.gitlab.somas.Apostrophe.json) establish the ranked Linux desktop identity. Apostrophe is a GNOME distraction-free Markdown editor with live preview and export to document, HTML, and slide formats. The Flatpak builds upstream Meson source, which configures the apostrophe launcher and installs it in bindir under the /app prefix. The package includes Pandoc and Typst for export.

## Operating system support

This card covers Linux through the exact Flathub desktop package org.gnome.gitlab.somas.Apostrophe. No additional desktop operating system was established from the sources reviewed for this exact product.

## Endpoint footprint

The manifest builds pinned Meson source. Its root meson.build installs the configured apostrophe script to /app/bin, and apostrophe.in uses a python3 shebang. Hunt for a python3 process with /app/bin/apostrophe in the command line. Bundled Pandoc and Typst export helpers are not unique Apostrophe selectors. Confirm the installed ref, remote, commit, and process lineage before attributing a hit.

## Network telemetry

The manifest grants network access, although local Markdown editing and export are the main functions. Remote embeds or linked resources can depend on the document and preview context; do not use a generic web destination as presence evidence.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [Flathub listing](https://flathub.org/apps/org.gnome.gitlab.somas.Apostrophe) attributes this package to Manuel Genovés. The [listed application icon](https://dl.flathub.org/media/org/gnome/gitlab.somas.Apostrophe/baebad421be7166f7c9deaf43a1cd2e7/icons/128x128/org.gnome.gitlab.somas.Apostrophe.png) is a visual identity cue, not an endpoint detector. Publisher attribution on a store listing does not by itself prove that the exact Flatpak ID is vendor controlled. The incorporated entity, founding year, and origin country were not independently established in this package review.

## Analyst notes

Use the exact Flatpak ID org.gnome.gitlab.somas.Apostrophe with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** Documents may include confidential text, external embeds, and export dependencies. The package grants host filesystem access and network sharing.

**Questions and evidence to request.** Which folders and document classes may be edited? Are preview links and external resources restricted? Who owns export-tool updates and retention of generated files? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article in the six months before this review was verified for this exact application. This is a coverage statement, not a safety claim.

## Sources

- [Product or publisher homepage](https://apps.gnome.org/Apostrophe/) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.gnome.gitlab.somas.Apostrophe) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/org.gnome.gitlab.somas.Apostrophe/blob/master/org.gnome.gitlab.somas.Apostrophe.json) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Upstream executable install rule](https://gitlab.gnome.org/World/apostrophe/-/blob/52e56c81792b3927e2850acdc6c83e060b64febb/meson.build) (First party; executable build/install behavior, matched to the manifest source; reviewed 2026-12-28 UTC)
- [Pinned upstream launcher/install rule](https://gitlab.gnome.org/World/apostrophe/-/blob/52e56c81792b3927e2850acdc6c83e060b64febb/apostrophe.in) (First party; process image or interpreter behavior; reviewed 2026-12-28 UTC)
