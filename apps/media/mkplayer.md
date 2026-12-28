---
title: MKPlayer
slug: mkplayer
category: media
summary: Mac media player for local video and audio, subtitles, AirPlay, supported smart-TV streaming, and Safari handoff.
vendor: Rocky Sand Studio Ltd.
website: https://rockysandstudio.com/mkplayer/
chart_aliases:
- source_type: macos
  source_id: '1335612105'
  name: MKPlayer - MKV & Media Player
  identity_source: https://apps.apple.com/us/app/mkplayer-mkv-media-player/id1335612105
  corroboration_source: https://rockysandstudio.com/mkplayer/
  scope_note: The developer links this exact Mac App Store ID. The observed Applications bundle and independently analyzed MKPlayer binary are Mac product evidence from older builds; verify current bundle identity, installation path, and version.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: macOS
  scope: Mac App Store product 1335612105; installed bundle and binary observations below are product-specific but historical.
  source: https://apps.apple.com/us/app/mkplayer-mkv-media-player/id1335612105
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: MKPlayer
      role: Product binary name from an independent analysis of the signed Mac App Store application; correlate with bundle path and ID.
      source: https://desktopinsights.com/apps/mkplayer
      source_party: third-party
    paths:
    - value: /Applications/MKPlayer.app/
      role: Installed product bundle path in an independent Mac diagnostic inventory; location may differ for user-local installations.
      source: https://forums.macg.co/threads/imac-retina-4k-21-5-inch-2017-8go-ram-seteint-tout-seul-inopinement-aleatoirement.1388677/
      source_party: third-party
recent_research: []
---

# MKPlayer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=MKPlayer). NVD search did not establish an exact CPE for the reviewed MKPlayer product. Similar names and other editions are excluded.

## Application brief

[MKPlayer](https://rockysandstudio.com/mkplayer/) plays local video and audio files on macOS, including MKV containers, multiple audio tracks, external subtitles, and common media formats. Its App Store description also identifies Safari extension handoff and AirPlay or compatible smart-TV playback as optional features. The [developer's download link](https://rockysandstudio.com/mkplayer/) resolves to Mac App Store product `1335612105`; the [Apple listing](https://apps.apple.com/us/app/mkplayer-mkv-media-player/id1335612105) names Rocky Sand Studio Ltd. as developer. This Mac-only package is the chart identity reviewed here.

## Operating system support

The reviewed app is **macOS only**. The App Store listing classifies it as a Mac application, and the developer describes Mac-specific playback and Safari integration. This card does not assert a Windows or Linux MKPlayer build, nor that a similarly named package on another platform has the same publisher or telemetry.

## Endpoint footprint

An [independent macOS application analysis](https://desktopinsights.com/apps/mkplayer) identifies the signed product binary as `MKPlayer` and its publisher as Rocky Sand Studio Ltd. An unrelated [Mac diagnostic inventory](https://forums.macg.co/threads/imac-retina-4k-21-5-inch-2017-8go-ram-seteint-tout-seul-inopinement-aleatoirement.1388677/) lists `/Applications/MKPlayer.app` on a user's machine. The catalog combines the process name with the observed bundle prefix `/Applications/MKPlayer.app/`. This is a historical, product-scoped presence hunt; it does not assert the precise `Contents/MacOS` leaf path, current version, or a universal installation location. Confirm the actual bundle identifier, Team ID, signature, and image path on an endpoint. The Safari extension may run in a browser-host process and should not be inferred from the `MKPlayer` image alone.

## Network telemetry

The [vendor and App Store feature descriptions](https://rockysandstudio.com/mkplayer/) include TV streaming, AirPlay, Safari handoff, and opening media found on websites. These functions can produce local-network discovery, media transfer, or web traffic, depending on user action and device compatibility. No stable destination exclusive to the Mac app was established for a network detection. Pair connections with the `MKPlayer` image, local peer or service, and user-initiated playback; generic AirPlay or Safari traffic is not proof of this installation.

## Signing certificates

[Desktop Insights' binary review](https://desktopinsights.com/apps/mkplayer) describes the analyzed Mac app as signed and notarized and shows Apple Mac OS Application Signing as the signing authority category. It does not provide a currently verified leaf subject, serial, fingerprint, or Team ID for the App Store build. Obtain the installed app's `codesign` details and compare them to the exact Store product before relying on a signer-only rule.

## Company and iconography

The [developer site](https://rockysandstudio.com/) identifies Rocky Sand Studio as the publisher of Mac applications, including MKPlayer. Its [privacy policy](https://rockysandstudio.com/privacy.html) names **Rocky Sand Studio Ltd.** as the service operator. A company founding or incorporation year and legal country of origin were not established from the reviewed sources. The [official MKPlayer page](https://rockysandstudio.com/mkplayer/) and [Apple listing](https://apps.apple.com/us/app/mkplayer-mkv-media-player/id1335612105) provide product-specific icon and screenshot references; do not use icon similarity to identify a package.

## Analyst notes

Media parsing, subtitle loading, and Safari handoff are expected behaviors for this player. A launch event is an application presence lead, not proof that a sensitive file was opened or streamed. Review the media source and destination, Safari extension activation, installed version, bundle ID, and signing identity before attributing a network event. The observed process and bundle data come from older third-party inspections and should be rechecked against a current installation.

## TPRM intake considerations

**Potential risk.** MKPlayer can parse untrusted media and subtitles and may send playback to smart TVs or AirPlay devices. Safari handoff and app permissions may expose web URLs or local media paths to the app. The developer's [service-wide privacy policy](https://rockysandstudio.com/privacy.html) describes possible usage and device data collection but does not separate every MKPlayer feature, so data flows need product-specific confirmation.

**Questions and evidence to request.** Establish approved media classes, whether Safari integration or TV streaming is needed, local network discovery and transfer controls, update and signer verification, vulnerability disclosure and support contacts, data retention, telemetry, and offboarding. Ask for the exact legal contracting entity and region, and confirm whether optional purchases, in-app features, or browser extensions are permitted on managed devices.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:21:46Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security, malware, or threat-intelligence article was verified as specifically discussing **MKPlayer by Rocky Sand Studio Ltd.** Search results about unrelated packages named `mkplayer` are excluded from this product record.

## Sources

- [Developer product page, features, Store link, and iconography](https://rockysandstudio.com/mkplayer/) (First party)
- [Mac App Store product 1335612105](https://apps.apple.com/us/app/mkplayer-mkv-media-player/id1335612105) (Third-party Store)
- [Independent Mac binary and signing analysis](https://desktopinsights.com/apps/mkplayer) (Third party)
- [Independent installed Applications bundle inventory](https://forums.macg.co/threads/imac-retina-4k-21-5-inch-2017-8go-ram-seteint-tout-seul-inopinement-aleatoirement.1388677/) (Third party)
- [Developer app catalog](https://rockysandstudio.com/) (First party)
- [Developer service-wide privacy policy](https://rockysandstudio.com/privacy.html) (First party)
- [NVD product CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=MKPlayer) (Third party)
