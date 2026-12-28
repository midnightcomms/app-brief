---
title: Silicio
slug: silicio
category: music
summary: macOS desktop music controller with a mini player, album-art widgets, shortcuts, and playback notifications.
vendor: Jan Bolz
website: https://apps.apple.com/us/app/silicio-widgets-mini-player/id933627574
chart_aliases:
- source_type: macos
  source_id: '933627574'
  name: 'Silicio: Widgets + Mini Player'
  identity_source: https://apps.apple.com/us/app/silicio-widgets-mini-player/id933627574
  corroboration_source: https://itunes.apple.com/lookup?id=933627574&country=us
  scope_note: Apple lookup names de.janbolz.silicio and Jan Bolz for this exact Mac item; inspected v3.3.1 bundle has the same ID, executable Silicio, and bundle name Silicio. The image path is supported by historical bundle and Store receipt observations; verify current v3.7.4 locally.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 933627574, bundle de.janbolz.silicio; current listing requires macOS 10.13 or later.
  source: https://itunes.apple.com/lookup?id=933627574&country=us
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Silicio
      role: Main image from inspected Mac app bundle with exact App Store bundle ID
      source: https://develop.doesitarm.com/app/silicio/
      source_party: third-party
    paths:
    - value: /Applications/Silicio.app/Contents/MacOS/Silicio
      role: Main image path derived from inspected bundle, with Applications bundle corroborated by Store installer log
      source: https://develop.doesitarm.com/app/silicio/
      source_party: third-party
recent_research: []
---

# Silicio

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Silicio). NVD search did not establish an exact CPE for the reviewed Silicio product. Similar names and other editions are excluded.

## Application brief

[Silicio](https://apps.apple.com/us/app/silicio-widgets-mini-player/id933627574) adds a desktop mini player and widgets with album art, playback controls, song-change notifications, and keyboard shortcuts. The Mac App Store description names Apple Music, iTunes, and Spotify integration. [Apple lookup](https://itunes.apple.com/lookup?id=933627574&country=us) binds exact item `933627574` to `de.janbolz.silicio`, seller Jan Bolz, and current version 3.7.4. Silicio controls other playback applications; it is not itself a streaming catalog or an installed Spotify/Apple Music proof.

## Operating system support

Apple lists this as a **macOS-only** desktop item requiring macOS 10.13 or later. No Windows or Linux build was verified for this product. An [older independent binary inspection](https://develop.doesitarm.com/app/silicio/) found an Intel build; a [newer third-party scan](https://desktopinsights.com/apps/silicio?platform=macos) describes v3.7.3 as universal, so confirm architecture on the installed version rather than assuming historical Intel-only status.

## Endpoint footprint

An [inspected v3.3.1 Info.plist](https://develop.doesitarm.com/app/silicio/) records `CFBundleIdentifier=de.janbolz.silicio`, `CFBundleName=Silicio`, and `CFBundleExecutable=Silicio`. A separate [2021 Mac App Store installer log](https://www.hackintosh-forum.de/attachment/171412-log-pdf/) records a Store receipt written into `Applications/Silicio.app` for package `de.janbolz.silicio`. Together they support `/Applications/Silicio.app/Contents/MacOS/Silicio` as a historically observed bundle and derived main image path. These older records do not sample the current 3.7.4 binary; verify the actual bundle location, executable, and signature before enforcing. No stable per-user data folder was verified.

## Network telemetry

Silicio may receive playback metadata from local player APIs and can integrate with streaming or information services, but no product-exclusive destination was verified. The inspected older bundle declares Apple Events access for playback control and includes exceptions for music artwork domains; these are metadata, not proof of current network flows. Attribute flows with the app process, user action, and selected integration. Music streaming to Spotify or Apple Music does not establish Silicio presence.

## Signing certificates

Apple lists **Jan Bolz** as seller, but no current Team ID, signing certificate leaf, serial, or fingerprint was sampled for `de.janbolz.silicio`. Verify the installed Mac bundle signature independently.

## Company and iconography

The App Store lists **Jan Bolz** as the individual provider and marks this item as a non-trader in the European listing. A legal business incorporation year and country of origin were not established; the listing's `2014–2026` copyright span is a product history clue, not a company founding date. The Store icon and product screenshots show a compact album-art player; icon appearance is not authenticity evidence.

## Analyst notes

The app's Apple Events and keyboard shortcut permissions let it read playback state and control other music apps. Review consent, which player was controlled, whether media metadata contains personal information, and whether optional external integration is enabled. A Silicio process alone does not imply music files were copied or streamed by Silicio.

## TPRM intake considerations

**Potential risk.** Media metadata and account-linked scrobbling may disclose listening habits. Automation permissions allow control of other apps, and unsupported old versions may need enterprise update review.

**Questions and evidence to request.** Confirm approved music services, Apple Events permissions, account tokens and Last.fm settings, metadata sharing, local retention, update channel, app signature, support and vulnerability process, and offboarding or permission revocation.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:40:46Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific, dated security or malware research story about the official Silicio Mac App Store package was verified in the past six months.

## Sources

- [Exact Mac App Store item, capabilities, and provider](https://apps.apple.com/us/app/silicio-widgets-mini-player/id933627574) (Third party; reviewed 2026-12-28 UTC)
- [Apple lookup with bundle ID and current version](https://itunes.apple.com/lookup?id=933627574&country=us) (Third party; exact Mac item; reviewed 2026-12-28 UTC)
- [Inspected Silicio v3.3.1 bundle metadata](https://develop.doesitarm.com/app/silicio/) (Third party; historical endpoint observation; reviewed 2026-12-28 UTC)
- [Historical Mac App Store install log and Silicio bundle receipt](https://www.hackintosh-forum.de/attachment/171412-log-pdf/) (Third party; 2021 Store observation; reviewed 2026-12-28 UTC)
- [Third-party current-generation architecture scan](https://desktopinsights.com/apps/silicio?platform=macos) (Third party; v3.7.3 scope; reviewed 2026-12-28 UTC)
