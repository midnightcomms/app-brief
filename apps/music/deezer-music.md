---
title: Deezer Music
slug: deezer-music
category: music
summary: Deezer desktop music-streaming client with account playlists, Flow recommendations, and offline
  listening.
vendor: Deezer SA
website: https://www.deezer.com/
chart_aliases:
- source_type: windows
  source_id: 9NBLGGH6J7VV
  name: Deezer Music
  identity_source: https://www.microsoft.com/fr-fr/p/deezer-music/9nblggh6j7vv
  corroboration_source: https://pt.deezercommunity.com/sobre-musica-e-funcionalidades-132/deezer-fechando-no-windows-10-24881
  scope_note: Deezer first-party launch links exact Store ID; a user fault log places Deezer.exe inside
    Deezer.62021768415AF_ and a separate file inventory corroborates the package. Direct installer excluded.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:37:14Z'
supported_os:
- name: Windows
  scope: Deezer desktop client, including Store product 9NBLGGH6J7VV; direct installer is a separate path.
  source: https://newsroom-deezer.com/fr/2016/07/deezer-lance-la-version-finalisee-de-son-application-pour-windows-10/
  source_party: first-party
- name: macOS
  scope: Deezer desktop direct download; Mac executable/path not verified in this review.
  source: https://en.deezercommunity.com/desktop-app-and-web-player-65/tip-download-link-for-desktop-app-win-mac-70463
  source_party: first-party
indicators:
  binaries:
  - value: Deezer.exe
    role: Observed Microsoft Store Deezer Music process in Deezer.62021768415AF package
    source: https://pt.deezercommunity.com/sobre-musica-e-funcionalidades-132/deezer-fechando-no-windows-10-24881
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Deezer.62021768415AF_
    role: Version-independent Store package prefix; historical 4.17 and 5.30 builds observed
    source: https://pt.deezercommunity.com/sobre-musica-e-funcionalidades-132/deezer-fechando-no-windows-10-24881
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
---

# Deezer Music

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Deezer%20Music). No exact NVD CPE was established for Deezer Music and the reviewed package/edition; adjacent products and components are excluded.

## Application brief

[Deezer](https://www.deezer.com/) streams licensed music and podcasts, synchronizes playlists and account history, and offers qualifying offline playback. Deezer's [2016 Windows release](https://newsroom-deezer.com/fr/2016/07/deezer-lance-la-version-finalisee-de-son-application-pour-windows-10/) links product **9NBLGGH6J7VV**. The service also has a Mac desktop client; this card's executable selector is for the Windows Store package.

## Endpoint footprint

A [Deezer community Windows fault log](https://pt.deezercommunity.com/sobre-musica-e-funcionalidades-132/deezer-fechando-no-windows-10-24881) records `C:\Program Files\WindowsApps\Deezer.62021768415AF_4.17.20.0_x86__q7m17pa7q8kj0\app\Deezer.exe`. A [second file-analysis inventory](https://threatinfo.net/files/Deezer.exe-621a9a0df2ba8b0379d5fb0d05e9fe06) places a 5.30 build under the same family. These are historical Store observations; current Electron packaging could differ. A direct installer uses a user-profile program directory and should not be equated with this Store identity. No Mac process/path has been verified.

## Operating system support

**Windows**: Deezer desktop client, including Store product 9NBLGGH6J7VV; direct installer is a separate path.; **macOS**: Deezer desktop direct download; Mac executable/path not verified in this review.

## Network telemetry

The app must connect for sign-in and streaming; offline content can be played under entitlement conditions. [Deezer staff](https://en.deezercommunity.com/features-feedback-44/windows-mac-deezer-desktop-web-app-feedback-for-improvements-65056?postid=268685) discussed a 2026 desktop login change involving Chromium's network stack and reaching `deezer.com`, but that domain also serves browsers and is not a product-exclusive indicator. Use guarded process-to-network joins, account/session context, and current destination validation.

## Signing certificates

A [third-party 5.30 Store-file analysis](https://threatinfo.net/files/Deezer.exe-621a9a0df2ba8b0379d5fb0d05e9fe06) reports a valid signature by **DEEZER SA** for an observed `Deezer.exe` in the Store package. The sample is historical and the site also reports one scanner classification; neither statement establishes current maliciousness or a current certificate. Confirm signer and hash on the installed build.

## Company and iconography

[Deezer investor relations](https://www.deezer-investors.com/) says the company was founded in **2007** in **Paris, France**. The official service and Store listing provide current Deezer wordmark/icon references. Licensing entities and subscription terms can vary by market.

## Analyst notes

The `Deezer.exe` filename is shared by direct and Store installers, so require `Deezer.62021768415AF_` to attribute this chart package. Current Store versions and macOS paths need fresh endpoint validation; music-streaming traffic alone does not prove a Windows client.

## TPRM intake considerations

**Potential risk.** Streaming traffic and account history reveal listening habits; subscriptions can involve payment data, and offline downloads can persist on endpoints. **Intake evidence.** Review account ownership, login/MFA options, payment and regional contracting, data retention/export, telemetry/advertising terms, local cache deletion, update channel, license controls, and use on shared or managed devices.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:36:56Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No report published in the reviewed six-month window was verified as specific to this product and package. Broader vendor, platform, or unrelated same-name coverage is excluded.

## Sources

- [Deezer Windows Store launch](https://newsroom-deezer.com/fr/2016/07/deezer-lance-la-version-finalisee-de-son-application-pour-windows-10/) (First Party)
- [Deezer Windows Store path report](https://pt.deezercommunity.com/sobre-musica-e-funcionalidades-132/deezer-fechando-no-windows-10-24881) (Third Party)
- [Deezer desktop OS download guidance](https://en.deezercommunity.com/desktop-app-and-web-player-65/tip-download-link-for-desktop-app-win-mac-70463) (First Party)
- [Deezer corporate history](https://www.deezer-investors.com/) (First Party)
- [Deezer Music chart identity](https://www.microsoft.com/fr-fr/p/deezer-music/9nblggh6j7vv) (Third party; exact Store/App Store product ID)
