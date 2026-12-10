---
title: Windows HDR Calibration
slug: windows-hdr-calibration
category: utilities
summary: Microsoft Store app for creating HDR display color profiles on Windows 11.
vendor: Microsoft
website: https://support.microsoft.com/en-us/windows/hardware/display-graphics/calibrate-your-hdr-display-using-the-windows-hdr-calibration-app
updated: '2026-12-10'
updated_utc: '2026-12-10T13:00:09Z'
supported_os:
- name: Windows
  scope: Microsoft Store product 9N7F2SM5D1LR on Windows 11 with an HDR-capable display; the process and package-prefix observations are from independent endpoint reports.
  source: https://support.microsoft.com/en-us/windows/hardware/display-graphics/calibrate-your-hdr-display-using-the-windows-hdr-calibration-app
  source_party: first-party
indicators:
  binaries:
  - value: WindowsHDRCalibration.exe
    role: Store app process reported during a user troubleshooting session; pair with package path before attribution
    source: https://steamcommunity.com/app/966610/discussions/0/592887665229112234/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\MicrosoftCorporationII.WindowsHDRCalibration_
    role: Version-independent prefix of an observed installed Microsoft Store package, not a standalone installer location
    source: https://www.bleepingcomputer.com/forums/t/804176/bsod-driver-power-state-failure-9f/
    source_party: third-party
  - value: C:\Users\<user>\AppData\Local\Packages\MicrosoftCorporationII.WindowsHDRCalibration_8wekyb3d8bbwe\LocalState
    role: User-specific HDR profile state, useful for corroboration but not a process image
    source: https://learn.microsoft.com/en-us/answers/questions/6063101/windows-hdr-calibration-tool-the-specified-file-co
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
windows_process_path_guard: true
---

# Windows HDR Calibration

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Windows%20HDR%20Calibration). No exact NVD CPE was verified for the standalone Store package; Windows OS and other color tools are distinct.

## Application brief

[Microsoft's support guide](https://support.microsoft.com/en-us/windows/hardware/display-graphics/calibrate-your-hdr-display-using-the-windows-hdr-calibration-app) describes a full-screen Windows 11 app that walks a user through dark-detail, bright-detail, and peak-brightness test patterns, then writes an HDR color profile for an HDR-capable display. It also offers a color-saturation adjustment. The [DirectX launch article](https://devblogs.microsoft.com/directx/the-windows-hdr-calibration-app-is-here/) identifies the Microsoft Store as the distribution channel. The ranked Store identity is [9N7F2SM5D1LR](https://www.microsoft.com/en-us/p/windows-hdr-calibration/9n7f2sm5d1lr). Calibration output affects how Windows maps HDR content on the selected display; it is not a continuously running remote service.

## Operating system support

The [support requirements](https://support.microsoft.com/en-us/windows/hardware/display-graphics/calibrate-your-hdr-display-using-the-windows-hdr-calibration-app) specify **Windows 11**, an HDR-capable display, HDR enabled, and a compatible graphics stack. This brief does not attribute the Windows Settings display-calibration flow, GPU vendor controls, or unrelated ICC utilities to the Store app. No macOS or Linux edition of this exact Microsoft product is claimed.

## Endpoint footprint

A [user's application log](https://steamcommunity.com/app/966610/discussions/0/592887665229112234/) names the process `WindowsHDRCalibration.exe` while discussing the Microsoft Store utility. A separate [Windows package inventory](https://www.bleepingcomputer.com/forums/t/804176/bsod-driver-power-state-failure-9f/) lists **Windows HDR Calibration** at `C:\Program Files\WindowsApps\MicrosoftCorporationII.WindowsHDRCalibration_1.0.152.0_x64__8wekyb3d8bbwe`. Another [Microsoft Q&A user report](https://learn.microsoft.com/en-us/answers/questions/6063101/windows-hdr-calibration-tool-the-specified-file-co) records the package's per-user `LocalState` folder for `.icc` profiles. The process and install-prefix detections are guarded together because each observation is independent and versioned. Confirm the endpoint's package family, file path, publisher signature, and version before attributing a hit to this Store item. Profile state alone is not evidence that the app is currently running.

## Network telemetry

The calibration workflow and resulting `.icc` profile are local. The reviewed Microsoft documentation does not give an app-specific backend hostname. Microsoft Store download, update, and telemetry traffic may be present, but a Microsoft domain by itself cannot identify this utility. No domain detector is emitted.

## Signing certificates

The Store listing names Microsoft as publisher and the endpoint inventory labels the installed package **Microsoft Corp.** Neither source supplies a verified current Authenticode leaf subject, serial, fingerprint, or expiry for `WindowsHDRCalibration.exe`. Verify the installed package and file signatures locally before signer-based enforcement.

## Company and iconography

[Microsoft's company facts](https://news.microsoft.com/facts-about-microsoft/) identify its founding in **1975** in the **United States**. The [Store listing](https://www.microsoft.com/en-us/p/windows-hdr-calibration/9n7f2sm5d1lr) is the icon reference for this app; the icon and localized display name may change between releases and are not sufficient for identity verification.

## Analyst notes

An approved calibration session can create or replace a user color profile. Investigate unexpected launches from unusual parent processes, a process using the same name outside the Store package, or an unsigned replacement. Examine the package family and actual file signature before treating a filename match as benign or malicious.

## TPRM intake considerations

**Potential risk.** The utility changes user display profiles rather than holding business data or remote-control privileges. The main enterprise concerns are trusted Store distribution, software updates, profile changes on managed displays, and user-impact support for color-critical workflows.

**Questions and evidence to request.** Confirm Store product ID and package family, approved deployment channel, version and update ownership, signature validation, supported Windows and GPU versions, profile backup/rollback, accessibility requirements, diagnostic data collection, vulnerability disclosure path, and whether calibration is permitted on managed or regulated displays.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story from the reviewed six-month window was verified for this Microsoft Store package. General Windows or ICC profile findings are a different scope.

## Sources

- [Microsoft HDR Calibration support, features, and requirements](https://support.microsoft.com/en-us/windows/hardware/display-graphics/calibrate-your-hdr-display-using-the-windows-hdr-calibration-app) (First party)
- [Microsoft DirectX launch article](https://devblogs.microsoft.com/directx/the-windows-hdr-calibration-app-is-here/) (First party)
- [Exact Microsoft Store product ID](https://www.microsoft.com/en-us/p/windows-hdr-calibration/9n7f2sm5d1lr) (Third party; platform metadata)
- [User process-name report](https://steamcommunity.com/app/966610/discussions/0/592887665229112234/) (Third party; process identity)
- [Installed package path inventory](https://www.bleepingcomputer.com/forums/t/804176/bsod-driver-power-state-failure-9f/) (Third party; package path)
- [Microsoft Q&A user profile-path report](https://learn.microsoft.com/en-us/answers/questions/6063101/windows-hdr-calibration-tool-the-specified-file-co) (Third party; user-supplied state path)
- [Microsoft company facts](https://news.microsoft.com/facts-about-microsoft/) (First party)
