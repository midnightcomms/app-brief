---
title: GoPro Player
slug: gopro-player
category: media
summary: GoPro desktop video player and editor for camera footage, including 360-degree media and supported stabilization workflows.
vendor: GoPro, Inc.
website: https://gopro.com/en/us/info/gopro-player
chart_aliases:
- source_type: windows
  source_id: 9MW2BVRCG0B2
  name: GoPro Player
  identity_source: https://www.microsoft.com/en-us/p/gopro-player/9mw2bvrcg0b2
  corroboration_source: https://learn.microsoft.com/en-us/answers/questions/4348822/app-fails-to-launch-kernelbase-dll-error
  scope_note: An accessible Microsoft Q&A 2022 Store crash log records the full GoPro Player.exe image under package GoPro.GoProPlayer_2.0.1.0_x64__1h9vz9xjm6b8c; current catalog maps exact Store ID to the same family. Verify image path on the current version.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store item 9MW2BVRCG0B2 and catalog family GoPro.GoProPlayer_1h9vz9xjm6b8c.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9MW2BVRCG0B2?market=US&languages=en-US
  source_party: third-party
- name: macOS
  scope: Separate GoPro Player desktop edition; Mac process and bundle path are not reviewed in this Windows Store card.
  source: https://gopro.com/en/us/info/gopro-player
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: GoPro Player.exe
    role: Image name in observed Windows Store crash log with full package path
    source: https://learn.microsoft.com/en-us/answers/questions/4348822/app-fails-to-launch-kernelbase-dll-error
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\GoPro.GoProPlayer_*\Player\GoPro Player.exe
    role: Full Store image path observed for version 2.0.1.0, with version and architecture wildcard
    source: https://learn.microsoft.com/en-us/answers/questions/4348822/app-fails-to-launch-kernelbase-dll-error
    source_party: third-party
  - value: C:\Users\*\AppData\Local\Packages\GoPro.GoProPlayer_1h9vz9xjm6b8c\
    role: Store-family user-data prefix derived from current Microsoft catalog and Windows package convention
    source: https://displaycatalog.mp.microsoft.com/v7.0/products/9MW2BVRCG0B2?market=US&languages=en-US
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# GoPro Player

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GoPro+Player). NVD search did not establish an exact CPE for the reviewed GoPro Player product. Similar names and other editions are excluded.

## Application brief

[GoPro Player](https://gopro.com/en/us/info/gopro-player) imports and plays GoPro camera footage, including supported 360 media, and offers editing or stabilization features depending on version and subscription. The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9MW2BVRCG0B2?market=US&languages=en-US) identifies exact Windows Store item `9MW2BVRCG0B2` as package family `GoPro.GoProPlayer_1h9vz9xjm6b8c`. This app is distinct from GoPro Quik, camera firmware, and the GoPro cloud account.

## Operating system support

The [GoPro Player page](https://gopro.com/en/us/info/gopro-player) offers desktop builds for Windows and Mac. The charted package is Windows Store. macOS has no reviewed process or folder here; do not reuse the Windows package selector for Mac.

## Endpoint footprint

A [2022 Store crash log on Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/4348822/app-fails-to-launch-kernelbase-dll-error) records both `GoPro Player.exe` and the full image `C:\Program Files\WindowsApps\GoPro.GoProPlayer_2.0.1.0_x64__1h9vz9xjm6b8c\Player\GoPro Player.exe`. The [current Store catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9MW2BVRCG0B2?market=US&languages=en-US) confirms the same package family for exact item `9MW2BVRCG0B2`. The guarded image selector spans version and architecture but retains the package identity and `Player` subfolder. [Microsoft's app-data convention](https://learn.microsoft.com/en-us/windows/uwp/get-started/fileio-learning-track) yields the `C:\Users\<user>\AppData\Local\Packages\GoPro.GoProPlayer_1h9vz9xjm6b8c\` data prefix; it is a derived file-activity lead and may survive removal. The image evidence is historical, so verify the current version's path and signature.

The separately distributed macOS edition has no reviewed process and installed image path in this package-scoped brief.

## Network telemetry

GoPro Player can handle local camera footage, and optional features may contact GoPro services or app stores. No endpoint-specific destination was verified for this Store edition. Attribute traffic with process and package identity, user sign-in, and feature use; GoPro web visits do not prove local installation.

## Signing certificates

The Store catalog identifies package publisher `CN=3FA85951-0A2C-45CF-852C-0E7307F253B5`. This is a package publisher string, not a sampled installed Authenticode certificate leaf. Confirm signer subject, chain, and package family on an endpoint before adding a signing detector.

## Company and iconography

GoPro, Inc. is the camera and software publisher. [Wikipedia's company profile](https://en.wikipedia.org/wiki/GoPro) lists its founding in **2002** and headquarters in **San Mateo, United States**; this is third-party company scope, not a claim about the Player app's first release. The [vendor page](https://gopro.com/en/us/info/gopro-player) uses the GoPro wordmark and its four blue blocks. The icon alone cannot distinguish GoPro Player from other GoPro apps.

## Analyst notes

Legitimate use can produce very large local video reads and exports. Investigate camera/media source, export folder, subscription features, user identity, process and package full name, and removable-media activity. A generic video decoding error or camera connection is not evidence of this Store package.

## TPRM intake considerations

**Potential risk.** Camera footage may include people, locations, customer facilities, or other sensitive material. Editing and optional cloud features can move copies across storage boundaries.

**Questions and evidence to request.** Confirm permitted footage, import/export paths, cloud sync defaults, account access, retention, location metadata handling, codec updates, app signing, incident response, license terms, and offboarding. Decide whether local-only editing is required for regulated recordings.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:30:20Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story published in the six months before this review was verified for the exact GoPro Player Windows Store package.

## Sources

- [GoPro Player official product page](https://gopro.com/en/us/info/gopro-player) (First party; reviewed 2026-12-28 UTC)
- [Microsoft exact Store catalog package family](https://displaycatalog.mp.microsoft.com/v7.0/products/9MW2BVRCG0B2?market=US&languages=en-US) (Third party; reviewed 2026-12-28 UTC)
- [Microsoft Q&A Store crash log with complete GoPro Player image path](https://learn.microsoft.com/en-us/answers/questions/4348822/app-fails-to-launch-kernelbase-dll-error) (Third party; 2022 installed-version observation; reviewed 2026-12-28 UTC)
- [Microsoft Store package data convention](https://learn.microsoft.com/en-us/windows/uwp/get-started/fileio-learning-track) (Third party; path derivation; reviewed 2026-12-28 UTC)
- [GoPro company founding and United States location](https://en.wikipedia.org/wiki/GoPro) (Third party; reviewed 2026-12-28 UTC)
