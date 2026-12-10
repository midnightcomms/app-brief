---
title: Unzip One
slug: unzip-one
category: utilities
summary: Trend Micro archive viewer and extractor for macOS and Windows with optional local-network file sharing.
vendor: Trend Micro, Incorporated
website: https://www.trendmicro.com/en_us/forHome/products/free-tools.html
chart_aliases:
- source_type: macos
  source_id: '1127253508'
  name: 'Unzip One: RAR ZIP Extractor'
  identity_source: https://apps.apple.com/bg/app/unzip-one-rar-zip-extractor/id1127253508
  corroboration_source: https://apps.apple.com/us/app/unzip-one-rar-zip-extractor/id1127253508?mt=12
  scope_note: The Mac App Store title adds an archive-format descriptor; the exact product ID and independently observed App Store bundle and login helper establish this edition.
updated: '2026-12-10'
updated_utc: '2026-12-10T13:32:40Z'
supported_os:
- name: macOS
  scope: Mac App Store item 1127253508, with observed UnzipOne.app bundle and optional UnzipOneHelper login item.
  source: https://apps.apple.com/us/app/unzip-one-rar-zip-extractor/id1127253508?mt=12
  source_party: first-party
- name: Windows
  scope: Publisher offers separate UWP and Win32 editions; Windows process and package paths have not been verified for this brief.
  source: https://helpcenter.trendlife.com/en-us/article/TMKA-11929
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: UnzipOneHelper
      role: Optional Mac App Store login helper observed in an EtreCheck inventory; may be disabled and is not the main app image
      source: https://www.macfreak.nl/macos-en-osx/kan-grote-bestanden-niet-vinden/
      source_party: third-party
    paths:
    - value: /Applications/UnzipOne.app/Contents/Library/LoginItems/UnzipOneHelper.app
      role: Observed App Store helper bundle within the UnzipOne.app installation; alternate user-local locations may differ
      source: https://www.macfreak.nl/macos-en-osx/kan-grote-bestanden-niet-vinden/
      source_party: third-party
recent_research: []
---

# Unzip One

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trend%20Micro%20Unzip%20One). No exact CPE was verified for Trend Micro's Unzip One Mac App Store item 1127253508.

## Application brief

[Trend Micro's Mac App Store listing](https://apps.apple.com/us/app/unzip-one-rar-zip-extractor/id1127253508?mt=12) identifies **Unzip One** as an archive viewer, compressor, and extractor for ZIP, RAR, 7z, ISO, and other formats. It can preview archive contents, create password-protected archives, and send files to nearby devices over a local network. The publisher's [macOS install guide](https://helpcenter.trendlife.com/en-us/article/TMKA-12143) points users to the App Store. This product is distinct from 7-Zip, WinRAR, and Trend Micro's endpoint protection suites.

## Operating system support

The exact ranked Mac item is **macOS only** and requires macOS 10.13 or later according to [Apple's product listing](https://apps.apple.com/us/app/unzip-one-rar-zip-extractor/id1127253508?mt=12). Trend Micro also [offers separate Windows UWP and Win32 editions](https://helpcenter.trendlife.com/en-us/article/TMKA-11929); this brief records that availability but does not turn Mac evidence into Windows detections.

## Endpoint footprint

A [third-party EtreCheck inventory](https://www.macfreak.nl/macos-en-osx/kan-grote-bestanden-niet-vinden/) identifies an **App Store** installed `UnzipOne.app` and the optional `UnzipOneHelper` login item at `/Applications/UnzipOne.app/Contents/Library/LoginItems/UnzipOneHelper.app`. The same inventory shows a loaded Fast Share service and Finder extension within `UnzipOne.app`. Pair the helper process name with this app bundle path; the helper can be not loaded, so absence is not proof that Unzip One is absent. The source does not expose the main app executable basename. An archive extraction event should be tied to the actual installed app, extension, user action, and file operation.

## Network telemetry

The [App Store description](https://apps.apple.com/us/app/unzip-one-rar-zip-extractor/id1127253508?mt=12) advertises one-click transfer over a local area network. A nearby peer address depends on the user's network, so no stable vendor-owned hostname is suitable as a presence selector. Correlate local discovery or file transfer with `UnzipOne.app`, Fast Share activation, and user consent; do not equate archive parsing with network use.

## Signing certificates

The observed [EtreCheck login item](https://www.macfreak.nl/macos-en-osx/kan-grote-bestanden-niet-vinden/) is labeled **App Store** and Apple's [listing](https://apps.apple.com/us/app/unzip-one-rar-zip-extractor/id1127253508?mt=12) names **Trend Micro, Incorporated** as developer. These sources do not reveal the current Developer ID or Mac App Store leaf signing certificate for the app and helper. Verify bundle identifier, Team ID, designated requirement, and code signature on a deployed Mac before a signer-based rule.

## Company and iconography

Trend Micro's [corporate fact sheet](https://www.trendmicro.com/content/dam/trendmicro/global/en/global/docs/misc/ds-corporate-company-fact-sheet.pdf) states the company was founded in **1988 in the United States**. It is now a Japanese listed company, which is different from country of origin. The Mac App Store listing shows Unzip One's current archive-themed icon; the icon is useful for user interviews but not a reliable package or process identifier.

## Analyst notes

The observed `UnzipOneHelper` is an optional login item, so a guarded hit shows helper execution rather than every possible application launch. The `UnzipOne.app` path can move on a Mac with user-local installation. Treat archived file names, extensions, and peer addresses as case evidence rather than product identity. The macOS and Windows editions require separate signature and path baselines.

## TPRM intake considerations

**Potential risk.** Archive extraction handles untrusted compressed content and can write many files, including scripts and executables. Password-protected archives can bypass upstream content inspection. Optional LAN sharing may expose files to nearby devices. The app may access user-selected archives and local folders containing sensitive records.

**Questions and evidence to request.** Confirm supported archive formats and parser update cadence, protections against path traversal and decompression bombs, handling of password-protected archives, temporary file location and retention, whether Fast Share is enabled or discoverable, local-network permission and logging, privacy terms, software bill of materials, vulnerability disclosure route, and signing identities for both OS editions.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:32:40Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or vulnerability report published in the reviewed six-month window was verified. Trend Micro advisories for other products must not be assigned to Unzip One without an affected-product statement.

## Sources

- [Unzip One Mac App Store item 1127253508](https://apps.apple.com/us/app/unzip-one-rar-zip-extractor/id1127253508?mt=12) (First party; product, features, publisher, OS, icon)
- [Trend Micro Mac installation guide](https://helpcenter.trendlife.com/en-us/article/TMKA-12143) (First party; App Store distribution)
- [Trend Micro Windows installation guide](https://helpcenter.trendlife.com/en-us/article/TMKA-11929) (First party; separate Windows variants)
- [Observed App Store login item and bundle](https://www.macfreak.nl/macos-en-osx/kan-grote-bestanden-niet-vinden/) (Third party; Mac helper and path)
- [Trend Micro corporate fact sheet](https://www.trendmicro.com/content/dam/trendmicro/global/en/global/docs/misc/ds-corporate-company-fact-sheet.pdf) (First party; founding year and origin)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trend%20Micro%20Unzip%20One) (Third party; CPE review)
