---
title: MusicBee
slug: musicbee
category: music
summary: Windows music library manager and player with tagging, CD ripping, conversion, device sync, and optional plugins.
vendor: Steven Mayall
website: https://getmusicbee.com/
chart_aliases:
- source_type: windows
  source_id: 9P4CLT2RJ1RS
  name: MusicBee
  identity_source: https://apps.microsoft.com/detail/9p4clt2rj1rs
  corroboration_source: https://getmusicbee.com/forum/index.php?topic=20160.15
  scope_note: The developer linked the exact Store ID. Independent Store-installation reports pair MusicBee.exe with 50072StevenMayall.MusicBee_ WindowsApps package paths; their 2018 and 2021 versions are historical and current build details need confirmation.
updated: '2026-12-25'
updated_utc: '2026-12-25T16:40:36Z'
supported_os:
- name: Windows
  scope: Microsoft Store Windows 10 edition for this chart identity; vendor also offers conventional Windows 7, 8, 10, and 11 installer and portable editions with different paths.
  source: https://getmusicbee.com/downloads/
  source_party: first-party
indicators:
  binaries:
  - value: MusicBee.exe
    role: Store package Win32 music player executable observed under the MusicBee package family
    source: https://forums.winstep.net/phpbb2/viewtopic.php?f=2&t=10813
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\50072StevenMayall.MusicBee_
    role: Version-independent Microsoft Store package prefix observed with MusicBee.exe
    source: https://forums.winstep.net/phpbb2/viewtopic.php?f=2&t=10813
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
windows_process_path_guard: true
---

# MusicBee

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=MusicBee). The reviewed NVD keyword search for MusicBee returned no exact current application CPE. Similar names, distribution wrappers, and dependencies are excluded.

## Application brief

[MusicBee](https://getmusicbee.com/) manages local audio libraries and provides playback, metadata tagging, CD ripping, transcoding, playlist and podcast management, device sync, internet radio, and optional plugins and skins. The [vendor download page](https://getmusicbee.com/downloads/) separates installer, portable, and Windows Store editions and describes Store auto-updates. Developer Steven Mayall [linked the exact ranked Store item 9P4CLT2RJ1RS](https://getmusicbee.com/forum/index.php?topic=20160.15) on the product forum in October 2017. The Store package is a bridged desktop app according to that discussion, not evidence of a native UWP rewrite.

## Operating system support

The reviewed chart item is the **Windows Store edition**. The [vendor download page](https://getmusicbee.com/downloads/) advertises general MusicBee releases for Windows 7, 8, 10, and 11, while calling the Store edition a Windows 10 offering. No supported native macOS or Linux build is claimed in this brief. Do not transfer the Store path to installer or portable installations.

## Endpoint footprint

An independent [Winstep forum report](https://forums.winstep.net/phpbb2/viewtopic.php?f=2&t=10813) records the Store package application ID `50072StevenMayall.MusicBee_kcr266et74avj!MusicBeePackage` and executable `C:\Program Files\WindowsApps\50072stevenmayall.musicbee_3.2.3.0_x86__kcr266et74avj\win32\musicbee.exe`. A separate [MusicBee forum user report](https://getmusicbee.com/forum/index.php?topic=7221.555) independently names the same versioned `WindowsApps` package directory and `MusicBee.exe` when configuring the Store app. A [2021 endpoint inventory](https://www.trojaner-board.de/201631-link-geklickt-vorsichtshalber-systemcheck-bitte-beachten-6-initiale-posts-wegen-laenge-logs.html) later records the same family at version 3.4.0.0. The generated detector pairs process name with version-independent `50072StevenMayall.MusicBee_` prefix; file path comparison is case-insensitive on Windows. These observations are historical and do not claim the current Store version uses the same subdirectory layout. Confirm the installed package and image path.

## Network telemetry

MusicBee supports optional internet radio, podcast retrieval, metadata or artwork lookup, plugins, and streaming integrations. Destinations vary with user choices and services. No stable MusicBee-only hostname was verified for Store installation; `getmusicbee.com` visits can be browser documentation or download activity. Investigate process-owned connections alongside library actions and configured integrations rather than treating a domain alone as presence.

## Signing certificates

The observed Store package family contains **Steven Mayall**, and the [Store listing](https://apps.microsoft.com/detail/9p4clt2rj1rs) and [vendor forum](https://getmusicbee.com/forum/index.php?topic=20160.15) associate him with this product. That is a publisher identity, not a validated file-signing certificate. A current Store `MusicBee.exe` leaf subject, serial, and fingerprint were not established; inspect the installed package and EXE signatures before signer-based policy.

## Company and iconography

MusicBee is attributed to individual developer **Steven Mayall** by the [vendor forum](https://getmusicbee.com/forum/index.php?topic=20160.15) and [third-party software coverage](https://www.computerbase.de/news/apps/kostenloser-musik-player-musicbee-3-6-bringt-zahlreiche-neuerungen.91808/). The product dates to **2008**, with a [third-party historical account](https://googlesystem.blogspot.com/2010/03/musicbee-web-centric-music-manager.html) reporting its first version in December of that year. No incorporated MusicBee company or developer country of origin was reliably established in this review; do not infer one from a localized Store page. The [official site](https://getmusicbee.com/) is the current logo and bee icon reference; visual branding alone is not identity proof.

## Analyst notes

MusicBee can read and rewrite media files and metadata across broad library roots. Plugins may execute inside the player process and can have different publishers or versions. Presence of `MusicBee.exe` outside the Store prefix can be a legitimate installer or portable build; use package registration, path, file hash, and signature to resolve edition and provenance.

## TPRM intake considerations

**Potential risk.** Library scans and tag editing can expose or modify files on local and mapped drives. Plugins, skins, streaming, and internet metadata lookup add third-party code and network connections. Device syncing can copy media to unmanaged devices. **Questions and evidence to request.** Define approved media roots, plugin policy, metadata-provider and radio destinations, network/privacy settings, device-sync permissions, Store versus installer update channel, licensing terms, support model, backup and rollback for metadata edits, patch notice cadence, signer evidence, and offboarding of plugins and cached library data.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-25 through 2026-12-25 UTC; checked 2026-12-25T16:29:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware, exploit, or product-specific security research story was verified for this exact Store edition. Plugin and media-parser findings should be reviewed against the installed component inventory before attribution.

## Sources

- [MusicBee official site](https://getmusicbee.com/) (First party; features and icon)
- [MusicBee download editions](https://getmusicbee.com/downloads/) (First party; OS and distribution scope)
- [Developer's exact Store item link](https://getmusicbee.com/forum/index.php?topic=20160.15) (First party; Store ID 9P4CLT2RJ1RS)
- [Microsoft Store MusicBee item](https://apps.microsoft.com/detail/9p4clt2rj1rs) (Store metadata; ranked identity)
- [Store package executable path and app ID](https://forums.winstep.net/phpbb2/viewtopic.php?f=2&t=10813) (Third party; 2018 observation)
- [Independent Store package path report](https://getmusicbee.com/forum/index.php?topic=7221.555) (Third party, user-submitted)
- [Later Store package-family inventory](https://www.trojaner-board.de/201631-link-geklickt-vorsichtshalber-systemcheck-bitte-beachten-6-initiale-posts-wegen-laenge-logs.html) (Third party; 2021 version)
- [Product origin reporting](https://www.computerbase.de/news/apps/kostenloser-musik-player-musicbee-3-6-bringt-zahlreiche-neuerungen.91808/) and [early release account](https://googlesystem.blogspot.com/2010/03/musicbee-web-centric-music-manager.html) (Third party)
