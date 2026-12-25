---
title: Diagnostic Data Viewer
slug: diagnostic-data-viewer
category: utilities
summary: Microsoft's Windows app for inspecting and exporting diagnostic data the device sends to Microsoft.
vendor: Microsoft Corporation
website: https://learn.microsoft.com/en-us/windows/privacy/diagnostic-data-viewer-overview
chart_aliases:
- source_type: windows
  source_id: 9N8WTRRSQ8F7
  name: Diagnostic Data Viewer
  identity_source: https://apps.microsoft.com/detail/9n8wtrrsq8f7
  corroboration_source: https://learn.microsoft.com/en-us/windows/privacy/diagnostic-data-viewer-overview
  scope_note: Microsoft documentation links the exact Store ID; independent Windows crash logs pair DiagnosticDataViewer.exe with Microsoft.DiagnosticDataViewer_ package paths. Historical package versions require current endpoint validation.
updated: '2026-12-25'
updated_utc: '2026-12-25T16:43:13Z'
supported_os:
- name: Windows
  scope: Microsoft Store app on Windows 10 version 1803 and later or Windows 11; Windows Server uses a separate PowerShell module rather than this Store app.
  source: https://learn.microsoft.com/en-us/windows/privacy/diagnostic-data-viewer-overview
  source_party: first-party
indicators:
  binaries:
  - value: DiagnosticDataViewer.exe
    role: Store app launch executable in Windows crash reports
    source: https://learn.microsoft.com/de-ch/answers/questions/4326050/diagnosticdataviewer-exe-funktioniert-nicht-mehr
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.DiagnosticDataViewer_
    role: Version-independent Store package prefix observed with DiagnosticDataViewer.exe
    source: https://www.bleepingcomputer.com/forums/t/736988/please-help-infected-im-not-sure-what-to-call-it/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
windows_process_path_guard: true
---

# Diagnostic Data Viewer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Diagnostic+Data+Viewer). The reviewed NVD keyword search for Microsoft Diagnostic Data Viewer returned no exact current application CPE. Similar names, distribution wrappers, and dependencies are excluded.

## Application brief

[Diagnostic Data Viewer](https://learn.microsoft.com/en-us/windows/privacy/diagnostic-data-viewer-overview) is Microsoft's Windows app for showing device diagnostic events, their categories, and detailed JSON payloads. It lets users search events, inspect a usage summary, and export data to CSV. Microsoft's documentation links [Store item 9N8WTRRSQ8F7](https://apps.microsoft.com/detail/9n8wtrrsq8f7). Turning on diagnostic data viewing stores a local history; Microsoft says it can use up to **1 GB by default** and advises turning it off when the review is done. A viewer process does not itself show that new telemetry was sent at that moment.

## Operating system support

Microsoft lists **Windows 10 version 1803 and later** and **Windows 11** for the app. The [same documentation](https://learn.microsoft.com/en-us/windows/privacy/diagnostic-data-viewer-overview) describes a separate PowerShell module for devices without Microsoft Store, including Windows Server; that module is outside this Store-card endpoint footprint. No macOS or Linux client is claimed.

## Endpoint footprint

An independent [Windows crash report](https://www.bleepingcomputer.com/forums/t/736988/please-help-infected-im-not-sure-what-to-call-it/) records `DiagnosticDataViewer.exe` at `C:\Program Files\WindowsApps\Microsoft.DiagnosticDataViewer_4.2007.3014.0_x64__8wekyb3d8bbwe\DiagnosticDataViewer.exe`. A later [Microsoft Q&A user report](https://learn.microsoft.com/de-ch/answers/questions/4326050/diagnosticdataviewer-exe-funktioniert-nicht-mehr) records version `4.2209.22661.0` in the same package family and executable path. The chart's exact Store ID is separately anchored by [Microsoft's product documentation](https://learn.microsoft.com/en-us/windows/privacy/diagnostic-data-viewer-overview), which links that Store item. The generated hunt pairs executable and version-independent `Microsoft.DiagnosticDataViewer_` path prefix. Both observations are historical and user-submitted; verify current package registration and version on a target endpoint.

## Network telemetry

The app displays Windows diagnostic data collected by other components and may display events queued for upload. Microsoft explicitly notes that an event in the viewer may not yet have been uploaded. No fixed app-specific hostname was verified. A `microsoft.com` destination or Windows telemetry event alone does not prove this viewer is installed or open; use process and package telemetry for presence and Windows diagnostic policy for data-flow assessment.

## Signing certificates

The [Store listing](https://apps.microsoft.com/detail/9n8wtrrsq8f7) identifies **Microsoft Corporation** as publisher. The [endpoint inventory](https://www.bleepingcomputer.com/forums/t/736988/please-help-infected-im-not-sure-what-to-call-it/) labels the package Microsoft Corporation, but it does not expose the executable's validated leaf certificate subject, serial, or fingerprint. Verify the installed MSIX and executable signatures before certificate-based allowlisting.

## Company and iconography

[Microsoft's corporate facts](https://news.microsoft.com/facts-about-microsoft/) date its founding to **1975** and list its headquarters in **Redmond, Washington, United States**. The [official Store item](https://apps.microsoft.com/detail/9n8wtrrsq8f7) provides the current application icon; use it as visual reference only, since an icon can be copied. The app is a Microsoft product within the Windows privacy and diagnostics portfolio, not a separate vendor entity.

## Analyst notes

An installed viewer does not imply diagnostic data viewing is enabled. If it is enabled, local diagnostic history and an exported CSV can contain device, software, and usage details. Check Windows diagnostic policy, user session, CSV export activity, retention setting, and incident authorization before drawing conclusions about data access or sharing. The PowerShell module is a separate application-presence signal.

## TPRM intake considerations

**Potential risk.** The app can reveal diagnostic event payloads and export them to CSV. Local history consumes disk space and may contain sensitive device or usage metadata. **Questions and evidence to request.** Record the Windows diagnostic-data level and legal basis, authorized viewers, local history duration and capacity, export destinations and retention, privacy review for Microsoft 365 diagnostic data if enabled, account permissions, Store update policy, incident response, and deletion/offboarding process. Distinguish the viewer's local display from the Windows diagnostic data service's upload behavior.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-25 through 2026-12-25 UTC; checked 2026-12-25T16:29:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, malware, or security story published in the reviewed six-month window was verified for this Store app. Broad Windows telemetry and privacy reporting is not treated as an exploit report for the viewer.

## Sources

- [Microsoft Diagnostic Data Viewer overview](https://learn.microsoft.com/en-us/windows/privacy/diagnostic-data-viewer-overview) (First party; exact Store link, functions, OS and data handling)
- [Microsoft Store item 9N8WTRRSQ8F7](https://apps.microsoft.com/detail/9n8wtrrsq8f7) (Store metadata; exact ranked identity and icon)
- [Independent crash and installed-package inventory](https://www.bleepingcomputer.com/forums/t/736988/please-help-infected-im-not-sure-what-to-call-it/) (Third party, user-submitted; executable and path)
- [Later Microsoft Q&A crash path](https://learn.microsoft.com/de-ch/answers/questions/4326050/diagnosticdataviewer-exe-funktioniert-nicht-mehr) (Third party, user-submitted; corroborating executable and package family)
- [Microsoft corporate facts](https://news.microsoft.com/facts-about-microsoft/) (First party; founding and headquarters)
