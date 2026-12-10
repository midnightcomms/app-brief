---
title: Microsoft Defender
slug: microsoft-defender-consumer
category: endpoint-security
summary: Microsoft 365 Personal and Family security dashboard and cross-device protection app.
vendor: Microsoft Corporation
website: https://support.microsoft.com/en-us/defender/getting-started-with-microsoft-defender
chart_aliases:
- source_type: windows
  source_id: 9P6PMZTM93LR
  name: Microsoft Defender
  identity_source: https://www.microsoft.com/en-gb/p/microsoft-defender/9p6pmztm93lr
  corroboration_source: https://www.winhelponline.com/blog/microsoftsecurityapp-exe-defender-app/
  scope_note: Store product is the Personal/Family Defender app; third-party package inventory and a 2026
    Microsoft Q&A report place MicrosoftSecurityApp.exe under Microsoft.6365217CE6EB4_. Enterprise EDR
    and built-in Windows Security excluded.
updated: '2026-12-10'
updated_utc: '2026-12-10T16:27:51Z'
supported_os:
- name: Windows
  scope: Microsoft 365 Personal/Family Defender Store app 9P6PMZTM93LR; distinct from built-in Windows
    Security and Defender for Endpoint.
  source: https://support.microsoft.com/en-us/defender/getting-started-with-microsoft-defender
  source_party: first-party
- name: macOS
  scope: Consumer Defender installed through WDAV.PKG; no Mac image path verified in this review.
  source: https://support.microsoft.com/en-us/defender/installing-microsoft-defender
  source_party: first-party
- name: Android
  scope: Consumer Defender mobile app; no desktop detection implied.
  source: https://support.microsoft.com/en-us/defender/getting-started-with-microsoft-defender
  source_party: first-party
- name: iOS
  scope: Consumer Defender mobile app; no desktop detection implied.
  source: https://support.microsoft.com/en-us/defender/getting-started-with-microsoft-defender
  source_party: first-party
indicators:
  binaries:
  - value: MicrosoftSecurityApp.exe
    role: Consumer Microsoft Defender Store app image, not MsSense.exe EDR sensor
    source: https://www.winhelponline.com/blog/microsoftsecurityapp-exe-defender-app/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.6365217CE6EB4_
    role: Version-independent Store package prefix; executable under MicrosoftSecurityApp subfolder
    source: https://www.winhelponline.com/blog/microsoftsecurityapp-exe-defender-app/
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
---

# Microsoft Defender

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20Defender). No exact NVD CPE was established for Microsoft Defender and the reviewed package/edition; adjacent products and components are excluded.

## Application brief

[Microsoft Support](https://support.microsoft.com/en-us/defender/getting-started-with-microsoft-defender) defines this as the **Microsoft 365 Personal/Family** security app for device health, anti-malware and web protection across Windows, Mac, Android, and iOS. The Windows Store listing is **9P6PMZTM93LR**. It is distinct from built-in **Windows Security/Defender Antivirus** and the enterprise **Defender for Endpoint** sensor. On Windows, the app may be installed with Microsoft 365 but is not activated until account sign-in.

## Endpoint footprint

A [third-party package and signature inventory](https://www.winhelponline.com/blog/microsoftsecurityapp-exe-defender-app/) records `MicrosoftSecurityApp.exe` under `C:\Program Files\WindowsApps\Microsoft.6365217CE6EB4_102.2303.28002.0_x64__8wekyb3d8bbwe\MicrosoftSecurityApp\`. A [2026 Microsoft Q&A crash report](https://learn.microsoft.com/en-us/answers/questions/6026716/microsoft-defender-app-windows-11-26h2-crashes-on) independently reports package `Microsoft.6365217CE6EB4` and `MicrosoftSecurityApp.exe` version 1.2.2608.18002. Match the stable package prefix plus file. `MsSense.exe`, `MsMpEng.exe`, and Windows Security binaries are different components and must not be used as this Store card's detector. **macOS:** [Microsoft's consumer install guide](https://support.microsoft.com/en-us/defender/installing-microsoft-defender) names `WDAV.PKG` for the personal-account app, while its [Defender for Endpoint Mac deployment guide](https://learn.microsoft.com/en-us/defender-endpoint/mac-install-manually) also uses `wdav.pkg` plus a separate enterprise onboarding package. The shared package name and agent lineage cannot distinguish consumer from enterprise deployment. No consumer-only Mac process or executable path was verified, so the Mac detector remains absent; confirm personal-account sign-in or managed onboarding before assigning the edition.

## Operating system support

**Windows**: Microsoft 365 Personal/Family Defender Store app 9P6PMZTM93LR; distinct from built-in Windows Security and Defender for Endpoint.; **macOS**: Consumer Defender installed through WDAV.PKG; no Mac image path verified in this review.; **Android**: Consumer Defender mobile app; no desktop detection implied.; **iOS**: Consumer Defender mobile app; no desktop detection implied.

## Network telemetry

The consumer app uses personal-account sign-in, device status, alerts, and cloud-backed web/security services. No fixed endpoint list was verified as unique to this Store process. Correlate `MicrosoftSecurityApp.exe` traffic with package path, account state, proxy event, and feature; broad Microsoft domains cannot distinguish the app from Windows or Microsoft 365.

## Signing certificates

The [third-party inventory](https://www.winhelponline.com/blog/microsoftsecurityapp-exe-defender-app/) reports the observed 2023 `MicrosoftSecurityApp.exe` as signed with publisher **Microsoft Corporation**, and records the package publisher `CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US`. This is an older sample; no current serial/thumbprint is asserted. Verify present package and file signatures before certificate-based policy.

## Company and iconography

[Microsoft's company facts](https://news.microsoft.com/facts-about-microsoft/) date founding to **1975** in the **United States**. Microsoft Support and the Store listing provide the current shield icon and consumer product identity. The similar names of its consumer app, built-in Windows Security, and enterprise EDR require separate contracts, support terms, and data-flow review.

## Analyst notes

A Store package alone does not establish that Defender is active: Microsoft says the user must sign in. Confirm personal-account owner, subscription, installed version, protected device state, and whether enterprise security policy permits this consumer app.

## TPRM intake considerations

**Potential risk.** Cross-device security status and alerts can reveal device inventory, account identity, and malware findings; web protection can inspect requested links. **Intake evidence.** Determine account type and ownership, access recovery and MFA, family sharing, data/alert retention, support and incident notification, regional availability, mobile permissions, coexistence with enterprise Defender, and offboarding of personal subscriptions from managed devices.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:36:56Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No report published in the reviewed six-month window was verified as specific to this product and package. Broader vendor, platform, or unrelated same-name coverage is excluded.

## Sources

- [Microsoft consumer Defender overview](https://support.microsoft.com/en-us/defender/getting-started-with-microsoft-defender) (First Party)
- [Microsoft Defender installation](https://support.microsoft.com/en-us/defender/installing-microsoft-defender) (First Party)
- [Microsoft Defender for Endpoint Mac installer and onboarding](https://learn.microsoft.com/en-us/defender-endpoint/mac-install-manually) (First Party; shared package context)
- [Consumer Defender package inventory](https://www.winhelponline.com/blog/microsoftsecurityapp-exe-defender-app/) (Third Party)
- [Recent Microsoft Q&A package observation](https://learn.microsoft.com/en-us/answers/questions/6026716/microsoft-defender-app-windows-11-26h2-crashes-on) (Third Party)
- [Microsoft Defender chart identity](https://www.microsoft.com/en-gb/p/microsoft-defender/9p6pmztm93lr) (Third party; exact Store/App Store product ID)
