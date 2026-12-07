---
title: Xbox PC app
slug: xbox-pc-app
category: gaming
summary: Microsoft Windows gaming hub for finding, installing, launching, and managing PC games and Game Pass access.
vendor: Microsoft
website: https://www.xbox.com/en-US/apps/xbox-app-on-pc
chart_aliases:
- source_type: windows
  source_id: 9MV0B5HZVK9Z
  name: XBOX
  identity_source: https://www.microsoft.com/en-us/p/xbox/9mv0b5hzvk9z
  corroboration_source: https://www.xbox.com/en-US/apps/xbox-app-on-pc
  scope_note: XBOX Store title denotes the Microsoft.GamingApp PC launcher, distinct from Xbox Game Bar and console software.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:02:20Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store Xbox PC app 9MV0B5HZVK9Z and Microsoft.GamingApp package; Xbox mobile and console apps are separate.
  source: https://www.microsoft.com/en-us/windows/learning-center/pc-gaming-on-windows-11/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: XboxPcApp.exe
    role: Main Xbox PC app executable in Microsoft.GamingApp Store package
    source: https://learn.microsoft.com/en-us/answers/questions/5882786/xbox-app-is-stuck-on-launching-xbox-and-then-after
    source_party: third-party
  - value: XboxPcAppCE.exe
    role: Alternate Xbox PC app executable observed in 2026 Microsoft.GamingApp build
    source: https://learn.microsoft.com/en-us/answers/questions/5926690/xbox-app-for-pc-not-launching-application-error
    source_party: third-party
  - value: XboxPcAppFT.exe
    role: Xbox PC app component seen in an older Microsoft.GamingApp diagnostic; context only
    source: https://www.geekstogo.com/forum/topic/377467-ive-been-hacked-solved/page-1
    source_party: third-party
    detect: false
  paths:
  - value: 'C:\Program Files\WindowsApps\Microsoft.GamingApp_'
    role: Versioned Xbox PC app Store package prefix observed with XboxPcApp executables
    source: https://learn.microsoft.com/en-us/answers/questions/5882786/xbox-app-is-stuck-on-launching-xbox-and-then-after
    source_party: third-party
  domains:
  - value: da.xboxservices.com
    role: Shared Windows Xbox Live endpoint; not exclusive to this PC app
    source: https://learn.microsoft.com/windows/privacy/windows-11-endpoints-non-enterprise-editions
    source_party: first-party
    detect: false
  - value: dlassets-ssl.xboxlive.com
    role: Shared Windows Xbox Live asset endpoint; not exclusive to this PC app
    source: https://learn.microsoft.com/windows/privacy/windows-11-endpoints-non-enterprise-editions
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
---

# Xbox PC app

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20GamingApp). No product-specific NVD CPE for the Microsoft.GamingApp Windows Store package was established. Xbox console, Xbox Live, Gaming Services, and Xbox Game Bar are separate products or services.

## Application brief

Microsoft describes the [Xbox PC app](https://www.microsoft.com/en-us/windows/learning-center/pc-gaming-on-windows-11/) as a Windows game library, launcher, Store and Game Pass discovery interface, and social surface for friends, chat, achievements, and a Microsoft account profile. It can discover games from other PC storefronts, while actual game installation and entitlement involve Microsoft Store and separate Gaming Services components. An Xbox app process is evidence of the launcher, not proof that a particular game or paid Game Pass license is present. [Microsoft PC gaming guide](https://www.microsoft.com/en-us/windows/learning-center/pc-gaming-on-windows-11/) (first party).

## Operating system support

- **Windows:** The chart item is the Xbox PC app under Microsoft Store ID `9MV0B5HZVK9Z`. Microsoft documents the Windows app and its role on Windows 11; the reviewed process observations include Windows 10 builds. [Microsoft overview](https://www.microsoft.com/en-us/windows/learning-center/pc-gaming-on-windows-11/) (first party); [Store ID corroboration](https://techcommunity.microsoft.com/discussions/microsoft-intune/xbox-app-not-in-microsoft-store-app-new/4122420) (third-party community content).

## Endpoint footprint

A [May 2026 Windows error report](https://learn.microsoft.com/en-us/answers/questions/5882786/xbox-app-is-stuck-on-launching-xbox-and-then-after) records `XboxPcApp.exe` at `C:\Program Files\WindowsApps\Microsoft.GamingApp_2604.1001.9.0_x64__8wekyb3d8bbwe\XboxPcApp.exe`, with package-relative ID `Microsoft.Xbox.AppL`. A [June 2026 report](https://learn.microsoft.com/en-us/answers/questions/5926690/xbox-app-for-pc-not-launching-application-error) records `XboxPcAppCE.exe` in a later `Microsoft.GamingApp_2606.1001.27.0_x64__8wekyb3d8bbwe` package. These are third-party user diagnostics on Microsoft-hosted pages. [Capcom support](https://www.capcom-support.com/hc/en-us/articles/29868922024092-Onimusha-Way-of-the-Sword-Demo-Version-General-Troubleshooting-Guide-Windows) independently identifies the same package family and `XboxPcApp.exe`. An older diagnostic lists `XboxPcAppFT.exe` as an additional component, but it is context only. The path hunt uses the version-independent `Microsoft.GamingApp_` prefix.

## Network telemetry

Microsoft lists `da.xboxservices.com` and `dlassets-ssl.xboxlive.com` as [Windows Xbox Live endpoints](https://learn.microsoft.com/windows/privacy/windows-11-endpoints-non-enterprise-editions). They can also be used by games and Windows services, so they are listed for triage but excluded from generated network-only detections. Join destination events to `XboxPcApp.exe` or `XboxPcAppCE.exe` and the `Microsoft.GamingApp_` package; do not infer launcher installation from Xbox Live DNS alone.

## Signing certificates

Microsoft is the product publisher, but no Authenticode subject, serial, or certificate fingerprint was verified for the specific reviewed executable builds. A WindowsApps package name and Microsoft Store ID are inventory identity, not a local cryptographic signature result. Validate package and PE signatures on a managed endpoint before making signer checks. [Microsoft product page](https://www.xbox.com/en-US/apps/xbox-app-on-pc) (first party).

## Company and iconography

Microsoft was founded in **1975** in the **United States**. The Xbox logo and green gaming iconography distinguish the Store listing visually, but the ID `9MV0B5HZVK9Z` and `Microsoft.GamingApp` package family distinguish it technically from Xbox Game Bar and older Windows Xbox packages. [Microsoft company facts](https://news.microsoft.com/facts-about-microsoft/) (first party); [Xbox PC app branding](https://www.xbox.com/en-US/apps/xbox-app-on-pc) (first party).

## Analyst notes

The two observed 2026 executable names are version-dependent; absence of one is not absence of the Xbox app. Verify installed package identity through endpoint inventory. Presence hunts should pair process name and package path, and game telemetry should be assessed separately. Storefront game downloads and account sign-in may generate broader Microsoft traffic than the app itself.

## TPRM intake considerations

**Potential risk.** Personal Microsoft accounts, social messaging, game purchases, third-party game distribution, and large software downloads may conflict with managed-device and acceptable-use policies. Game launchers can install separate binaries and may cross corporate network boundaries for voice, multiplayer, and cloud features.

**Evidence to request.** Record the business justification, device group, account ownership, Store policy, Game Pass licensing, child or public profile restrictions where relevant, game allowlist, update responsibility, telemetry and retention settings, support route, and uninstall/deprovisioning owner. Treat installed games and Gaming Services as separate assets during review.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T23:04:51Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month threat or malware story was verified for the exact `Microsoft.GamingApp` package. Generic malicious games or Microsoft Store abuse reports were excluded because they do not identify this first-party Xbox app.

## Sources

- [Microsoft Xbox PC app overview](https://www.microsoft.com/en-us/windows/learning-center/pc-gaming-on-windows-11/) (first party)
- [Microsoft-hosted May 2026 XboxPcApp process and package report](https://learn.microsoft.com/en-us/answers/questions/5882786/xbox-app-is-stuck-on-launching-xbox-and-then-after) (third-party user submission)
- [Microsoft-hosted June 2026 XboxPcAppCE process and package report](https://learn.microsoft.com/en-us/answers/questions/5926690/xbox-app-for-pc-not-launching-application-error) (third-party user submission)
- [Capcom Xbox app troubleshooting and package family](https://www.capcom-support.com/hc/en-us/articles/29868922024092-Onimusha-Way-of-the-Sword-Demo-Version-General-Troubleshooting-Guide-Windows) (third party)
- [Microsoft Windows Xbox Live endpoint list](https://learn.microsoft.com/windows/privacy/windows-11-endpoints-non-enterprise-editions) (first party)
- [NVD GamingApp CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20GamingApp) (third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (first party)
