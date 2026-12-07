---
title: Apple TV
slug: apple-tv
category: media
summary: Apple video streaming, purchase, rental, and library client distributed through the Windows Store.
vendor: Apple Inc.
website: https://www.apple.com/apple-tv-app
updated: '2026-12-07'
updated_utc: '2026-12-07T03:38:04Z'
supported_os:
- name: Windows
  scope: Native Microsoft Store package 9NM4T8B9JQZ1; other distributions or platforms require separate evidence.
  source: https://www.microsoft.com/en-us/p/apple-tv/9nm4t8b9jqz1
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: AppleTV.exe
    role: Product-specific Store executable; require matching package path
    source: https://www.bleepingcomputer.com/forums/t/816936/one-friend-has-unknown-rootkit-infection/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\AppleInc.AppleTVWin_
    role: Versioned Microsoft Store package root; validate full family suffix
    source: https://www.bleepingcomputer.com/forums/t/816936/one-friend-has-unknown-rootkit-infection/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Apple TV

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:apple:apple_tv:-:*:*:*:*:windows:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Apple+TV+Windows). NVD has an Apple TV for Windows application CPE. The generic Apple TV name also collides with historical tvOS/device records, so only Windows-specific matches should inform this app's vulnerability review.

## Application brief

Apple TV for Windows is Apple's video client for Apple TV subscriptions, channels, purchased and rented movies, recommendations, and a synchronized library. Apple documents the Windows app separately from Apple Music, Apple Devices, and iTunes. Store ID 9NM4T8B9JQZ1 maps to AppleInc.AppleTVWin; TV hardware, the macOS TV app, and browser playback have distinct endpoint identities. [Store listing](https://www.microsoft.com/en-us/p/apple-tv/9nm4t8b9jqz1) (third-party distribution metadata); [publisher catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NM4T8B9JQZ1?market=US&languages=en-US) (third-party package metadata).

## Endpoint footprint

A June 2026 FRST diagnostic lists AppleTV.exe under AppleInc.AppleTVWin_1.1540.23558.0_x64__nzyj5cx40ttqa and reports Apple Inc. in a firewall-rule signature column. That rule identifies a file path and reported signer; it does not prove execution or network traffic. [Endpoint source](https://www.bleepingcomputer.com/forums/t/816936/one-friend-has-unknown-rootkit-infection/) (third-party observation). Hunt for `AppleTV.exe` only when the process path begins `C:\Program Files\WindowsApps\AppleInc.AppleTVWin_` and then confirm the complete family suffix `nzyj5cx40ttqa`. The file name on its own is insufficient attribution.

## Operating system support

The reviewed product identity is the Windows Store listing [9NM4T8B9JQZ1](https://www.microsoft.com/en-us/p/apple-tv/9nm4t8b9jqz1). This card does not claim macOS or Linux native binaries. Web or mobile use, where offered by the publisher, is a different presence question.

## Network telemetry

Streaming, catalog lookup, account authentication, licenses, and optional downloaded media can produce Apple service traffic. No Windows-client-only destination was verified. An Apple TV website visit or Apple CDN connection does not prove the Store package is installed; correlate AppleTV.exe, its package path, user sign-in, and network events.

## Signing certificates

The June 2026 FRST signature column reports `Apple Inc.` for the exact `AppleTV.exe` path. No serial, fingerprint, issuer, or expiration was provided; verify the installed chain before policy use.

## Company and iconography

Apple was founded in 1976 in the United States, according to its company statement. Apple's TV app product page and Microsoft Store listing provide current iconography; the familiar TV glyph is branding, not a signing or installation indicator.

## Analyst notes

Separate package registration from launch, sign-in, subscription, stream, and downloaded-content states. Validate the full package family, executable path, version, and installed Authenticode chain. The observed Apple Inc. name is not a certificate thumbprint.

## TPRM intake considerations

**Potential risk.** Apple Account sign-in and viewing activity introduce privacy, licensing, and regional content questions. Downloaded videos can consume managed disk, and personal accounts can mix private and business use. Device policy should address media use and cache removal at offboarding.

**Questions and evidence to request.** Confirm approved Apple Accounts, subscription ownership, content licensing, download permissions, data residency and retention, update cadence, conditional access and account recovery, and whether Apple TV is necessary on managed workstations.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-07 through 2026-12-07 UTC and associated with the mapped CPE family; checked 2026-12-07T03:38:04Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No six-month threat-intelligence or security article was verified as specifically assessing this exact Store package. Similar product names, generic platform advisories, and diagnostic posts are not assigned as product incidents without scope confirmation.

## Sources

- [Apple TV Windows guide](https://support.apple.com/guide/tvapp-windows/tv-app-at-a-glance-atv41680bf3/windows) (First party)
- [Apple dedicated Windows apps](https://support.apple.com/en-us/118290) (First party)
- [Apple TV download settings](https://support.apple.com/en-gb/guide/tvapp/atvba96b0506/web) (First party)
- [Store identity](https://www.microsoft.com/en-us/p/apple-tv/9nm4t8b9jqz1) (Third party)
- [Catalog package family](https://displaycatalog.mp.microsoft.com/v7.0/products/9NM4T8B9JQZ1?market=US&languages=en-US) (Third party)
- [Windows path and signer diagnostic](https://www.bleepingcomputer.com/forums/t/816936/one-friend-has-unknown-rootkit-infection/) (Third party)
- [Apple founding statement](https://www.apple.com/newsroom/2026/03/apple-to-celebrate-50-years-of-thinking-different/) (First party)
- [NVD CPE lookup](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Apple+TV+Windows) (Third party)
