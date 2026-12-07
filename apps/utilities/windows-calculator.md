---
title: Windows Calculator
slug: windows-calculator
category: utilities
summary: Microsoft Windows calculator app with arithmetic, scientific, programmer, graphing, and conversion
  modes.
vendor: Microsoft
website: https://github.com/microsoft/calculator
chart_aliases:
- source_type: windows
  source_id: 9WZDNCRFHVN5
  name: Windows Calculator
  identity_source: https://www.microsoft.com/en-us/p/windows-calculator/9wzdncrfhvn5
  corroboration_source: https://github.com/microsoft/calculator/issues/1971
  scope_note: Microsoft-hosted project issue records CalculatorApp.exe and full Microsoft.WindowsCalculator_
    Store package path; 2025 report corroborates current naming.
updated: '2026-12-07'
updated_utc: '2026-12-07T04:00:48Z'
supported_os:
- name: Windows
  scope: Windows 10/11 Microsoft Store Calculator package; reviewed process/path observations from 2023
    and 2025.
  source: https://apps.microsoft.com/detail/9wzdncrfhvn5
  source_party: third-party
indicators:
  binaries:
  - value: CalculatorApp.exe
    role: Windows Calculator packaged application process
    source: https://github.com/microsoft/calculator/issues/1971
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.WindowsCalculator_
    role: Version-independent package prefix for CalculatorApp.exe
    source: https://github.com/microsoft/calculator/issues/1971
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
windows_process_path_guard: true
---

# Windows Calculator

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20Windows%20Calculator). No exact NVD CPE was verified for the standalone Microsoft.WindowsCalculator Store app; Microsoft Windows OS entries are different products.

## Application brief

[Windows Calculator](https://github.com/microsoft/calculator) is Microsoft’s open-source desktop calculator with standard, scientific, programmer, graphing, date, and unit conversion workflows. The ranked product is [Microsoft Store item 9WZDNCRFHVN5](https://apps.microsoft.com/detail/9wzdncrfhvn5). The `calc.exe` launcher and the package’s running `CalculatorApp.exe` serve different roles; only the latter is used as a process indicator here.

## Operating system support

The reviewed item is a **Windows** Store app. The [Microsoft Calculator repository](https://github.com/microsoft/calculator) documents Windows packaging and source; do not infer macOS or Linux app presence from browser calculator use.

## Endpoint footprint

A [user crash report in Microsoft’s Calculator repository](https://github.com/microsoft/calculator/issues/1971) records `CalculatorApp.exe` at `C:\Program Files\WindowsApps\Microsoft.WindowsCalculator_11.2210.0.0_x64__8wekyb3d8bbwe\CalculatorApp.exe` and the matching package full name. A [later user report on a Microsoft repository](https://github.com/microsoft/PowerToys/issues/31735) shows version `11.2508.4.0` with the same process and package family. Use the process and `Microsoft.WindowsCalculator_` path prefix together. `calc.exe` in System32 is a launcher and could create false attribution if treated as the Store app image.

## Network telemetry

Arithmetic and conversions can be local. No destination host uniquely associated with this Calculator package was verified. App Store updates and feedback links may create Microsoft traffic but are not evidence of active calculator use.

## Signing certificates

The package is distributed under Microsoft’s Store identity. The cited crash reports do not establish an Authenticode leaf subject, serial, or fingerprint for a current `CalculatorApp.exe`; verify locally.

## Company and iconography

[Microsoft states](https://news.microsoft.com/about/) it was founded in **1975** in the **United States**. The [Store listing](https://apps.microsoft.com/detail/9wzdncrfhvn5) shows Calculator iconography; icon changes with product releases and is not a security identity.

## Analyst notes

A Calculator launch is normal user activity. Investigate unusual parents, command-line or URI triggers, modified package state, or image path outside the Store package before treating it as suspicious. Package prefix plus process establishes presence more reliably than `calc.exe` alone.

## TPRM intake considerations

**Potential risk.** Calculator normally has low data exposure but may handle pasted figures, currency values, and calculations that appear in clipboard or telemetry. The practical intake focus is software provenance and update management rather than a broad external service assessment.

**Questions and evidence to request.** Confirm approved Store update channel, version inventory, privacy and diagnostic settings, URI handler policy, accessibility integration, installed package signature, security advisory process, and removal/reinstall ownership.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story in the six-month window was verified for the Microsoft Store Calculator package. Windows OS or PowerToys findings are distinct scopes.

## Sources

- [Microsoft Calculator source repository](https://github.com/microsoft/calculator) (First party)
- [Calculator Microsoft Store item](https://apps.microsoft.com/detail/9wzdncrfhvn5) (Third party; platform metadata)
- [Microsoft Calculator crash report with exact path](https://github.com/microsoft/calculator/issues/1971) (Third party; user log)
- [Later Store path corroboration](https://github.com/microsoft/PowerToys/issues/31735) (Third party; user report)
- [Microsoft founding history](https://news.microsoft.com/about/) (First party)
