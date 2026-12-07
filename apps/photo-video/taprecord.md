---
title: 'Screen Recorder: TapRecord'
slug: taprecord
category: photo-video
summary: Mac screen, webcam, and system-audio recorder with local editing and sharing controls.
vendor: Vidline Inc.
website: https://apps.apple.com/gb/app/screen-recorder-taprecord/id1624223891
chart_aliases:
- source_type: macos
  source_id: '1624223891'
  name: 'Screen Recorder: TapRecord'
  identity_source: https://apps.apple.com/gb/app/screen-recorder-taprecord/id1624223891
  corroboration_source: https://www.macuser.de/threads/beach-balling-nach-update-auf-tahoe-26-3.966535/
  scope_note: Exact App Store product is TapRecord by Vidline; independent EtreCheck reports show the
    app bundle and TapRecorderHelper login item with App Store provenance. Helper not loaded in those
    observations; main executable remains unknown.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:37:14Z'
supported_os:
- name: macOS
  scope: Mac App Store product 1624223891; macOS 10.15 or newer per listing.
  source: https://apps.apple.com/gb/app/screen-recorder-taprecord/id1624223891
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: TapRecorderHelper
      role: Observed modern login item for Mac App Store TapRecord; helper may be not loaded
      source: https://www.macuser.de/threads/beach-balling-nach-update-auf-tahoe-26-3.966535/
      source_party: third-party
    paths:
    - value: /Applications/TapRecord.app/Contents/Library/LoginItems/TapRecorderHelper.app
      role: Observed App Store app helper bundle; bundle path does not establish that helper was running
      source: https://www.macuser.de/threads/beach-balling-nach-update-auf-tahoe-26-3.966535/
      source_party: third-party
recent_research: []
---

# Screen Recorder: TapRecord

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Screen%20Recorder:%20TapRecord). No exact NVD CPE was established for Screen Recorder: TapRecord and the reviewed package/edition; adjacent products and components are excluded.

## Application brief

[TapRecord's Mac App Store listing](https://apps.apple.com/gb/app/screen-recorder-taprecord/id1624223891) describes screen, audio, webcam, and system-sound recording; it can trim recordings, work offline, and share resulting videos. The exact chart identity is Mac App Store ID **1624223891**, by Vidline Inc., requiring macOS 10.15 or later.

## Endpoint footprint

A [third-party EtreCheck report](https://www.macuser.de/threads/beach-balling-nach-update-auf-tahoe-26-3.966535/) records the Mac App Store `TapRecorderHelper` modern login item under `/Applications/TapRecord.app/Contents/Library/LoginItems/TapRecorderHelper.app`. A [separate user report](https://www.macfreak.nl/macos-en-osx/hoe-terug-naar-venture/msg675005/) repeats the same bundle path. In the observed reports the helper was **not loaded**. These reports establish an installed bundle/helper footprint, not current recording activity. Main `Contents/MacOS` executable path and exact code signature were not verified.

## Operating system support

**macOS**: Mac App Store product 1624223891; macOS 10.15 or newer per listing.

## Network telemetry

The product advertises offline recording and quick sharing; the App Store privacy label says identifiers, usage data, and diagnostics **may** be collected, a developer declaration that Apple does not verify. No fixed hostname uniquely attributable to TapRecord was established. Record actual app-attributed network events and configured sharing destination before data-flow assertions.

## Signing certificates

The EtreCheck reports label `TapRecorderHelper` as an **App Store** login item, identifying distribution channel rather than Vidline's leaf signing certificate. Vidline Inc. is the App Store provider; no certificate subject, team ID, serial, or fingerprint was verified for this helper.

## Company and iconography

The App Store identifies **Vidline Inc.** as developer and provider. A reliable incorporation year and country were not established; **2022** is the product's first listed release year, not the company's founding date. The App Store listing supplies current TapRecord iconography and product screenshots; no logo asset is redistributed.

## Analyst notes

A helper bundle found in `LoginItems` may be installed while disabled. Confirm the app's Store receipt, bundle ID, signature, Screen Recording and microphone permissions, actual running process, and configured output destination before classifying active capture.

## TPRM intake considerations

**Potential risk.** Screen and audio capture can collect credentials, confidential calls, personal data, and protected media. Sharing can move recordings outside approved storage. **Intake evidence.** Request macOS permission scope, capture indicators, admin controls, default save path, sharing/analytics destinations, encryption, retention, consent policy, support entity, subscription billing, incident response, and removal of local recordings and helper login items.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:36:56Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No report published in the reviewed six-month window was verified as specific to this product and package. Broader vendor, platform, or unrelated same-name coverage is excluded.

## Sources

- [TapRecord Mac App Store listing](https://apps.apple.com/gb/app/screen-recorder-taprecord/id1624223891) (Third Party)
- [TapRecord EtreCheck helper observation](https://www.macuser.de/threads/beach-balling-nach-update-auf-tahoe-26-3.966535/) (Third Party)
- [Independent EtreCheck helper observation](https://www.macfreak.nl/macos-en-osx/hoe-terug-naar-venture/msg675005/) (Third Party)
- [Screen Recorder: TapRecord chart identity](https://apps.apple.com/gb/app/screen-recorder-taprecord/id1624223891) (Third party; exact Store/App Store product ID)
