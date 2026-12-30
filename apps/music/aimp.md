---
title: AIMP
slug: aimp
category: music
summary: Windows audio player and music-library manager; the Microsoft Store edition has a distinct, reportedly abandoned update channel.
vendor: Artem Izmaylov
website: https://www.aimp.ru/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:35:55Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store item 9PCLLLH15SMT, package family 25018ArtemIzmaylov.AIMP_4hdg3aaevdv22; vendor download is a separate release channel.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9PCLLLH15SMT?market=US&languages=en-US
  source_party: third-party
- name: Android
  scope: Separate AIMP mobile product; no Android footprint is covered by this Windows Store card.
  source: https://www.aimp.ru/
  source_party: first-party
indicators:
  binaries:
  - value: AIMP.exe
    role: Main image observed in the exact Store package family; use with the package path guard.
    source: https://www.aimp.ru/forum/index.php?topic=74775.0
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\25018ArtemIzmaylov.AIMP_*__4hdg3aaevdv22\AIMP.exe
    role: Version-tolerant Store image selector based on the observed full package path.
    source: https://www.aimp.ru/forum/index.php?topic=74775.0
    source_party: third-party
  - value: C:\Program Files\WindowsApps\25018ArtemIzmaylov.AIMP_4.60.2175.0_x86__4hdg3aaevdv22\AIMP.exe
    role: Historical full Store image from a user crash report; context only.
    source: https://www.aimp.ru/forum/index.php?topic=74775.0
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# AIMP

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AIMP). The reviewed exact-name NVD search returned no application CPE for the AIMP Store edition; other similarly named software is excluded.

## Application brief

[AIMP](https://www.aimp.ru/) is a media player with playlists, audio-library management, sound effects, internet-radio features, and plugins. The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9PCLLLH15SMT?market=US&languages=en-US) identifies Store item **9PCLLLH15SMT** as package `25018ArtemIzmaylov.AIMP_4hdg3aaevdv22`. Its Store channel must be distinguished from the current direct-download Windows edition. In a [vendor forum reply](https://www.aimp.ru/forum/index.php?topic=74775.0), project administrator Artem Izmaylov said the Store edition was abandoned and recommended the newer direct release. That statement makes update-channel and version verification central to this card.

## Operating system support

The reviewed package targets **Windows** desktop. The [AIMP site](https://www.aimp.ru/) also offers an Android player, which is a different package and has no detection in this Windows brief. Confirm whether a host uses the Store or vendor-download Windows channel before applying an update policy.

## Endpoint footprint

A [user crash report on the AIMP forum](https://www.aimp.ru/forum/index.php?topic=74775.0) records `AIMP.exe` at `C:\Program Files\WindowsApps\25018ArtemIzmaylov.AIMP_4.60.2175.0_x86__4hdg3aaevdv22\AIMP.exe`, matching the catalog package family. The generated hunt requires the executable and version-tolerant Store path. AIMP direct installs and portable copies can use the same image name in other folders; the image name alone cannot identify Store provenance. The observed Store build is old and x86, so check the installed package full name and file version rather than treating it as current.

## Network telemetry

Internet radio, album art, plugins, and updates can use different third-party hosts. No stable Store-specific destination was verified. Attribute network activity to the guarded process and user action; a visit to `aimp.ru` alone is not a presence signal.

## Signing certificates

The Store catalog lists **Artem Izmaylov** as publisher, but no installed Authenticode certificate chain or fingerprint was reviewed. The publisher display name is not a measured signer. Collect the current package signature before any signer-based detection.

## Company and iconography

AIMP is an independent project credited to Artem Izmaylov; the [project founder's history](https://aimp.ru/blogs/?language=en&p=133) dates its first public beta to **8 August 2006**. A [third-party developer directory](https://appmetis.com/developers/google-play/artem-izmaylov--7668577963825821748) places Izmaylov in **Russia**; this is the developer's reported country, not a verified corporate domicile. The orange-and-black AIMP mark on the [official site](https://www.aimp.ru/) and Store listing is an analyst visual cue, not proof of installation.

## Analyst notes

AIMP can be legitimate on user workstations, but the vendor's Store-channel abandonment note is a maintenance concern. Verify whether the Store package receives security fixes, whether plugins and internet-radio URLs are approved, and whether direct and Store editions coexist. A process hit does not indicate a particular file or stream was played.

## TPRM intake considerations

**Potential risk.** The player parses untrusted audio, playlist, and plugin content. Plugin installation and internet radio add supply-chain and network exposure. An abandoned Store package can retain parser bugs after the supported direct edition advances.

**Questions and evidence to request.** Confirm the sanctioned distribution channel and installed version, update and vulnerability response, plugin approval, auto-download behavior, network policy for radio streams, content sources, local data retention, and removal of old Store copies. If the Store package remains deployed, obtain a supported-version statement or replacement plan.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:28:12Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware or security story was verified as assessing this Store edition. The vendor's older abandonment statement is a lifecycle finding, not a recent threat report.

## Sources

- [Microsoft catalog for 9PCLLLH15SMT](https://displaycatalog.mp.microsoft.com/v7.0/products/9PCLLLH15SMT?market=US&languages=en-US) (Third-party platform; exact package identity and Windows scope; GET reviewed 2026-12-29 UTC)
- [AIMP Store-process crash report and maintainer reply](https://www.aimp.ru/forum/index.php?topic=74775.0) (Third-party user image observation and first-party maintainer lifecycle statement; GET reviewed 2026-12-29 UTC)
- [AIMP product site](https://www.aimp.ru/) (First party; current product, icon, and Windows/Android offerings; GET reviewed 2026-12-29 UTC)
- [AIMP founder's history](https://aimp.ru/blogs/?language=en&p=133) (First party; 8 August 2006 public beta; GET reviewed 2026-12-29 UTC)
- [Artem Izmaylov developer directory](https://appmetis.com/developers/google-play/artem-izmaylov--7668577963825821748) (Third party; developer country, distinct from corporate domicile; GET reviewed 2026-12-29 UTC)
