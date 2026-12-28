---
title: Pixea
slug: pixea
category: graphics
summary: Native macOS image viewer and editor for local photo collections, video previews, and format conversion.
vendor: ImageTasks Inc
website: https://www.imagetasks.com/pixea/
chart_aliases:
- source_type: macos
  source_id: '1507782672'
  name: Pixea
  identity_source: https://apps.apple.com/cz/app/pixea/id1507782672
  corroboration_source: https://www.imagetasks.com/pixea/privacy/
  scope_note: First-party privacy page links exact Mac App Store ID; Apple lookup and a third-party inspected bundle share imagetasks.Pixea. The observed executable metadata is from older version 6.0; confirm current v8 image and signer.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 1507782672, bundle imagetasks.Pixea, current listing minimum macOS 11.0.
  source: https://itunes.apple.com/lookup?id=1507782672&country=us
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Pixea
      role: Main image named by inspected CFBundleExecutable for the exact Apple bundle ID
      source: https://doesitarm.com/app/pixea
      source_party: third-party
    paths:
    - value: /Applications/Pixea.app/Contents/MacOS/Pixea
      role: Main bundle image path derived from inspected executable and bundle name
      source: https://doesitarm.com/app/pixea
      source_party: third-party
recent_research: []
---

# Pixea

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Pixea). NVD search did not establish an exact CPE for the reviewed Pixea product. Similar names and other editions are excluded.

## Application brief

[Pixea](https://www.imagetasks.com/pixea/) is a macOS image viewer and editor for browsing photo collections, comparing images, making adjustments, and converting files. It supports common and modern formats such as HEIC, AVIF, RAW, and WebP, with video previews and archive browsing. The [vendor privacy page](https://www.imagetasks.com/pixea/privacy/) links exact [Mac App Store item 1507782672](https://apps.apple.com/app/pixea/id1507782672). [Apple lookup](https://itunes.apple.com/lookup?id=1507782672&country=us) identifies bundle `imagetasks.Pixea` and seller ImageTasks Inc.

## Operating system support

This reviewed product is a **macOS** desktop app; the current Store listing requires macOS 11.0 or later. Other ImageTasks products and image files from Windows or Linux do not establish Pixea host support on those operating systems.

## Endpoint footprint

A [third-party inspected Pixea bundle](https://doesitarm.com/app/pixea) with ID `imagetasks.Pixea` records `CFBundleExecutable` and `CFBundleName` as `Pixea`. The [current Apple item](https://itunes.apple.com/lookup?id=1507782672&country=us) has the same bundle ID, supporting process name `Pixea` and the standard image path `/Applications/Pixea.app/Contents/MacOS/Pixea`. The inspected bundle is version 6.0 and the current Store item is later, so verify current `Info.plist`, installed path, and signer. A process name alone is not proof that a particular image file was opened.

## Network telemetry

The [vendor privacy policy](https://www.imagetasks.com/pixea/privacy/) states that the app does not collect or retain personal information through normal use, while ordinary connection metadata can be transmitted if network features are used. No product-exclusive endpoint host was verified, and no domain-only detector is emitted. Confirm observed outbound activity against the installed version and enabled features.

## Signing certificates

Apple identifies **ImageTasks Inc** as seller. No installed Mac App Store signing leaf, Team ID, or fingerprint was sampled; validate the actual bundle signature before adding a signer search.

## Company and iconography

The [vendor privacy page](https://www.imagetasks.com/pixea/privacy/) identifies ImageTasks Inc as service provider, but this review did not establish its incorporation year or country. The [product site](https://www.imagetasks.com/pixea/) and Store listing show the Pixea image-themed icon. It is a visual cue, not an authenticity check.

## Analyst notes

Image and archive parsing can touch untrusted files. Pixea may legitimately scan broad photo folders and export edited copies; inspect file origins, destination folders, account permissions, bundle ID, and version before treating this as suspicious activity. A file access event in a photo library does not prove Pixea was responsible without process attribution.

## TPRM intake considerations

**Potential risk.** Photos, screenshots, and scanned documents can contain sensitive customer or employee data. The app reads and writes local media and may process complex untrusted file formats.

**Questions and evidence to request.** Confirm allowed media sources, filesystem permissions, telemetry claims, update channel, signing, handling of metadata and temporary files, format-parser vulnerability response, backups, and deletion on offboarding. Test whether edits preserve or strip sensitive EXIF data as required by policy.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:28:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story published in the six months before this review was verified for the exact Pixea Mac App Store bundle.

## Sources

- [Vendor Pixea product and icon](https://www.imagetasks.com/pixea/) (First party; reviewed 2026-12-28 UTC)
- [Vendor privacy page with exact App Store link](https://www.imagetasks.com/pixea/privacy/) (First party; reviewed 2026-12-28 UTC)
- [Apple lookup for exact item and bundle ID](https://itunes.apple.com/lookup?id=1507782672&country=us) (Third party; reviewed 2026-12-28 UTC)
- [Inspected matching bundle executable and name](https://doesitarm.com/app/pixea) (Third party; older version; reviewed 2026-12-28 UTC)
