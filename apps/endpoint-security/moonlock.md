---
title: Moonlock
slug: moonlock
category: endpoint-security
summary: macOS antivirus and security suite with real-time malware, network and system-protection components.
vendor: MacPaw Way Ltd
website: https://macpaw.com/moonlock
updated: '2026-12-10'
updated_utc: '2026-12-10T16:25:09Z'
supported_os:
- name: macOS
  scope: Standalone Moonlock Mac application; it is not merely the Moonlock engine inside CleanMyMac.
  source: https://macpaw.com/support/moonlock/knowledgebase/install-and-set-up
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
windows_process_path_guard: false
recent_research:
- title: MacPaw Moonlock antivirus review
  url: https://www.techradar.com/computing/macs/macpaw-moonlock-antivirus-review
  published_utc: '2026-07-06'
  scope_note: Independent Mac hands-on review; feature assessment is not a local process inventory.
platform_indicators:
  macOS:
    processes:
    - value: MoonlockHelper
      role: Product-specific launch agent in a May 2026 EtreCheck report; may be unloaded.
      source: https://forums.macrumors.com/threads/how-to-find-memory-hog-37-gb-swap-used-after-boot.2482916/
      source_party: third-party
      detect: true
    - value: MoonlockUpdater
      role: Product-specific updater launch agent; not a resident protection check.
      source: https://forums.macrumors.com/threads/how-to-find-memory-hog-37-gb-swap-used-after-boot.2482916/
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Moonlock.app/Contents/Library/LaunchAgents/MoonlockHelper.app/Contents/MacOS/MoonlockHelper
      role: Exact Mac helper executable observed in product app bundle.
      source: https://forums.macrumors.com/threads/how-to-find-memory-hog-37-gb-swap-used-after-boot.2482916/
      source_party: third-party
      detect: true
    - value: /Applications/Moonlock.app/Contents/Library/LaunchAgents/MoonlockUpdater.app/Contents/MacOS/MoonlockUpdater
      role: Updater path for package context; updater may not be loaded.
      source: https://forums.macrumors.com/threads/how-to-find-memory-hog-37-gb-swap-used-after-boot.2482916/
      source_party: third-party
      detect: false
---

# Moonlock

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Moonlock). No standalone Moonlock application CPE was established; CleanMyMac and engine references are different scope.


## Application brief

[Moonlock](https://macpaw.com/moonlock) is MacPaw’s standalone Mac security application with malware scanning, real-time protection, network inspection and optional VPN. [MacPaw support](https://macpaw.com/support/moonlock/knowledgebase/real-time-protection) says the protection module watches file activity, app behavior and network connections. The standalone application has its own entitlement; seeing the Moonlock engine in CleanMyMac does not prove this app is installed.

## Endpoint footprint

On macOS, a [May 2026 EtreCheck report](https://forums.macrumors.com/threads/how-to-find-memory-hog-37-gb-swap-used-after-boot.2482916/) identifies Moonlock 2.11.1, MoonlockHelper and MoonlockUpdater launch agents, a Moonlock Protection system extension and MacPaw Way Ltd attribution. The exact helper executable is inside /Applications/Moonlock.app/Contents/Library/LaunchAgents/. The recorded agents were not loaded, so a running-process search can miss an installed app; corroborate bundle, launch service, extension approval and account state.

## Operating system support

[Publisher setup guidance](https://macpaw.com/support/moonlock/knowledgebase/install-and-set-up) is Mac-only. Neither the MacPaw brand nor the underlying research engine establishes Windows or Linux Moonlock software.

## Network telemetry

Real-time reputation, updates and optional VPN or Network Inspector can produce separate traffic classes. [MacPaw’s permissions guide](https://macpaw.com/support/moonlock/knowledgebase/required-mac-os-permissions) documents a security extension, Full Disk Access and background activity; no fixed endpoint hostname was verified as a unique presence signal. Join traffic to the Moonlock app bundle and extension identity.

## Signing certificates

The [EtreCheck observation](https://forums.macrumors.com/threads/how-to-find-memory-hog-37-gb-swap-used-after-boot.2482916/) labels the Moonlock app, system extension and helper **MacPaw Way Ltd**. This is a product-scoped signer-name lead, not a leaf-certificate fingerprint or a fresh codesign verification. Validate Team ID, notarization and current helper signature on the deployed version.

## Company and iconography

[Moonlock terms](https://moonlock.com/terms-of-use) name MacPaw Way Ltd, Cyprus registration 428214. [MacPaw’s company page](https://macpaw.com/about) traces the wider MacPaw brand to Ukraine in 2008, which is a different organizational scope. Current Moonlock art is a purple shield/lock motif; confirm icon version against the Mac app.

## Analyst notes

A product-specific helper is a stronger presence lead than a generic security extension, but its absence from process telemetry does not prove uninstall. Check extension status and Full Disk Access separately, especially after upgrades.

## TPRM intake considerations

Potential risk includes Full Disk Access, security and network extensions, VPN routing, malware sample processing and cloud account data. Request extension identifiers and Team ID, sample and URL handling, VPN logs and geography, telemetry retention, update chain, permissions, admin roles, false-positive workflow and Mac EDR coexistence.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:25:09Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [MacPaw Moonlock antivirus review](https://www.techradar.com/computing/macs/macpaw-moonlock-antivirus-review) — 2026-07-06; Independent Mac hands-on review; feature assessment is not a local process inventory.

## Sources

- [Moonlock product](https://macpaw.com/moonlock) (First Party)
- [Moonlock real-time protection](https://macpaw.com/support/moonlock/knowledgebase/real-time-protection) (First Party)
- [MacPaw permissions](https://macpaw.com/support/moonlock/knowledgebase/required-mac-os-permissions) (First Party)
- [May 2026 EtreCheck report](https://forums.macrumors.com/threads/how-to-find-memory-hog-37-gb-swap-used-after-boot.2482916/) (Third Party)
- [Moonlock terms](https://moonlock.com/terms-of-use) (First Party)
- [MacPaw company](https://macpaw.com/about) (First Party)
- [TechRadar Moonlock review](https://www.techradar.com/computing/macs/macpaw-moonlock-antivirus-review) (Third Party)
