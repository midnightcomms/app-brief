---
title: iWallpaper - Live Wallpaper
slug: iwallpaper-live-wallpaper
category: utilities
summary: macOS animated wallpaper app with multi-display settings, CloudKit favorites, and optional community uploads.
vendor: 晓栋 周
website: https://macosgame.com/iwallpaper/iwallpaper.html
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store product 1552826194 and independently tested version 1.1.3.
  source: https://apps.apple.com/us/app/iwallpaper-live-wallpaper/id1552826194
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: iwallpaperhelper
      role: Helper process attributed to exact Mac App Store product by installed-app test; corroborate with bundle ID
      source: https://mole.fit/tested-apps/iwallpaper
      source_party: third-party
    paths:
    - value: /Applications/iwallpaper.app/
      role: Exact Mac App Store app bundle observed in third-party removal test
      source: https://mole.fit/tested-apps/iwallpaper
      source_party: third-party
recent_research: []
---

# iWallpaper - Live Wallpaper

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=iWallpaper+Live+Wallpaper). NVD returned no iWallpaper or iWallpaper Live Wallpaper CPE on 2026-12-10; separately published wallpaper apps with similar names are excluded.

## Application brief

iWallpaper displays animated desktop backgrounds on multiple Mac displays and virtual spaces. The [Mac App Store identity 1552826194](https://apps.apple.com/us/app/iwallpaper-live-wallpaper/id1552826194) lists 晓栋 周 as developer and describes per-display configuration, animation pause behavior, in-app purchases, CloudKit favorites, and community wallpaper uploads. The publisher's [product site](https://macosgame.com/iwallpaper/iwallpaper.html) refers to the same live-wallpaper app. A separately published app titled “iWallpaper - 4K 8K Screens” has a different Store ID and must not be merged into this card.

## Operating system support

The [exact listing](https://apps.apple.com/us/app/iwallpaper-live-wallpaper/id1552826194) is Mac-only and states macOS 10.15 or later for the reviewed build. The publisher also offers other products; their platforms do not establish Windows or Linux support for this application.

## Endpoint footprint

An independent [Mac App Store version 1.1.3 installation test](https://mole.fit/tested-apps/iwallpaper) records the app as `iwallpaper.app` under `/Applications/` and attributes an `iwallpaperhelper` process. Its main sandbox container is `~/Library/Containers/com.macosgame.iwallpaper`; the test also found `~/Library/Application Scripts/com.macosgame.iwallpaper` and `~/Library/Caches/CloudKit/com.macosgame.iwallpaper`. These data paths corroborate the Store package and likely user state, but the process and app bundle need bundle-ID confirmation before attribution. The Store listing's display name, the installed app name, and an older user-reported “MyWallpaper” name differ; the latter is not used as an executable indicator.

## Network telemetry

The [developer's Store description](https://apps.apple.com/us/app/iwallpaper-live-wallpaper/id1552826194) says the app uses Apple CloudKit, and its upload and discovery features require access to wallpaper content. The claim that it contacts no other domains is a publisher assertion, not a verified network capture. CloudKit traffic is shared by many apps and cannot alone prove iWallpaper presence. Correlate with the exact app container, helper process, user wallpaper selection, and transfer events; no exclusive FQDN or IP was validated.

## Signing certificates

No executable leaf certificate subject, fingerprint, or verified signer name was established for Store product 1552826194. Apple’s listing identifies the developer display name **晓栋 周**, which is not a cryptographic signer assertion. Inspect the installed app signature and team identifier before signer-based detection or trust decisions.

## Company and iconography

The App Store lists individual developer 晓栋 周; the linked [macosgame studio](https://macosgame.com/) site lists the live-wallpaper product alongside related apps. The Store page supplies this product's wallpaper-themed icon and screenshots. No incorporated company, founding year, or country of origin was independently established. The product’s 2021 Store history is not a company-founding date.

## Analyst notes

`iwallpaperhelper` may persist to animate wallpapers without the foreground settings window. A process name alone can collide with other software or user-created binaries; check the parent bundle and `com.macosgame.iwallpaper` container. Conversely, the bundle directory can remain installed while no wallpaper is active. Treat CloudKit cache files as corroboration, not evidence of uploaded content or exfiltration.

## TPRM intake considerations

**Potential risk.** A wallpaper utility can display custom imagery and accept community content; uploads might expose internal artwork, screenshots, or metadata. CloudKit favorites and optional sharing introduce persistence outside the endpoint. Long-running animation may also affect CPU/GPU and battery policy, and in-app purchases need ownership controls.

**Questions and evidence to request.** Establish who may install it, permitted wallpaper content and upload policy, whether community sharing is enabled, Apple ID and CloudKit data handling, local container retention, in-app purchase approvals, update owner, incident contact, and removal of custom images at offboarding. Confirm the developer-reported privacy label against observed data flows when risk warrants.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:35:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware research from the reviewed six-month window was verified as specifically assessing Mac App Store product 1552826194. Same-name wallpaper apps and older app reviews are excluded.

## Sources

- [Exact Mac App Store identity, OS, publisher, icon, and features](https://apps.apple.com/us/app/iwallpaper-live-wallpaper/id1552826194) (Third party)
- [Publisher's live-wallpaper product page](https://macosgame.com/iwallpaper/iwallpaper.html) (First party)
- [Publisher's product portfolio](https://macosgame.com/) (First party)
- [Independent Store-version endpoint and data-path test](https://mole.fit/tested-apps/iwallpaper) (Third party)
- [NVD exact-product CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=iWallpaper+Live+Wallpaper) (Third party)
