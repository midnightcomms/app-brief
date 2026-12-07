---
title: Amazon Music
slug: amazon-music
category: media
summary: Windows Store music client for Amazon Music streaming and library playback.
vendor: Amazon
website: https://music.amazon.com/
updated: '2026-12-07'
updated_utc: '2026-12-07T04:02:07Z'
supported_os:
- name: Windows
  scope: Microsoft Store product 9NMS233VM4Z9; other distributions or client variants require separate
    evidence.
  source: https://www.microsoft.com/en-us/p/amazon-music/9nms233vm4z9
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: Amazon Music.exe
    role: Product-scoped Windows Store executable
    source: https://www.ncaq.net/2023/01/31/19/28/54/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\AmazonMobileLLC.AmazonMusic_
    role: Versioned Windows Store package root; verify family suffix
    source: https://www.ncaq.net/2023/01/31/19/28/54/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Amazon Music

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Amazon+Music). No CPE was verified for this exact Windows Store package; broader vendor or product records require affected-build matching.

## Application brief

The Windows Store client plays Amazon Music catalog and library content associated with an Amazon account. Store ID 9NMS233VM4Z9 maps to AmazonMobileLLC.AmazonMusic_kc6t79cpj4tp0. This is separate from Amazon Prime Video and browser music playback. [Store identity](https://www.microsoft.com/en-us/p/amazon-music/9nms233vm4z9) (third-party distributor metadata).

## Endpoint footprint

A user installation account records Amazon Music.exe under AmazonMobileLLC.AmazonMusic_9.2.1.0_x86__kc6t79cpj4tp0. The path varies by version; the publisher documents a separate Music Data cache that is context, not an executable. [Endpoint source](https://www.ncaq.net/2023/01/31/19/28/54/). Hunt for the exact executable only with path prefix C:\Program Files\WindowsApps\AmazonMobileLLC.AmazonMusic_; validate full package family, signer, and installed version before attributing an event.

## Operating system support

The reviewed identity is the Windows Store product [9NMS233VM4Z9](https://www.microsoft.com/en-us/p/amazon-music/9nms233vm4z9). This card does not infer a macOS or Linux native client from the same service or brand.

## Network telemetry

Streaming, catalog search, account sign-in, and library sync may create Amazon service traffic. No Store-client-only hostname was verified. Attribute connections to the guarded process and correlate with account or download state.

## Signing certificates

The Store publisher and package identity are known, but no current executable leaf certificate fingerprint or independently verified signer subject was established. Verify the installed AppX and PE signature before a signer policy.

## Company and iconography

The Store publisher is AMZN Mobile LLC. Amazon was founded in 1994 in the United States; the Store listing dates this package to 2018. The Store artwork is the icon reference. [Product or company source](https://digprjsurvey.amazon.com/csad/help/node/GH48YSBUVMT3MUEP) (first party).

## Analyst notes

Installation, launch, account sign-in, and content use are separate observations. The guarded package executable supports the narrower endpoint-presence claim. Confirm registration, version, file signature, user context, and service logs before drawing behavioral conclusions.

## TPRM intake considerations

**Potential risk.** Personal accounts, listening history, downloaded media, subscription terms, and persistent caches raise privacy and acceptable-use questions.

**Questions and evidence to request.** Confirm account policy, subscription ownership, content licensing, download permissions, cache deletion, update channel, and approved use on managed endpoints.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:45:31Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month article was verified as specifically assessing this exact Windows Store package. Broader vendor, platform, and similarly named product stories need component and version matching before inclusion.

## Sources

- [Store listing](https://www.microsoft.com/en-us/p/amazon-music/9nms233vm4z9) (Third party)
- [Microsoft package metadata](https://displaycatalog.mp.microsoft.com/v7.0/products/9NMS233VM4Z9?market=US&languages=en-US) (Third party)
- [Executable evidence](https://www.ncaq.net/2023/01/31/19/28/54/) (Third party)
- [Product or company source](https://digprjsurvey.amazon.com/csad/help/node/GH48YSBUVMT3MUEP) (First party)
- [NVD CPE lookup](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Amazon+Music) (Third party)
