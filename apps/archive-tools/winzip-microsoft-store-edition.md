---
title: WinZip Microsoft Store Edition
slug: winzip-microsoft-store-edition
category: archive-tools
summary: Packaged WinZip edition for opening, creating, encrypting, and sharing archives from the Microsoft Store.
vendor: WinZip Computing
website: https://www.winzip.com/en/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:41:06Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store desktop item 9P5FK8K82G11 and package family WinZipComputing.WinZipDesktopSubscription_3ykzqggjzj4z0; direct WinZip installers have different installation paths.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9P5FK8K82G11?market=US&languages=en-US
  source_party: third-party
indicators:
  binaries:
  - value: WzBGTToolsManager64.exe
    role: Background tools manager seen in the exact Store package; this narrow image is not expected during every archive operation.
    source: https://www.bleepingcomputer.com/forums/t/796979/possible-virus-infection/
    source_party: third-party
  - value: WINZIP64.exe
    role: WinZip UI image named in an installation script for the exact Store package family; context only because its Store image path was not independently measured.
    source: https://silentinstallhq.com/winzip-microsoft-store-edition-app-install-uninstall-powershell/
    source_party: third-party
    detect: false
  - value: WzPreloader.exe
    role: Preloader name inferred from the Store-package deployment script's close-app list; context only pending image sample.
    source: https://silentinstallhq.com/winzip-microsoft-store-edition-app-install-uninstall-powershell/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\WinZipComputing.WinZipDesktopSubscription_*__3ykzqggjzj4z0\WzBGTToolsManager64.exe
    role: Version-tolerant selector for the observed Store background-tools image.
    source: https://www.bleepingcomputer.com/forums/t/796979/possible-virus-infection/
    source_party: third-party
  - value: C:\Program Files\WindowsApps\WinZipComputing.WinZipDesktopSubscription_76.4.15542.0_x64__3ykzqggjzj4z0\WzBGTToolsManager64.exe
    role: Historical full image in a Windows endpoint report; version and architecture are sample-specific.
    source: https://www.bleepingcomputer.com/forums/t/796979/possible-virus-infection/
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# WinZip Microsoft Store Edition

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WinZip+Microsoft+Store+Edition). NVD's reviewed exact-edition search returned no Store-specific CPE. Generic WinZip application CPEs exist but cannot be assumed to describe this subscription package without version evidence.

## Application brief

[WinZip](https://www.winzip.com/en/) creates and extracts compressed archives and supports encryption, sharing, and file-management workflows. The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P5FK8K82G11?market=US&languages=en-US) identifies the Store item **9P5FK8K82G11** as **WinZip Microsoft Store Edition**, package family `WinZipComputing.WinZipDesktopSubscription_3ykzqggjzj4z0`. This subscription package is distinct from vendor-download and older perpetual-license builds, even if they share user-facing features and some process names.

## Operating system support

The reviewed Store edition targets **Windows** desktop. Other WinZip products and editions require their own package and platform review; a generic WinZip installation cannot be assigned to this Store item solely by name.

## Endpoint footprint

A [Windows endpoint report](https://www.bleepingcomputer.com/forums/t/796979/possible-virus-infection/) records a scheduled task referencing `WzBGTToolsManager64.exe` within `C:\Program Files\WindowsApps\WinZipComputing.WinZipDesktopSubscription_76.4.15542.0_x64__3ykzqggjzj4z0\`. The family matches the current Store catalog. A [deployment recipe for that exact package](https://silentinstallhq.com/winzip-microsoft-store-edition-app-install-uninstall-powershell/) names `WINZIP64` and `WzPreloader` in its close-app list; these are shown as context because no corresponding Store full image was sampled. The active process hunt is deliberately limited to the observed background-tools image and its package path. A missing hit does not rule out installation or archive use.

## Network telemetry

Cloud storage, sharing, account, and update features can contact several services, but no fixed Store-edition-exclusive hostname was verified. Network traffic to a WinZip site or connected cloud provider does not establish the package. Correlate with the guarded helper, package inventory, user actions, and archive activity.

## Signing certificates

The Store catalog lists **WinZip Computing** as publisher. The public endpoint report and deployment recipe do not provide a current complete Authenticode leaf certificate. Collect the current Store package signature and signer chain before enabling signer-specific searches.

## Company and iconography

[WinZip's history](https://www.winzip.com/en/learn/old-brands/nico-mak-computing/) traces the product to Nico Mak in **1991**. [Vector Capital](https://www.vectorcapital.com/investments/case-study/winzip) places WinZip Computing in **Connecticut, United States**; [Corel's acquisition notice](https://www.corel.com/uk/pdfs/press/corel_and_winzip.pdf) records its 2006 acquisition. The clamp-and-archive icon on the official site and Store listing is a visual cue only.

## Analyst notes

Review whether this package is an approved archiver, which edition and version are installed, and whether its helper or scheduled tasks are expected. `WINZIP64.exe` by itself can identify several editions, so use package inventory and image path for channel attribution. Inspect archive source, extraction destination, encryption, and cloud sharing before interpreting a process event.

## TPRM intake considerations

**Potential risk.** The client handles untrusted archives that may contain malicious files or crafted parser inputs. Encryption and cloud sharing can move sensitive files outside approved controls. Background helpers and shell integration can run outside a visible archive window.

**Questions and evidence to request.** Confirm edition and patch cadence, handling of archive CVEs, encryption settings and key recovery, cloud integrations, file-retention and sharing policy, shell-extension behavior, telemetry, incident notification, licensing, and removal of older editions. Require version-specific assessment before applying a generic WinZip advisory to this Store package.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:28:12Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware or security story was verified as specifically assessing this Store edition. Older generic WinZip archive-parser advisories should be evaluated against the installed build rather than assumed to apply.

## Sources

- [Microsoft catalog for 9P5FK8K82G11](https://displaycatalog.mp.microsoft.com/v7.0/products/9P5FK8K82G11?market=US&languages=en-US) (Third-party platform; exact package family and Windows scope; GET reviewed 2026-12-29 UTC)
- [WinZip product site](https://www.winzip.com/en/) (First party; core capabilities and icon; GET reviewed 2026-12-29 UTC)
- [Windows endpoint report with Store helper path](https://www.bleepingcomputer.com/forums/t/796979/possible-virus-infection/) (Third party; historical full Store package image; GET reviewed 2026-12-29 UTC)
- [Store-package deployment recipe](https://silentinstallhq.com/winzip-microsoft-store-edition-app-install-uninstall-powershell/) (Third party; exact family and contextual close-app names; GET reviewed 2026-12-29 UTC)
- [WinZip origin history](https://www.winzip.com/en/learn/old-brands/nico-mak-computing/) (First party; product origin and year; GET reviewed 2026-12-29 UTC)
- [Vector Capital WinZip profile](https://www.vectorcapital.com/investments/case-study/winzip) (Third party; Connecticut organization history; GET reviewed 2026-12-29 UTC)
