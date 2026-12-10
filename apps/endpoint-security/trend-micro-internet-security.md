---
title: Trend Micro Internet Security
slug: trend-micro-internet-security
category: endpoint-security
summary: Consumer web and malware protection suite licensed for Windows, Mac and Chromebook with platform-specific components.
vendor: Trend Micro Inc.
website: https://www.trendmicro.com/en_us/forHome/products/internet-security.html
updated: '2026-12-10'
updated_utc: '2026-12-10T16:12:34Z'
supported_os:
- name: Windows
  scope: Internet Security 17.9 Windows desktop package with Titanium/AMSP components.
  source: https://www.trendmicro.com/en_us/forHome/products.html
  source_party: first-party
- name: macOS
  scope: Internet Security entitlement covers Mac protection, but the Mac implementation is distinct from the Windows Titanium
    binary.
  source: https://www.trendmicro.com/en_us/forHome/products.html
  source_party: first-party
- name: ChromeOS
  scope: Publisher lists Chromebook support through platform-specific browser/service features, not the Windows agent.
  source: https://www.trendmicro.com/en_us/forHome/products.html
  source_party: first-party
indicators:
  binaries:
  - value: uiWinMgr.exe
    role: Windows Titanium UI console in Internet Security 17.9 package.
    source: https://www.advanceduninstaller.com/Trend-Micro-Internet-Security-164babe702568a8cb48d9c48c97ea783-application.htm
    source_party: third-party
    detect: true
  paths:
  - value: C:\Program Files\Trend Micro\Titanium\UIFramework\
    role: Windows UIFramework location for uiWinMgr.exe; Titanium is shared by other consumer Trend Micro editions.
    source: https://www.advanceduninstaller.com/Trend-Micro-Internet-Security-164babe702568a8cb48d9c48c97ea783-application.htm
    source_party: third-party
    detect: true
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: iCoreService
      role: Trend Micro Antivirus for Mac protection and network-filter component supplied with the Mac entitlement; shared-component name requires package confirmation.
      source: https://helpcenter.trendlife.com/en-us/article/tmka-09593
      source_party: first-party
    - value: AFMMainUI
      role: Trend Micro Antivirus 11.9.36 Mac interface process in a 2026 hands-on installation; may be absent without an interactive session.
      source: https://nektony.com/how-to/uninstall-trend-micro-antivirus
      source_party: third-party
    paths:
    - value: /Applications/Trend Micro/
      role: Consumer Mac antivirus application parent directory observed in a version 11.9.36 installation; other Trend Micro packages may also use it.
      source: https://nektony.com/how-to/uninstall-trend-micro-antivirus
      source_party: third-party
      detect: false
recent_research:
- title: 'AV-Comparatives Real-World Protection Test: Trend Micro Internet Security 17.9'
  url: https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/
  published_utc: '2026-11-16'
  scope_note: Independent Windows product assessment, not Mac or Chromebook efficacy.
---

# Trend Micro Internet Security

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trend%20Micro%20Internet%20Security). NVD has older version-specific Internet Security CPEs such as 12.0; no exact current 17.9 cross-platform CPE mapping was confirmed.

## Application brief

[Trend Micro’s consumer catalog](https://www.trendmicro.com/en_us/forHome/products.html) places Internet Security between its Antivirus+ and Maximum Security suites. The product combines malware and ransomware defense with phishing/scam blocking and parental controls. The current license can cover Windows, Mac and Chromebook, but each platform has a different implementation. AV-Comparatives independently tested Windows Internet Security 17.9 in 2026.

## Endpoint footprint

**Windows:** A [version 17.9 package inventory](https://www.advanceduninstaller.com/Trend-Micro-Internet-Security-164babe702568a8cb48d9c48c97ea783-application.htm) identifies `uiWinMgr.exe` as the main UI executable in `C:\Program Files\Trend Micro\Titanium\UIFramework\`. Titanium UI components are shared with other consumer editions, so confirm the Internet Security installation and license. A UI process can be absent while background scanning remains active.

**macOS:** The [2026 publisher setup guide](https://helpcenter.trendlife.com/en-us/article/tmka-09593) names `iCoreService` as a protection and network-filter component of Trend Micro Antivirus for Mac. A [May 2026 hands-on 11.9.36 installation](https://nektony.com/how-to/uninstall-trend-micro-antivirus) also observes `AFMMainUI` and the parent `/Applications/Trend Micro/` directory. These Mac indicators identify the Mac antivirus implementation covered by the entitlement, not the Windows Titanium binary; check the installed application and license to establish Internet Security specifically. The parent directory is context-only because it can contain other Trend Micro products. Chromebook endpoint process names remain unconfirmed.

## Operating system support

The [current consumer product matrix](https://www.trendmicro.com/en_us/forHome/products.html) lists Windows, Mac and Chromebook for Internet Security. The Windows 17.9 package and Mac Antivirus 11.9.36 observations support separate platform indicators; neither establishes the Chromebook implementation.

## Network telemetry

Trend Micro protection may contact update, reputation, anti-phishing and account services. The 17.9 package lists an AMSP telemetry service, but that name alone does not verify destination ownership. No stable Internet Security-specific hostname was established. Join network activity to signed process path, installed package and protection status.

## Signing certificates

A [historical uiWinMgr.exe sample](https://www.freefixer.com/library/file/uiWinMgr.exe-75974/) reports signer Trend Micro, Inc. for an older Titanium build. This is a signer-name lead, not a current certificate assertion for 17.9. Verify Authenticode subject and chain on the installed binary; no current serial or SHA-256 certificate fingerprint was established.

## Company and iconography

[Trend Micro’s fact sheet](https://www.trendmicro.com/content/dam/trendmicro/global/en/global/docs/misc/ds-corporate-company-fact-sheet.pdf) gives a 1988 United States founding and Tokyo, Japan headquarters. Its red circular Trend Micro mark appears in current consumer product branding. Intake should distinguish US origin, Japanese headquarters and the legal contracting entity.

## Analyst notes

Titanium UIFramework can belong to several consumer editions. Confirm Internet Security in installed apps or license portal before assigning the suite. uiWinMgr.exe is a UI lead and may not prove real-time engine health; review service state and version.

## TPRM intake considerations

Potential risk includes browser and web inspection, family/child content controls, cloud reputation and sample processing. Request OS-specific component inventories, sample and URL data handling, browser-extension permissions, parental-data scope, regional processing, administrative roles, update controls, false-positive escalation, incident response SLA and coexistence with enterprise endpoint tools.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:03:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [AV-Comparatives Real-World Protection Test: Trend Micro Internet Security 17.9](https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/) — 2026-11-16; Independent Windows product assessment, not Mac or Chromebook efficacy.

## Sources

- [Consumer product matrix](https://www.trendmicro.com/en_us/forHome/products.html) (First Party)
- [Internet Security 17.9 Windows file inventory](https://www.advanceduninstaller.com/Trend-Micro-Internet-Security-164babe702568a8cb48d9c48c97ea783-application.htm) (Third Party)
- [Mac Antivirus iCoreService setup](https://helpcenter.trendlife.com/en-us/article/tmka-09593) (First Party)
- [Mac Antivirus 11.9.36 endpoint observations](https://nektony.com/how-to/uninstall-trend-micro-antivirus) (Third Party)
- [Historical uiWinMgr signer record](https://www.freefixer.com/library/file/uiWinMgr.exe-75974/) (Third Party)
- [Trend Micro company facts](https://www.trendmicro.com/content/dam/trendmicro/global/en/global/docs/misc/ds-corporate-company-fact-sheet.pdf) (First Party)
- [AV-Comparatives 2026 Windows test](https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/) (Third Party)
