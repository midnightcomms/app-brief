---
title: Windows Media Player
slug: windows-media-player
category: photo-video
summary: Microsoft's current Windows media library and playback app for local music and video, distributed in the Microsoft.ZuneMusic Store package.
vendor: Microsoft Corporation
website: https://apps.microsoft.com/detail/9wzdncrfj3pt
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Current Microsoft Store Media Player item 9WZDNCRFJ3PT; Microsoft.ZuneMusic package on Windows 10/11, distinct from the legacy Windows Media Player optional feature.
  source: https://learn.microsoft.com/en-us/answers/questions/5864724/how-to-stop-w11-multi-app-kiosk-mode-from-generati
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: Microsoft.Media.Player.exe
    role: Current Store Media Player image observed in 2024 and 2026 Windows crash reports; require Microsoft.ZuneMusic path guard
    source: https://learn.microsoft.com/en-us/answers/questions/5924416/system-hangs-with-no-dump-creation
    source_party: third-party
  - value: Music.UI.exe
    role: Historical Groove Music image in the same Store product lineage; context only and not a current Media Player selector
    detect: false
    source: https://www.windowsphoneinfo.com/threads/groove-player-stuerzt-ab.268077/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.ZuneMusic_
    role: Version-independent Windows Media Player Store package prefix; verify installed suffix and executable
    source: https://learn.microsoft.com/en-us/answers/questions/5924416/system-hangs-with-no-dump-creation
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Windows Media Player

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20Media%20Player%20app). No exact CPE was verified for Windows Media Player Store item 9WZDNCRFJ3PT and Microsoft.ZuneMusic app.

## Application brief

[Windows Media Player](https://apps.microsoft.com/detail/9wzdncrfj3pt) is Microsoft's current Windows 10/11 application for music and video playback, library management, playlists, and local file association. The Store identity is **9WZDNCRFJ3PT**. A [2026 Windows Update record](https://learn.microsoft.com/en-us/answers/questions/5864724/how-to-stop-w11-multi-app-kiosk-mode-from-generati) pairs that ID with `MICROSOFT.ZUNEMUSIC`; [Microsoft Q&A crash telemetry](https://learn.microsoft.com/en-us/answers/questions/5924416/system-hangs-with-no-dump-creation) shows the present `Microsoft.Media.Player.exe` image inside that package. The package identity retained the historical Zune/Groove name. It is distinct from the legacy Windows Media Player optional feature and `wmplayer.exe`.

## Operating system support

The ranked app is a **Windows desktop** Store product. [Microsoft's Store and support context](https://apps.microsoft.com/detail/9wzdncrfj3pt) covers Windows 10 and Windows 11 editions; package availability and codec behavior depend on OS release. No Mac or Linux native edition is asserted.

## Endpoint footprint

A [2026 Microsoft Q&A report](https://learn.microsoft.com/en-us/answers/questions/5924416/system-hangs-with-no-dump-creation) records `C:\Program Files\WindowsApps\Microsoft.ZuneMusic_11.2512.10.0_x64__8wekyb3d8bbwe\Microsoft.Media.Player.exe`. A separate [2024 crash report](https://learn.microsoft.com/en-us/answers/questions/4009793/media-player-for-windows-11-crashing-on-startup) shows the same process and package family at another version. The generated selector pairs the current executable with `Microsoft.ZuneMusic_`, allowing version variation. `Music.UI.exe` was a historical Groove Music image in the same lineage and is listed only as context. `wmplayer.exe` belongs to the legacy component.

## Network telemetry

Local media playback can occur offline. Store updates, optional album or media metadata, account features, and externally loaded content may produce network traffic, but no stable client-only hostname was verified for this Store image. Generic Microsoft domains do not prove an installation; correlate with the guarded process and package identity.

## Signing certificates

The [Store item](https://apps.microsoft.com/detail/9wzdncrfj3pt) names Microsoft as publisher, and observed paths use a Microsoft package identity. Those facts do not expose the current leaf Authenticode subject, issuer, serial number, or certificate fingerprint for `Microsoft.Media.Player.exe`. Verify the installed package and executable signatures before signer-based policy.

## Company and iconography

[Microsoft's company history](https://news.microsoft.com/about/) dates founding to **1975** in the **United States**. The Store page displays the current media-playback icon; older Zune and Groove icons can look different despite the retained package name. Iconography helps interpret a user report but is not endpoint attribution.

## Analyst notes

A guarded process hit shows a media app instance, not which file was opened or whether audio or video was played. Validate media file paths and formats, recent library activity, user context, and the actual package version. Treat unknown codecs, downloaded media, and shell file associations as separate investigative facts. Do not mistake the legacy `wmplayer.exe` process for this Store app.

## TPRM intake considerations

**Potential risk.** The app reads user-selected audio and video and parses potentially untrusted media formats. It can expose local media libraries and derived metadata through diagnostic or optional online features. File association changes and codec support vary by Windows build.

**Questions and evidence to request.** Confirm approved media formats and codec sources, library storage and privacy, Store update cadence, supported Windows builds, crash-report settings, network endpoints for optional metadata, code-signing baseline, vulnerability notification route, and whether the legacy player remains enabled in the environment.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:41:42Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware or vulnerability research story was verified as affecting this exact Store app. Codec or Windows OS advisories require an affected-product and version statement before being attributed to `Microsoft.ZuneMusic`.

## Sources

- [Windows Media Player Store item 9WZDNCRFJ3PT](https://apps.microsoft.com/detail/9wzdncrfj3pt) (Third party; ranked product identity)
- [2026 Windows Update ID-to-package mapping](https://learn.microsoft.com/en-us/answers/questions/5864724/how-to-stop-w11-multi-app-kiosk-mode-from-generati) (Third party; exact Store ID and Microsoft.ZuneMusic)
- [2026 Media Player image and path report](https://learn.microsoft.com/en-us/answers/questions/5924416/system-hangs-with-no-dump-creation) (Third party; current process and package)
- [Independent 2024 image and path report](https://learn.microsoft.com/en-us/answers/questions/4009793/media-player-for-windows-11-crashing-on-startup) (Third party; corroboration)
- [Historical Groove Music path and process](https://www.windowsphoneinfo.com/threads/groove-player-stuerzt-ab.268077/) (Third party; context only)
- [Microsoft company history](https://news.microsoft.com/about/) (First party; founding year and country)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20Media%20Player%20app) (Third party; CPE review)
