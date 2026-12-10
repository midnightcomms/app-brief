---
title: TotalAV
slug: totalav
category: endpoint-security
summary: Consumer antivirus application family with Windows and Mac real-time scanning plus separate mobile apps and optional
  web/VPN features.
vendor: Total Security Limited
website: https://www.totalav.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:12:34Z'
supported_os:
- name: Windows
  scope: Current Windows v7 agent; v6 remains a distinct legacy install path in publisher support.
  source: https://help.totalav.com/en/tech/av/setup/-/av-setup-system-requirements
  source_party: first-party
- name: macOS
  scope: Native Intel/Apple Silicon TotalAV application with real-time protection; the observed Mac login helper is an installation lead, not protection-state proof.
  source: https://help.totalav.com/en/tech/av/setup/-/av-setup-system-requirements
  source_party: first-party
- name: Android
  scope: Separate Android app with real-time activity scanning, subject to permissions and plan.
  source: https://help.totalav.com/en/tech/av/av-malware/-/av-m-how-to-enable-real-time-protection
  source_party: first-party
- name: iOS
  scope: Separate iOS application; publisher explicitly states iOS app does not run antivirus.
  source: https://help.totalav.com/en/tech/av/av-malware/-/av-m-how-to-enable-real-time-protection
  source_party: first-party
indicators:
  binaries:
  - value: TotalAV.exe
    role: Windows v7 application UI, documented in 7.2.77 package inventory.
    source: https://www.advanceduninstaller.com/TotalAV-10b9e2713a3ce066eb18d380de019499-application.htm
    source_party: third-party
    detect: true
  - value: SecurityService.exe
    role: Windows v7 security service component packaged alongside TotalAV.exe; generic name requires path guard.
    source: https://www.advanceduninstaller.com/TotalAV-10b9e2713a3ce066eb18d380de019499-application.htm
    source_party: third-party
    detect: true
  paths:
  - value: C:\Program Files\TotalAV\
    role: Observed Windows v7 installation root.
    source: https://www.advanceduninstaller.com/TotalAV-10b9e2713a3ce066eb18d380de019499-application.htm
    source_party: third-party
    detect: true
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: AVLaunchHelper
      role: Loaded TotalAV Mac login item in a September 2026 EtreCheck report; a launch helper alone does not prove active scanning.
      source: https://discussions.apple.com/thread/256361565?page=2
      source_party: third-party
    paths:
    - value: /Applications/TotalAV.app/Contents/Library/LoginItems/AVLaunchHelper.app/
      role: Product-scoped Mac login helper bundle in the same 2026 endpoint report.
      source: https://discussions.apple.com/thread/256361565?page=2
      source_party: third-party
    - value: /Applications/TotalAV.app/
      role: Parent Mac application bundle in the 2026 report; correlate with helper or package inventory.
      source: https://discussions.apple.com/thread/256361565?page=2
      source_party: third-party
      detect: false
recent_research:
- title: 'AV-Comparatives Real-World Protection Test: TotalAV Premium'
  url: https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/
  published_utc: '2026-11-16'
  scope_note: The independent Windows run intentionally used v6 although v7 existed; v7 endpoint indicators come from separate
    package evidence.
- title: SE Labs macOS Home Anti-Malware report includes TotalAV Premium
  url: https://selabs.uk/reports/security-evaluation-test-report-macos-home-anti-malware-2026-08/
  published_utc: '2026-09-22'
  scope_note: Mac protection efficacy research; not an exact Mac process inventory.
---

# TotalAV

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=TotalAV). NVD records include version-specific TotalAV 6.x CPEs; these do not give an exact current v7 family or Mac mapping.

## Application brief

[TotalAV’s product pages](https://www.totalav.com/) describe anti-malware scanning, real-time protection and optional WebShield, VPN, ad blocking and account features. Premium is a subscription tier of the TotalAV application family, not a separate endpoint agent. The [publisher setup guide](https://help.totalav.com/en/tech/av/setup/-/av-setup-how-to-download-and-install) separates Windows v7 from legacy v6, Mac and mobile installers. AV-Comparatives independently tested Premium v6 in 2026 despite v7 availability, so test results and the v7 package inventory must not be conflated.

## Endpoint footprint

**Windows:** A [7.2.77 inventory](https://www.advanceduninstaller.com/TotalAV-10b9e2713a3ce066eb18d380de019499-application.htm) lists `TotalAV.exe`, `SecurityService.exe`, `Av.Security.Service.exe` and `AvEngine.exe` in `C:\Program Files\TotalAV\`. The generated hunt uses the named application and service with a path guard; the generic service name alone is unsafe.

**macOS:** A [September 2026 EtreCheck endpoint report](https://discussions.apple.com/thread/256361565?page=2) shows a loaded `AVLaunchHelper` login item at `/Applications/TotalAV.app/Contents/Library/LoginItems/AVLaunchHelper.app/` and TotalAV extensions under the parent app bundle. This is an installed-app lead, not proof that the real-time scanning extension is enabled; verify protection state and subscription in the Mac app. iOS is a separate security app without antivirus scanning per publisher documentation.

## Operating system support

[Current requirements](https://help.totalav.com/en/tech/av/setup/-/av-setup-system-requirements) list Windows, macOS, Android and iOS, with different OS/version and architecture constraints. [Real-time protection guidance](https://help.totalav.com/en/tech/av/av-malware/-/av-m-how-to-enable-real-time-protection) explicitly excludes antivirus operation on iOS. No Linux desktop build was verified.

## Network telemetry

Subscription activation, update downloads, cloud malware decisions, optional WebShield and VPN can all produce traffic. No destination was verified as a unique TotalAV v7 install indicator. For network hunts, require a known installed process/path and distinguish VPN exits from antivirus update endpoints.

## Signing certificates

A [2026 examined v7 installer](https://addremoveprograms.com/application/totalav-antivirus/) reports Authenticode signer Total Security Limited. This identifies that installer, not every installed component. No serial or SHA-256 certificate fingerprint for the current on-disk binaries was verified. Check local signatures and file versions before allowlisting.

## Company and iconography

[Total Security Limited terms](https://www.totalsecurity.com/terms) identify a company incorporated in England and trading as TotalAV; the company registration number is 10161957. The current marketing uses a multicolor shield with a central check. Request the exact contracting and payment-processing entities for the relevant region.

## Analyst notes

The Windows v7 process/path pair supports installed application presence but does not identify Premium entitlement. Obtain plan and activated modules from the account or product UI. Do not promote v6 independent test scores into a v7 outcome or treat iOS app presence as antivirus coverage.

## TPRM intake considerations

Potential risk includes broad file access, sample/cloud scanning, web URL filtering, optional VPN browsing metadata and account-linked device data. Intake should request platform-specific features, data flows and subprocessors, sample retention, VPN region/logging, browser extension privileges, administrator and MFA controls, false-positive workflow, update mechanisms, incident notices and uninstall behavior.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:03:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [AV-Comparatives Real-World Protection Test: TotalAV Premium](https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/) — 2026-11-16; The independent Windows run intentionally used v6 although v7 existed; v7 endpoint indicators come from separate package evidence.
- [SE Labs macOS Home Anti-Malware report includes TotalAV Premium](https://selabs.uk/reports/security-evaluation-test-report-macos-home-anti-malware-2026-08/) — 2026-09-22; Mac protection efficacy research; not an exact Mac process inventory.

## Sources

- [TotalAV product overview](https://www.totalav.com/) (First Party)
- [TotalAV current system requirements](https://help.totalav.com/en/tech/av/setup/-/av-setup-system-requirements) (First Party)
- [TotalAV real-time protection differences](https://help.totalav.com/en/tech/av/av-malware/-/av-m-how-to-enable-real-time-protection) (First Party)
- [TotalAV 7.2.77 Windows file inventory](https://www.advanceduninstaller.com/TotalAV-10b9e2713a3ce066eb18d380de019499-application.htm) (Third Party)
- [2026 v7 installer signature review](https://addremoveprograms.com/application/totalav-antivirus/) (Third Party)
- [2026 TotalAV Mac helper and app observation](https://discussions.apple.com/thread/256361565?page=2) (Third Party)
- [Total Security Limited terms](https://www.totalsecurity.com/terms) (First Party)
- [AV-Comparatives 2026 Windows test](https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/) (Third Party)
