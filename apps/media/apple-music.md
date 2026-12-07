---
title: Apple Music
slug: apple-music
category: media
summary: Apple's subscription music service and library player, including the Windows Store app and built-in Mac Music client.
vendor: Apple Inc.
website: https://www.apple.com/apple-music/
updated: '2026-12-07'
updated_utc: '2026-12-07T03:02:20Z'
supported_os:
- name: Windows
  scope: Native Apple Music Microsoft Store app 9PFHDD62MXS1; this is separate from iTunes and Apple Devices.
  source: https://support.apple.com/en-us/118290
  source_party: first-party
- name: macOS
  scope: Built-in Music app provides access to the same Apple Music service; it is not the Windows Store package.
  source: https://support.apple.com/en-euro/guide/music/mus36265ad9/mac
  source_party: first-party
- name: Linux
  scope: Apple Music web player at music.apple.com in a supported browser; no native Linux binary is attributed to this card.
  source: https://support.apple.com/guide/music-web/welcome/web
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: AppleMusic.exe
    role: Main Windows Store Apple Music process observed under the exact AppleInc.AppleMusicWin package family
    source: https://www.bleepingcomputer.com/forums/t/816936/one-friend-has-unknown-rootkit-infection/
    source_party: third-party
  - value: AMPLibraryAgent.exe
    role: Media-library helper observed in the same Windows Store package; correlate with package path before attribution
    source: https://www.bleepingcomputer.com/forums/t/816936/one-friend-has-unknown-rootkit-infection/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\AppleInc.AppleMusicWin_
    role: Versioned Windows Store package root containing AppleMusic.exe and AMPLibraryAgent.exe; confirm family nzyj5cx40ttqa
    source: https://www.bleepingcomputer.com/forums/t/816936/one-friend-has-unknown-rootkit-infection/
    source_party: third-party
  domains:
  - value: music.apple.com
    role: Official Apple Music web player; browser access does not prove installation of the Windows or Mac client
    detect: false
    source: https://support.apple.com/guide/music-web/welcome/web
    source_party: first-party
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Music
      role: Built-in Mac Music process; combine with exact system app path to distinguish other processes named Music
      source: https://discussions.apple.com/thread/255469801
      source_party: third-party
    paths:
    - value: /System/Applications/Music.app/Contents/MacOS/Music
      role: Built-in macOS Music executable path in an Apple Community crash diagnostic
      source: https://discussions.apple.com/thread/255469801
      source_party: third-party
recent_research: []
---

# Apple Music

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Apple+Music). Historical apple:music entries have platform-specific scope, including Android; no exact mapping was verified for the AppleInc.AppleMusicWin Store app or current built-in Mac Music client.

## Application brief

[Apple Music](https://www.apple.com/apple-music/) provides a subscription catalog, streaming playback, playlists, recommendations, and an optional synchronized personal library. Apple's [Windows guide](https://support.apple.com/en-gb/guide/music-windows/mus19e7bc658/windows) documents the native Music app; its [dedicated-app guidance](https://support.apple.com/en-us/118290) distinguishes Apple Music, Apple TV, Apple Devices, and iTunes on Windows. The Mac uses the built-in Music app, while [music.apple.com](https://support.apple.com/guide/music-web/welcome/web) exposes a browser player. A user may play local media, stream catalog content, or use both, so client installation alone does not prove a subscription or cloud-library sync.

## Endpoint footprint

A [June 2026 user diagnostic posted to BleepingComputer](https://www.bleepingcomputer.com/forums/t/816936/one-friend-has-unknown-rootkit-infection/) lists `AppleMusic.exe` and `AMPLibraryAgent.exe` under `C:\Program Files\WindowsApps\AppleInc.AppleMusicWin_1.1540.23042.0_x64__nzyj5cx40ttqa\`. The lines are firewall-rule records with an `Apple Inc.` signature column, so they establish file paths and reported signer names, not that either process ran or made a network connection. Generated Windows hunts pair the process names with the Store package prefix; verify the complete family suffix, installed version, and package registration. The Windows per-user package state can include library and authentication caches; avoid treating a cache directory as an executable path.

On Mac, an [Apple Community crash diagnostic](https://discussions.apple.com/thread/255469801) records `Music` at `/System/Applications/Music.app/Contents/MacOS/Music`. That is a built-in system app, not the Windows Store package. Correlate its process path with the code signature and user account. Linux browser access has no reviewed native process or path and is a research gap for endpoint-only presence hunting.

## Operating system support

Apple documents the [Windows app](https://support.apple.com/en-us/118290), [Music on Mac](https://support.apple.com/en-euro/guide/music/mus36265ad9/mac), and the [web player](https://support.apple.com/guide/music-web/welcome/web), which can be used without installing a music app. The Windows Store ID 9PFHDD62MXS1 and the Mac's system Music bundle are different installation identities for the same service. Do not infer Windows installation from browser or Mac telemetry.

## Network telemetry

Streaming, catalog browsing, artwork, account authentication, and [Sync Library](https://support.apple.com/en-gb/118285) may create Apple service traffic; playback of downloaded or imported local music may not. `music.apple.com` identifies the web entry point, but a browser connection cannot distinguish a native Windows client. Investigate process-attributed destinations, TLS identity, Apple account state, and user activity before inferring library upload or streaming. No hostname-only installation detector is emitted.

## Signing certificates

The [2026 diagnostic](https://www.bleepingcomputer.com/forums/t/816936/one-friend-has-unknown-rootkit-infection/) reports `Apple Inc.` for the two Store-package executable paths. This supports a signer-name observation, with no certificate serial, thumbprint, issuer, or expiry. Verify the installed AppX signature and binary Authenticode chain before using a signer-based allowlist. Apple's Store publisher label is separate evidence from a measured executable signature.

## Company and iconography

[Apple says](https://www.apple.com/newsroom/2026/03/apple-to-celebrate-50-years-of-thinking-different/) it was founded on 1 April 1976 in the United States. Its [Apple Music product page](https://www.apple.com/apple-music/) and [Microsoft Store listing](https://www.microsoft.com/en-us/p/apple-music/9pfhdd62mxs1) are the first-party and distribution-channel icon references. The service identity, Windows Store package, and macOS system app should be tracked separately in software inventory even though they share Apple Music branding.

## Analyst notes

Separate installation, launch, login, streaming, local playback, and synchronized-library use. Correlate Store package registration or Mac system-app path with signer, process tree, Apple ID policy, library settings, and network events. `AMPLibraryAgent.exe` is a media helper in the observed package; a generic helper process or Apple domain alone is weaker evidence. The [Windows listening-history setting](https://support.apple.com/en-by/guide/music-windows/mus4130f48/windows) illustrates that user activity and recommendation data can be account-linked.

## TPRM intake considerations

**Potential risk.** Account login, listening history, personal libraries, and synchronized media introduce privacy and data-transfer questions. The app may hold local media and authentication state; enterprise devices may also have licensing and acceptable-use restrictions. Downloaded or imported content can differ from streamed catalog data.

**Questions and evidence to request.** Confirm whether personal Apple Accounts are permitted, whether Sync Library and listening history may be enabled, content and subscription licensing, account offboarding, cache retention, regional processing terms, update channel, package and signer validation, device restrictions, and support ownership. Record whether use is via Windows Store, built-in Mac Music, or browser. Evaluate Apple account and media-service terms for the intended business use.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T02:50:35Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware research published in the past six months was verified as specifically discussing the legitimate Windows Store or built-in Mac Apple Music client. Lookalike download pages and unrelated Apple-platform advisories require separate product attribution.

## Sources

- [Apple Music product and icon](https://www.apple.com/apple-music/) (First party)
- [Apple Windows Music guide](https://support.apple.com/en-gb/guide/music-windows/mus19e7bc658/windows) (First party)
- [Apple Windows dedicated-app guidance](https://support.apple.com/en-us/118290) (First party)
- [Apple Mac Music guide](https://support.apple.com/en-euro/guide/music/mus36265ad9/mac) (First party)
- [Apple Music web player guide](https://support.apple.com/guide/music-web/welcome/web) (First party)
- [Apple Sync Library guidance](https://support.apple.com/en-gb/118285) (First party)
- [Apple Windows listening-history setting](https://support.apple.com/en-by/guide/music-windows/mus4130f48/windows) (First party)
- [Microsoft Store identity](https://www.microsoft.com/en-us/p/apple-music/9pfhdd62mxs1) (Third party; Store metadata)
- [Windows package executable, path, and signer observation](https://www.bleepingcomputer.com/forums/t/816936/one-friend-has-unknown-rootkit-infection/) (Third party; user diagnostic)
- [Mac process and path crash observation](https://discussions.apple.com/thread/255469801) (Third party; user diagnostic)
- [Apple founding statement](https://www.apple.com/newsroom/2026/03/apple-to-celebrate-50-years-of-thinking-different/) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Apple+Music) (Third party)
