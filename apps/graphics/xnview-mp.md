---
title: XnView MP
slug: xnview-mp
category: graphics
summary: View, convert and organize your images
vendor: Pierre-e Gougelet
website: https://www.xnview.com/
chart_aliases:
- source_type: linux
  source_id: com.xnview.XnViewMP
  name: XnView MP
  identity_source: https://flathub.org/apps/com.xnview.XnViewMP
  corroboration_source: https://github.com/flathub/com.xnview.XnViewMP/blob/master/com.xnview.XnViewMP.yaml
  scope_note: Exact ranked Flathub com.xnview.XnViewMP Linux desktop package; other channels need separate
    endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact com.xnview.XnViewMP Flathub desktop Flatpak; other distribution builds may use different
    executable paths.
  source: https://flathub.org/apps/com.xnview.XnViewMP
  source_party: third-party
- name: Windows
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://www.xnview.com/en/xnview-mp/
  source_party: first-party
- name: macOS
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://www.xnview.com/en/xnview-mp/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: XnView
      role: Native process image at a product-specific Flatpak path
      source: https://download.xnview.com/versions/XnView_MP/XnView_MP-1.12.4-linux-x64.tgz
      source_party: first-party
    paths:
    - value: /app/XnView/XnView
      role: Native image in the SHA-256 pinned vendor archive copied to this Flatpak path
      source: https://download.xnview.com/versions/XnView_MP/XnView_MP-1.12.4-linux-x64.tgz
      source_party: first-party
      detect: true
    - value: /app/bin/xnview
      role: Symlink to xnview.sh; launch context only
      source: https://github.com/flathub/com.xnview.XnViewMP/blob/master/com.xnview.XnViewMP.yaml
      source_party: third-party
      detect: false
    - value: /app/XnView/xnview.sh
      role: Shell wrapper that execs the native XnView image
      source: https://download.xnview.com/versions/XnView_MP/XnView_MP-1.12.4-linux-x64.tgz
      source_party: first-party
      detect: false
recent_research: []
---

# XnView MP

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:xnview:xnview_mp:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=XnView+MP). NVD names XnView MP, but the indexed versioned entries are historical. Verify the current Flatpak build and the affected version before applying any CVE.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/com.xnview.XnViewMP) and [package manifest](https://github.com/flathub/com.xnview.XnViewMP/blob/master/com.xnview.XnViewMP.yaml) establish the ranked Linux desktop identity. XnView MP is a photo viewer, converter, and organizer supporting many image formats including camera RAW, PDF, HEIC, and PSD. The Flatpak copies the vendor XnView tree into /app/XnView and links its shell launcher to /app/bin/xnview.

## Operating system support

This card covers Linux through the exact Flathub desktop package com.xnview.XnViewMP. The [publisher platform page](https://www.xnview.com/en/xnview-mp/) also documents Windows and macOS desktop releases. Their endpoint executable names, install paths, and signing identities remain unreviewed here.

## Endpoint footprint

The manifest copies the SHA-256 pinned vendor XnView tree to /app/XnView and links /app/bin/xnview to xnview.sh. Inspection of the exact vendor archive shows that script uses /bin/sh and execs /app/XnView/XnView relative to its own directory. The long-lived native image is XnView at /app/XnView/XnView; the symlink and shell script are launch context only. Confirm the installed ref, remote, commit, and process lineage before attributing a hit.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

The reviewed manifest does not grant general network sharing. Local file scans, thumbnails, conversions, and exported files are more useful telemetry than domains for this package.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [publisher contact page](https://www.xnview.com/en/about/) identifies XnSoft developer Pierre-Emmanuel Gougelet and a Reims, France contact address. The Flathub listing abbreviates the developer name. This supports French publisher presence, while an incorporation or founding date was not established. The [listed application icon](https://flathub.org/apps/com.xnview.XnViewMP) is a visual identity cue, not an endpoint selector.

## Analyst notes

Use the exact Flatpak ID com.xnview.XnViewMP with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** Image parsing across many complex formats and access to user files warrants review. The package is distributed from vendor binaries through a community Flatpak manifest.

**Questions and evidence to request.** Which image sources and folders are allowed? Is commercial licensing required for this use? Who owns updates and content scanning? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-28 through 2026-12-28 UTC and associated with the mapped CPE family; checked 2026-12-28T14:02:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific security or malware article in the six months before this review was verified for this exact application. This is a coverage statement, not a safety claim.

## Sources

- [Product or publisher homepage](https://www.xnview.com/) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/com.xnview.XnViewMP) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/com.xnview.XnViewMP/blob/master/com.xnview.XnViewMP.yaml) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Publisher platform support](https://www.xnview.com/en/xnview-mp/) (First party; Windows and macOS desktop availability; reviewed 2026-12-28 UTC)
- [Pinned vendor package](https://download.xnview.com/versions/XnView_MP/XnView_MP-1.12.4-linux-x64.tgz) (First party; process image or interpreter behavior; reviewed 2026-12-28 UTC)
- [XnSoft publisher contact](https://www.xnview.com/en/about/) (First party; developer name and France contact; reviewed 2026-12-28 UTC)
