---
title: iCloud for Windows
slug: icloud-windows
category: cloud-storage
summary: Apple cloud sync client for photos, files, passwords, bookmarks, contacts, and calendars
  on Windows.
vendor: Apple Inc.
website: https://www.apple.com/icloud/
updated: '2026-12-07'
updated_utc: '2026-12-07T01:03:00Z'
supported_os:
- name: Windows
  scope: Microsoft Store client for Windows PCs; Apple recommends Windows 11 or later for
    the latest version.
  source: https://support.apple.com/en-mide/103232
  source_party: first-party
indicators:
  binaries:
  - value: iCloudHome.exe
    role: Primary iCloud control application; distinctive Store-package process.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
  - value: iCloudDrive.exe
    role: iCloud Drive sync component.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
  - value: iCloudPhotos.exe
    role: iCloud Photos sync component.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
  - value: iCloudCKKS.exe
    role: iCloud Keychain sync component.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
  - value: iCloudPasswords.exe
    role: iCloud Passwords application.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
  - value: ApplePhotoStreams.exe
    role: Photo Stream helper in observed Store package; feature-dependent.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
    detect: false
  - value: APSDaemon.exe
    role: Apple Push helper; shared Apple component name.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
    detect: false
  - value: iCloudChrome.exe
    role: Chrome bookmark helper; feature-dependent.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
    detect: false
  - value: iCloudFirefox.exe
    role: Firefox bookmark helper; feature-dependent.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
    detect: false
  - value: iCloudMigrate.exe
    role: Migration helper; observed executable but launch behavior unverified.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
    detect: false
  - value: iCloudOutlookConfig.exe
    role: 32-bit Outlook configuration helper; feature-dependent.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
    detect: false
  - value: iCloudOutlookConfig64.exe
    role: 64-bit Outlook configuration helper; feature-dependent.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
    detect: false
  - value: iCloudPasswordsExtensionHelper.exe
    role: Password extension helper; feature-dependent.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
    detect: false
  - value: iCloudPhotoViewer.exe
    role: Shared albums viewer; feature-dependent.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\AppleInc.iCloud_
    role: Version-independent Microsoft Store package root prefix; all observed executables
      are in its iCloud subdirectory.
    source: https://github.com/AdguardTeam/CompatibilityIssues/issues/99
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
chart_aliases:
- source_type: windows
  source_id: 9PKTQ5699M62
  name: iCloud
  identity_source: https://www.microsoft.com/en-us/p/icloud/9pktq5699m62
  corroboration_source: https://apps.microsoft.com/detail/9PKTQ5699M62
  scope_note: The source chart title and this brief name refer to the same exact store product
    ID; package-scoped endpoint evidence is documented below.
---

# iCloud for Windows

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:apple:icloud:*:*:*:*:*:windows:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Apple+iCloud). NVD uses the Apple iCloud for Windows application family in historical vulnerability configurations; compare affected version bounds to the installed Store package 15.x, and exclude iCloud service or Mac-only findings.

## Application brief

[iCloud for Windows](https://support.apple.com/guide/icloud-windows/what-is-icloud-for-windows-icwd3c1cca5e/1.0) connects a Windows PC to an Apple Account to synchronize iCloud Drive files, photos and shared albums, Outlook calendars and contacts, browser bookmarks, and passwords. Apple [distributes the current client through Microsoft Store](https://support.apple.com/en-mide/103232) and recommends Windows 11 or later for its latest version. The chart item is Store product `9PKTQ5699M62`, not iCloud.com browser access or Apple's separate Mac OS integration.

## Endpoint footprint

A [2026 process and path inventory](https://github.com/AdguardTeam/CompatibilityIssues/issues/99) observed version `15.10.39.0` in `C:\Program Files\WindowsApps\AppleInc.iCloud_15.10.39.0_x64__nzyj5cx40ttqa\iCloud\`. The reported executable names are `iCloudHome.exe`, `iCloudDrive.exe`, `iCloudPhotos.exe`, `iCloudCKKS.exe`, `iCloudPasswords.exe`, `ApplePhotoStreams.exe`, `APSDaemon.exe`, `iCloudChrome.exe`, `iCloudFirefox.exe`, `iCloudMigrate.exe`, `iCloudOutlookConfig.exe`, `iCloudOutlookConfig64.exe`, `iCloudPasswordsExtensionHelper.exe`, and `iCloudPhotoViewer.exe`. Some launch only when a matching feature is configured; `APSDaemon.exe` is a shared Apple helper name. The detection path uses only the stable Store package prefix, so verify the full package family and installed version. Do not infer iCloud presence from a helper process name alone.

## Network telemetry

The client synchronizes Apple cloud data and push notifications. The [AdGuard compatibility report](https://github.com/AdguardTeam/CompatibilityIssues/issues/99) describes filtering interference with iCloud Drive, Photos, Passwords, and bookmarks, but it does not identify stable product-only service destinations. Apple domains and CDN addresses can be shared by other Apple services. Use process-linked network logs with package identity, account context, and proxy records; no domain or IP is promoted to a reusable indicator here.

## Signing certificates

A [third-party 2026 endpoint log](https://www.trojaner-board.de/log-analyse-auswertung/220920-windows11-sicherheitswarnungen-vor-einem-trojaner-von-modzilla-firefox-print.html) lists the Store iCloud package with verified publisher **Apple Inc.** This supports a signer-name lead but does not establish the current leaf serial, thumbprint, or chain for every component. Validate the local Authenticode signature and Microsoft Store package identity before policy use.

## Company and iconography

Apple was [founded in 1976 in the United States](https://guides.loc.gov/this-month-in-business-history/april/apple-computer-founded). Its [official iCloud for Windows guide](https://support.apple.com/guide/icloud-windows/what-is-icloud-for-windows-icwd3c1cca5e/1.0) uses the Apple brand and distinct icons for Photos, Drive, Passwords, and Bookmarks. The Store publisher is Apple Inc.; contract, reseller, and regional data-controller details depend on the organization's agreement and account location.

## Analyst notes

The Store package can run multiple feature helpers. Correlate package family, executable path, signature, version, user account, and active feature before classifying activity. A cloud-file sync process can transfer user-selected files; a file path or network connection alone does not establish exfiltration.

## TPRM intake considerations

**Potential risk.** Managed data may synchronize to a personal Apple Account outside company retention, legal hold, or data-loss controls. Passwords and browser bookmarks can also cross between personal and work contexts.

**Questions and evidence to request.** Determine whether Managed Apple Accounts are required; [Apple states they are not supported in iCloud for Windows](https://support.apple.com/en-mide/103232). Establish approved account types, data categories, encryption and key controls, retention and deletion, data residency, subprocessors, incident notice, administrator visibility, and offboarding. Confirm Windows and Outlook versions, Store deployment policy, signature validation, and whether Drive, Photos, Passwords, and browser integrations can be limited separately.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific malware or security research in the reviewed six-month window was established for this exact Windows Store client. Broad iCloud service findings and unrelated Apple component CVEs require separate applicability review.

## Sources

- [Apple's iCloud for Windows guide](https://support.apple.com/guide/icloud-windows/what-is-icloud-for-windows-icwd3c1cca5e/1.0)
- [Apple's Store and Windows requirements](https://support.apple.com/en-mide/103232)
- [Observed Store executable inventory](https://github.com/AdguardTeam/CompatibilityIssues/issues/99)
- [Historical signer-name observation](https://www.trojaner-board.de/log-analyse-auswertung/220920-windows11-sicherheitswarnungen-vor-einem-trojaner-von-modzilla-firefox-print.html)
