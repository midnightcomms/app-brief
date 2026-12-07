---
title: Lively Wallpaper
slug: lively-wallpaper
category: graphics
summary: Windows animated wallpaper and screensaver application supporting video, web, and
  interactive content.
vendor: Sketches SRL
website: https://livelywallpaper.net/
updated: '2026-12-07'
updated_utc: '2026-12-07T01:03:00Z'
supported_os:
- name: Windows
  scope: Windows desktop application; the Microsoft Store package and standalone installer
    have different feature and update behavior.
  source: https://github.com/lively-community/lively/wiki/Differences-Between-Distributions
  source_party: first-party
indicators:
  binaries:
  - value: Lively.exe
    role: Main Lively Wallpaper process for the Store and installer distributions.
    source: https://github.com/lively-community/lively/wiki/Command-Line-Controls
    source_party: first-party
  - value: Lively.UI.WinUI.exe
    role: Optional user-interface helper for installed wallpaper playback; corroborate package
      path.
    source: https://github.com/lively-community/lively/wiki/Common-Problems
    source_party: first-party
    detect: false
  - value: Lively.PlayerCefSharp.exe
    role: Optional embedded web-wallpaper player; corroborate parent process and package path.
    source: https://github.com/lively-community/lively/wiki/Common-Problems
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\12030rocksdanister.LivelyWallpaper_
    role: Version-independent Microsoft Store package root prefix; package contents and architecture
      vary.
    source: https://github.com/lively-community/lively/wiki/Command-Line-Controls
    source_party: first-party
  domains: []
  certificates: []
recent_research:
- title: 'Security: livelywallpaper.app served a trojanized installer via giize.com'
  url: https://github.com/lively-community/lively/issues/3238
  published_utc: '2026-07-17'
  scope_note: A third-party impersonation site reportedly delivered a trojanized installer
    and ScreenConnect; no compromise of the legitimate Store package was shown.
- title: SYS010 malware abuses browser management to spy on Gmail, Outlook
  url: https://www.bleepingcomputer.com/news/security/sys010-malware-abuses-browser-management-to-spy-on-gmail-outlook/
  published_utc: '2026-11-26'
  scope_note: BleepingComputer reports the Bitdefender-analyzed campaign impersonated Lively
    Wallpapers in malicious ads; this was a distribution lure, not a finding in the official
    Store package.
- title: 'Store build (v2.6.1.0) sends analytics to Google Analytics and justabackupdomain.com:
    no in-app notice or opt-out, recipients not named in privacy policy, code absent from
    public source'
  url: https://github.com/lively-community/lively/issues/3353
  published_utc: '2026-12-02'
  scope_note: Unverified user report for the exact Microsoft Store package; the author provides
    DNS observations and app logs but no maintainer confirmation. Endpoints are not promoted
    to detection indicators.
---

# Lively Wallpaper

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Lively+Wallpaper). No exact NVD CPE for the legitimate Lively Wallpaper product was established in the reviewed search; impersonation campaigns are separate.

## Application brief

[Lively Wallpaper](https://livelywallpaper.net/) renders animated desktop backgrounds and screensavers on Windows. It supports video, images, web pages, and interactive wallpaper projects. The [official project wiki](https://github.com/lively-community/lively/wiki/Differences-Between-Distributions) distinguishes the Microsoft Store package from the standalone installer: Store delivery handles dependencies and updates differently and may omit some wallpaper/plugin capabilities. The chart item is Store product `9NTM2QC6QWS7`, not every historical Lively installer.

## Endpoint footprint

The [project's command-line guide](https://github.com/lively-community/lively/wiki/Command-Line-Controls) identifies `Lively.exe` and a Store installation under `C:\Program Files\WindowsApps\12030rocksdanister.LivelyWallpaper_<version>_<arch>__97hta09mmv6hy\Build\`. The search template uses the stable package-name prefix. The [project's troubleshooting guide](https://github.com/lively-community/lively/wiki/Common-Problems) also names `Lively.UI.WinUI.exe` and `Lively.PlayerCefSharp.exe` as optional components, but these are context-only because playback mode and version determine whether they appear. The [project's storage guide](https://github.com/lively-community/lively/wiki/Getting-Started) places Store user data under `%LocalAppData%\Packages\12030rocksdanister.LivelyWallpaper_97hta09mmv6hy\LocalCache\Local\Lively Wallpaper`; wallpaper library contents may include arbitrary user-provided media or web content. Corroborate process, full package family, and local wallpaper project before attributing a process to the Store app.

## Network telemetry

Web wallpapers can load arbitrary sites chosen by the user. A [December 2026 Store-build report](https://github.com/lively-community/lively/issues/3353) claims version 2.6.1.0 sent analytics to `www.google-analytics.com` and `justabackupdomain.com` hosts, supported by user-provided Sysmon DNS events and app logs. The report has no maintainer confirmation and the destination ownership and applicability to other versions remain unverified, so these are context-only leads and not generated domain detections. Correlate any network event with the Lively process, full Store package, version, and selected wallpaper.

## Signing certificates

No current `Lively.exe` code-signing subject, serial, and SHA-256 certificate fingerprint was established for the present Sketches Store build. A [2026 user report](https://github.com/lively-community/lively/issues/3238) records the legitimate Store package as `SignatureKind: Store`, which describes package delivery rather than a reusable executable signer. Verify the installed package signature and embedded binary before policy use.

## Company and iconography

[Lively's original developer Dani John](https://www.rocksdanister.com/) announced an [October 2026 handover](https://github.com/lively-community/lively/discussions/3294) to Italy-based **Sketches SRL**, which is now named in the [official site footer](https://livelywallpaper.net/). The site presents a multicolor circular Lively mark and animated wallpaper imagery; link to this first-party reference rather than copying assets. This ownership change makes current Store publisher verification important when comparing older articles or binaries.

## Analyst notes

A legitimate `Lively.exe` may spawn media or web-rendering helpers and hold local wallpaper files. The Store package-name prefix is stronger than a generic process name, but it is still an inventory lead. Verify publisher, package family, version, path, and user-selected content; avoid treating arbitrary wallpaper network requests as vendor infrastructure.

## TPRM intake considerations

**Potential risk.** User-supplied web wallpapers can display remote content, and animated media or helper processes may consume resources or complicate endpoint review. The 2026 publisher handover changes the responsible party for Store releases.

**Questions and evidence to request.** Identify the distribution channel and controlling legal entity, current signing and update chain, supported content types, embedded browser/player hardening, telemetry and advertising practices, and whether administrators can restrict URL wallpapers or plugins. Request a software bill of materials and vulnerability-handling evidence for the active release. Ask the publisher to address the [December 2026 Store-build analytics report](https://github.com/lively-community/lively/issues/3353), identify any telemetry recipients, and explain the published source-to-build relationship. Confirm support, incident notification, rollback, content deletion, and endpoint removal procedures.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Store build (v2.6.1.0) sends analytics to Google Analytics and justabackupdomain.com: no in-app notice or opt-out, recipients not named in privacy policy, code absent from public source](https://github.com/lively-community/lively/issues/3353) (2026-12-02): a user-submitted report for the Store package provides DNS and app-log observations. No publisher confirmation or independent replication was found; treat the claimed endpoints as investigation leads.
- [Security: livelywallpaper.app served a trojanized installer via giize.com](https://github.com/lively-community/lively/issues/3238) (2026-07-17): a user report and project response describe a fake distribution site delivering a trojanized installer and ScreenConnect. This is impersonation of Lively, not a demonstrated compromise of the official Store package.
- [SYS010 malware abuses browser management to spy on Gmail, Outlook](https://www.bleepingcomputer.com/news/security/sys010-malware-abuses-browser-management-to-spy-on-gmail-outlook/) (2026-11-26): BleepingComputer reports a Bitdefender-analyzed campaign in which malicious ads impersonated Lively Wallpapers; the lure is not evidence that the legitimate Lively package is malicious.

## Sources

- [Official site and publisher footer](https://livelywallpaper.net/)
- [Official source repository](https://github.com/lively-community/lively)
- [Store package command-line and path guide](https://github.com/lively-community/lively/wiki/Command-Line-Controls)
