---
title: Elmedia Video Player
slug: elmedia-video-player
category: media
summary: macOS audio and video player with subtitle tools and optional streaming to network media devices.
vendor: ELTIMA LLC
website: https://mac.eltima.com/mediaplayer.html
chart_aliases:
- source_type: macos
  source_id: '1044549675'
  name: Elmedia Video Player
  identity_source: https://apps.apple.com/be/app/elmedia-video-player/id1044549675
  corroboration_source: https://mac.eltima.com/mediaplayer.html
  scope_note: Apple lookup and inspected older app bundle share com.eltima.elmedia6.mas; that Store sandboxed ID differs from the direct-download app. Executable name is inspected at older version and current Store image should be verified.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 1044549675, bundle com.eltima.elmedia6.mas; this card does not transfer its path to the separately distributed Mac build.
  source: https://itunes.apple.com/lookup?id=1044549675&country=us
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Elmedia Video Player
      role: Main Mach-O executable named by inspected CFBundleExecutable for the exact Store bundle ID
      source: https://develop.doesitarm.com/app/elmedia-video-player/
      source_party: third-party
    paths:
    - value: /Applications/Elmedia Video Player.app/Contents/MacOS/Elmedia Video Player
      role: Mac app image path inferred from inspected executable and application bundle name
      source: https://develop.doesitarm.com/app/elmedia-video-player/
      source_party: third-party
recent_research: []
---

# Elmedia Video Player

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Elmedia+Video+Player). NVD search did not establish an exact CPE for the reviewed Elmedia Video Player product. Similar names and other editions are excluded.

## Application brief

[Elmedia Video Player](https://mac.eltima.com/mediaplayer.html) plays local audio and video files, manages subtitles and playlists, and can stream media to AirPlay, Chromecast, and DLNA devices. The [Apple listing](https://itunes.apple.com/lookup?id=1044549675&country=us) identifies Mac App Store item `1044549675`, seller ELTIMA LLC, and bundle ID `com.eltima.elmedia6.mas`. A [2026 third-party comparison](https://note.com/quicktimer/n/n46cf617023cc) distinguishes that sandboxed Store bundle from the direct-download Elmedia build with a different ID. Installing one channel does not prove the other.

## Operating system support

The reviewed app is a **macOS** media player. Its exact Mac App Store minimum OS should be checked in [Apple product lookup](https://itunes.apple.com/lookup?id=1044549675&country=us) before deployment. Windows, Linux, and mobile devices may be streaming targets or content sources but are not host OS installations of this charted app.

## Endpoint footprint

A [third-party inspected bundle inventory](https://develop.doesitarm.com/app/elmedia-video-player/) for `com.eltima.elmedia6.mas` records `CFBundleExecutable` and `CFBundleName` as `Elmedia Video Player`. Combined with the [current Apple item](https://itunes.apple.com/lookup?id=1044549675&country=us), this supports the main image name and `/Applications/Elmedia Video Player.app/Contents/MacOS/Elmedia Video Player` bundle selector. The inspected version is 7.17 while the current Store listing is later, so verify the installed `Info.plist`, signature, and bundle path before enforcing a rule. Do not substitute the direct-download `com.Eltima.ElmediaPlayer` bundle.

## Network telemetry

The [vendor product page](https://mac.eltima.com/mediaplayer.html) describes local playback and streaming to user-selected media devices. The App Store listing also describes subtitle lookup. Destination addresses therefore vary by receiver and configured service; no single domain is a reliable product presence detector. Inspect the process, device discovery, receiver, and user playback activity together.

## Signing certificates

Apple lists **ELTIMA LLC** as seller, but an installed App Store signing leaf, Team ID, and fingerprint were not sampled. The Store and direct-download bundle IDs differ, so verify both channel and signature locally.

## Company and iconography

An [Eltima first-party document](https://www.eltima.com/files/Recover_PDF_Password.pdf) describes Eltima Software as an American company founded in **2000** and names Elmedia among its products; the Apple seller is **ELTIMA LLC**, whose exact incorporation date was not independently verified. The [vendor site](https://mac.eltima.com/mediaplayer.html) shows the current blue playback icon. Visual branding cannot distinguish sandboxed and direct-download apps.

## Analyst notes

Local playback of untrusted files and subtitle retrieval can expose parsers to malformed content. Streaming traffic can also be expected in legitimate media workflows. Check installed bundle ID, image path, file origin, receiver, user session, and version; a name-only match may describe a different Elmedia channel.

## TPRM intake considerations

**Potential risk.** Media files and subtitles may be untrusted input; optional discovery and streaming can expose content to local-network devices. Some files may contain licensed or personal material.

**Questions and evidence to request.** Confirm approved media sources, subtitle-provider use, local-network permissions, receiver allowlist, content retention, update channel, signing, vulnerability response, telemetry, and offboarding. Establish whether Store sandboxing changes access relative to direct downloads.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:23:34Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story published in the six months before this review was verified for the exact sandboxed Mac App Store bundle.

## Sources

- [Vendor Elmedia player capabilities and icon](https://mac.eltima.com/mediaplayer.html) (First party; reviewed 2026-12-28 UTC)
- [Apple exact Mac App Store bundle lookup](https://itunes.apple.com/lookup?id=1044549675&country=us) (Third party; reviewed 2026-12-28 UTC)
- [Inspected matching Store bundle metadata](https://develop.doesitarm.com/app/elmedia-video-player/) (Third party; older version; reviewed 2026-12-28 UTC)
- [Store versus direct-download bundle comparison](https://note.com/quicktimer/n/n46cf617023cc) (Third party; 2026-08-14; reviewed 2026-12-28 UTC)
- [Eltima company history document](https://www.eltima.com/files/Recover_PDF_Password.pdf) (First party; business history, incorporation not independently verified; reviewed 2026-12-28 UTC)
