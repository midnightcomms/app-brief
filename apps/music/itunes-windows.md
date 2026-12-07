---
title: iTunes for Windows
slug: itunes-windows
category: music
summary: Apple media library and Store client for Windows, now focused on podcasts, audiobooks, and legacy libraries alongside newer Apple apps.
vendor: Apple Inc.
website: https://support.apple.com/en-us/118290
chart_aliases:
- source_type: windows
  source_id: 9PB2MZ1ZMB1S
  name: iTunes
  identity_source: https://www.microsoft.com/en-us/p/itunes/9pb2mz1zmb1s
  corroboration_source: https://support.apple.com/en-us/118290
  scope_note: Apple links iTunes for Windows to the Microsoft Store; the Store package process and path are independently observed.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:02:20Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store product 9PB2MZ1ZMB1S; the observed WindowsApps package inventory is one older build and does not establish every current binary.
  source: https://support.apple.com/en-us/118290
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: iTunes.exe
    role: Main Store-packaged iTunes application
    source: https://pcwindows.tistory.com/613
    source_party: third-party
  - value: iTunesHelper.exe
    role: Packaged iTunes helper; installed file, execution depends on activity and version
    source: https://pcwindows.tistory.com/613
    source_party: third-party
  - value: iTunesMigration.exe
    role: Packaged library or settings migration tool; context for migration activity
    source: https://pcwindows.tistory.com/613
    source_party: third-party
    detect: false
  - value: iTunesRestrictions.exe
    role: Packaged restrictions helper; execution not independently observed
    source: https://pcwindows.tistory.com/613
    source_party: third-party
    detect: false
  - value: iTunesVisualizerHost.exe
    role: Packaged visualizer host; execution not independently observed
    source: https://pcwindows.tistory.com/613
    source_party: third-party
    detect: false
  paths:
  - value: 'C:\Program Files\WindowsApps\AppleInc.iTunes_'
    role: Versioned Store package prefix observed for product ID 9PB2MZ1ZMB1S
    source: https://pcwindows.tistory.com/613
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# iTunes for Windows

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:apple:itunes:*:*:*:*:*:windows:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=iTunes). NVD has versioned Apple iTunes CPEs with Windows target software. The Store package remains a distinct distribution; confirm the installed version before applying any advisory.

## Application brief

Apple continues to offer [iTunes for Windows from the Microsoft Store](https://support.apple.com/en-us/118290). Its current role has narrowed: with the separate Apple Music and Apple TV apps installed, iTunes remains for podcasts and audiobooks, while Apple Devices handles device sync. Older workflows can still include local music libraries, CD imports, purchases, AirPlay, and connected iPhones or iPods depending on app configuration. This distinction matters in inventory: the presence of iTunes does not imply that Apple Music, Apple TV, or Apple Devices is installed. [Apple iTunes Windows guide](https://support.apple.com/guide/itunes/welcome/windows) (first party); [Apple app transition](https://support.apple.com/en-az/guide/itunes/itns5ecc4f3c/windows) (first party).

## Operating system support

- **Windows:** Current Store distribution, product ID `9PB2MZ1ZMB1S`; Apple also offers direct downloads with a different installation path. [Apple download guide](https://support.apple.com/en-us/118290) (first party); [exact Store link and package inventory](https://pcwindows.tistory.com/613) (third party).

Current macOS separates former iTunes functions into Music, TV, Podcasts, and Finder. That legacy history is not a macOS installation claim for the Windows Store package. [Apple iTunes page](https://www.apple.com/itunes/) (first party).

## Endpoint footprint

A [third-party installation walkthrough](https://pcwindows.tistory.com/613) links the exact Microsoft Store ID and lists files in `C:\Program Files\WindowsApps\AppleInc.iTunes_12127.1.57051.0_x64__nzyj5cx40ttqa\`. The main executable is `iTunes.exe`, with packaged `iTunesHelper.exe`, `iTunesMigration.exe`, `iTunesRestrictions.exe`, and `iTunesVisualizerHost.exe`. The latter three are inventory context because the source proves presence on disk, not routine execution. The same inventory contains device synchronization components under `AMDS32`; those are version- and feature-dependent and should not be used as exclusive iTunes process names. The package prefix changes with version and architecture; `C:\Program Files\iTunes\` belongs to the separate direct installer and is not used in the Store-scoped hunt.

## Network telemetry

iTunes can contact Apple's Store and subscription services for purchases, podcasts, audiobooks, account sign-in, and metadata, but no Windows-specific hostname list was verified for this Store build. Apple's [enterprise network guide](https://support.apple.com/en-us/101555) documents many shared Apple service hosts and explicitly scopes its `itunes.apple.com` entry to Apple operating systems. This card therefore provides no hostname detection. Correlate observed Apple service traffic with the reviewed `iTunes.exe` process, user action, and package identity on the endpoint.

## Signing certificates

Apple Inc. is the [publisher of iTunes for Windows](https://support.apple.com/en-us/118290), but a product-specific Authenticode subject, serial number, and SHA-256 certificate fingerprint were not verified for the reviewed Store package. The Store app package signature and inner PE signatures are different checks. Validate `iTunes.exe` on a trusted managed endpoint before making a signer-based detection.

## Company and iconography

Apple was founded in **1976** in the **United States**. The iTunes icon and Apple branding are useful visual cues, but the exact Store ID and `AppleInc.iTunes_` package family provide stronger inventory identity. [Library of Congress company history](https://guides.loc.gov/this-month-in-business-history/april/apple-computer-founded) (third party); [Apple iTunes support and branding](https://support.apple.com/itunes) (first party).

## Analyst notes

The generated Windows process and path hunts require the Store package prefix to reduce false positives from same-name copies and legacy Win32 installations. A `WindowsApps` install directory proves package installation, while process telemetry proves use during the event window. Do not interpret generic Apple CDN traffic or the presence of Apple Devices as iTunes installation.

## TPRM intake considerations

**Potential risk.** iTunes can expose employee account identifiers, purchased media, local libraries, podcast subscriptions, and potentially connected-device data in legacy workflows. Review whether personal Apple IDs are allowed on corporate endpoints, what content can be imported or synchronized, and whether device backup is assigned to Apple Devices instead.

**Evidence to request.** Record the business owner, approved use, Store deployment method, update owner, account ownership, endpoint data classification, connected-device policy, backup and retention settings, procurement terms, and incident escalation path. Confirm whether the organization needs iTunes alongside newer Apple apps or can retire the legacy workflow.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T23:04:51Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No six-month threat-intelligence or malware story was verified for this exact iTunes for Windows Store package. Generic Apple account phishing and unrelated Apple product CVEs were excluded.

## Sources

- [Apple Windows app download guidance](https://support.apple.com/en-us/118290) (first party)
- [Apple iTunes User Guide for Windows](https://support.apple.com/guide/itunes/welcome/windows) (first party)
- [Apple explanation of iTunes role after new PC apps](https://support.apple.com/en-az/guide/itunes/itns5ecc4f3c/windows) (first party)
- [Exact Store ID and WindowsApps file inventory](https://pcwindows.tistory.com/613) (third party)
- [Apple enterprise network hosts and scope](https://support.apple.com/en-us/101555) (first party)
- [NVD iTunes for Windows CPE example](https://nvd.nist.gov/products/cpe/detail/1697111?keyword=cpe%3A2.3%3Aa%3Aapple&namingFormat=2.2&orderBy=CPEURI&status=FINAL%2CDEPRECATED) (third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (first party)
