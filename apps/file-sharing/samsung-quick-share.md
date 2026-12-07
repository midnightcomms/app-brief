---
title: Samsung Quick Share
slug: samsung-quick-share
category: file-sharing
summary: Samsung Windows Store nearby-device file sharing client for Galaxy and supported PC workflows.
vendor: Samsung Electronics Co, Ltd.
website: https://www.samsung.com/us/apps/quick-share/
updated: '2026-12-07'
updated_utc: '2026-12-07T04:00:48Z'
supported_os:
- name: Windows
  scope: Native Microsoft Store package 9PCTGDFXVZLJ; other distributions or platforms require separate
    evidence.
  source: https://www.microsoft.com/en-us/p/quick-share/9pctgdfxvzlj
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: QuickShareCore.exe
    role: Product-specific Store executable; require matching package path
    source: https://forum.viry.cz/viewtopic.php?t=160547
    source_party: third-party
  - value: QuickShareService.exe
    role: Samsung Quick Share background service in the same Store package
    source: https://forum.viry.cz/viewtopic.php?t=160547
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\SAMSUNGELECTRONICSCoLtd.SamsungQuickShare_
    role: Versioned Microsoft Store package root; validate full family suffix
    source: https://forum.viry.cz/viewtopic.php?t=160547
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
chart_aliases:
- source_type: windows
  source_id: 9PCTGDFXVZLJ
  name: Quick Share
  identity_source: https://www.microsoft.com/en-us/p/quick-share/9pctgdfxvzlj
  corroboration_source: https://www.samsung.com/us/apps/quick-share/
  scope_note: The chart listing uses Quick Share; this brief uses Samsung Quick Share for the same exact
    Store product ID. Endpoint indicators below are scoped to this package.
---

# Samsung Quick Share

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Samsung+Quick+Share). NVD has broad samsung:quick_share CPE entries, but the sampled versions were not mapped to the exact Samsung Windows Store package; Android and Google Quick Share findings cannot be transferred to this package.

## Application brief

Samsung Quick Share transfers files between nearby devices and can use link sharing for some workflows. The Windows Store listing is the Samsung package 9PCTGDFXVZLJ; it explicitly distinguishes Google Quick Share for non-Galaxy Book PCs. This card therefore concerns the Samsung Windows app and should not absorb Google's separate Windows client or Android platform component. [Store listing](https://www.microsoft.com/en-us/p/quick-share/9pctgdfxvzlj) (third-party distribution metadata); [publisher catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9PCTGDFXVZLJ?market=US&languages=en-US) (third-party package metadata).

## Endpoint footprint

A 2025 FRST diagnostic ties Store ID 9PCTGDFXVZLJ to SAMSUNGELECTRONICSCoLtd.SamsungQuickShare and records QuickShareService.exe as a service plus QuickShareCore.exe in firewall-rule paths under version 2.2.19.0. The firewall records are path observations, not network-session evidence. [Endpoint source](https://forum.viry.cz/viewtopic.php?t=160547) (third-party observation). Hunt for `QuickShareCore.exe` only when the process path begins `C:\Program Files\WindowsApps\SAMSUNGELECTRONICSCoLtd.SamsungQuickShare_` and then confirm the complete family suffix `wyx1vj98g3asy`. The file name on its own is insufficient attribution.

## Operating system support

The reviewed product identity is the Windows Store listing [9PCTGDFXVZLJ](https://www.microsoft.com/en-us/p/quick-share/9pctgdfxvzlj). This card does not claim macOS or Linux native binaries. Web or mobile use, where offered by the publisher, is a different presence question.

## Network telemetry

Nearby transfers can use device discovery and local transport; Samsung link sharing may involve account-backed Internet transfer. The reviewed process/firewall diagnostic does not establish ports or destination hosts. A Google Quick Share hostname or binary is not evidence of this Samsung package; correlate the guarded Samsung process path with peer, local-network, and account telemetry.

## Signing certificates

The Microsoft catalog records a package publisher and a PublisherCertificateName identity, but the reviewed endpoint evidence does not establish a human-readable signer for this executable or a certificate fingerprint. Verify the installed AppX and PE signatures before trusting a signer rule.

## Company and iconography

Samsung Electronics was established in 1969 in South Korea, according to its corporate history. Samsung's product page and the Microsoft Store listing provide the Quick Share wordmark and sharing icon. The store publisher is Samsung Electronics Co, Ltd.; the reviewed FRST record did not expose a human-readable leaf certificate subject.

## Analyst notes

Require the full Samsung package family and version. QuickShareCore.exe and QuickShareService.exe may be background components; an installed package, registered service, process event, and actual file transfer are distinct observations. Do not assign Google Quick Share vulnerabilities to Samsung's product without a matching package/component.

## TPRM intake considerations

**Potential risk.** Nearby sharing can expose documents to the wrong recipient, and account-backed links can outlive a local transfer. Evaluate discovery visibility, recipient consent, external link expiry, malware scanning, DLP, and device trust. Shared branding across Samsung and Google clients makes asset attribution especially important.

**Questions and evidence to request.** Confirm supported PC models and device pairs, sharing scope, recipient controls, link retention and expiration, account requirements, data region, audit logs, DLP integration, update channel, package signer verification, and offboarding for local cache and shared links.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:38:04Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month threat-intelligence or security article was verified as specifically assessing this exact Store package. Similar product names, generic platform advisories, and diagnostic posts are not assigned as product incidents without scope confirmation.

## Sources

- [Samsung Quick Share product](https://www.samsung.com/us/apps/quick-share/) (First party)
- [Samsung nearby and link sharing guide](https://news.samsung.com/global/user-guide-expanding-the-galaxy-ecosystem-ultimate-connected-experiences-between-galaxy-devices) (First party)
- [Store identity and product description](https://www.microsoft.com/en-us/p/quick-share/9pctgdfxvzlj) (Third party)
- [Catalog package family](https://displaycatalog.mp.microsoft.com/v7.0/products/9PCTGDFXVZLJ?market=US&languages=en-US) (Third party)
- [Service and core executable diagnostic](https://forum.viry.cz/viewtopic.php?t=160547) (Third party)
- [Samsung Electronics founding and country](https://news.samsung.com/global/the-history-of-samsung-electronics-1-paving-a-new-path-19681970) (First party)
- [NVD CPE lookup](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Samsung+Quick+Share) (Third party)
