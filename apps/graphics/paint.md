---
title: Paint
slug: paint
category: graphics
summary: Microsoft Windows raster-image editor distributed as a Microsoft Store application.
vendor: Microsoft Corporation
website: https://support.microsoft.com/en-us/windows/get-help-with-paint-in-windows-11
chart_aliases:
- source_type: windows
  source_id: 9PCFS5B6T72H
  name: Paint
  identity_source: https://www.microsoft.com/et-ee/p/paint/9pcfs5b6t72h
  corroboration_source: https://github.com/deepseek-ai/deepseek-harness/discussions/13979
  scope_note: Exact Store ID maps to Microsoft.Paint; a 2026 observed handler path shows mspaint.exe in
    Microsoft.Paint_ WindowsApps. Generic System32 mspaint.exe is excluded.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:37:14Z'
supported_os:
- name: Windows
  scope: Windows 11 Microsoft Store Paint product 9PCFS5B6T72H; classic Feature-on-Demand Paint is a separate
    deployment.
  source: https://www.microsoft.com/et-ee/p/paint/9pcfs5b6t72h
  source_party: third-party
indicators:
  binaries:
  - value: mspaint.exe
    role: Packaged Windows Paint image; generic filename requires Microsoft.Paint package path
    source: https://github.com/deepseek-ai/deepseek-harness/discussions/13979
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.Paint_
    role: Version-independent Store package prefix; main image under PaintApp
    source: https://github.com/deepseek-ai/deepseek-harness/discussions/13979
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research:
- title: Microsoft Fixes RCE Bug in Windows Paint After Weeks of Confusion
  url: https://www.darkreading.com/application-security/microsoft-rce-bug-windows-paint-confusion
  published_utc: '2026-11-09'
  scope_note: Third-party coverage of CVE-2026-83844 and Store-patch version confusion; current NVD/MSRC
    score is 7.0, superseding early 8.1 reports.
---

# Paint

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Paint). No exact NVD CPE was established for Paint and the reviewed package/edition; adjacent products and components are excluded.

## Application brief

[Paint](https://www.microsoft.com/et-ee/p/paint/9pcfs5b6t72h) is Microsoft's local raster-image editor for screenshots, drawings, and common image formats. This card tracks Windows Store product **9PCFS5B6T72H** and its `Microsoft.Paint` package. Its features and version are serviced as a Store app and can differ from the older Windows Feature-on-Demand Paint component.

## Endpoint footprint

A [recent third-party issue with a Windows app handler trace](https://github.com/deepseek-ai/deepseek-harness/discussions/13979) records `C:\Program Files\WindowsApps\Microsoft.Paint_*_x64__8wekyb3d8bbwe\PaintApp\mspaint.exe`; [Microsoft Q&A](https://learn.microsoft.com/en-in/answers/questions/5946752/paint-stopped-working-today-and-will-neither-unins) connects Store ID **9PCFS5B6T72H** to `Microsoft.Paint` and `Microsoft.MSPaint`. Historical `C:\Windows\System32\mspaint.exe` is a different file/channel. Guard the generic filename with the Store package path and check `Get-AppxPackage Microsoft.Paint` for installed version.

## Operating system support

**Windows**: Windows 11 Microsoft Store Paint product 9PCFS5B6T72H; classic Feature-on-Demand Paint is a separate deployment.

## Network telemetry

Core drawing/editing can be local. Store updates and optional connected features may use Microsoft services, but no fixed network hostname specific to the packaged Paint image was verified. Do not infer a Paint install from generic Microsoft traffic; inspect guarded process activity and user action.

## Signing certificates

Microsoft is the Store publisher. The reviewed Store-path evidence does not expose a current `PaintApp\mspaint.exe` leaf certificate, so this card does not copy certificate details from legacy System32 Paint. Verify the installed Appx and executable signature before signer allowlisting.

## Company and iconography

[Microsoft's company facts](https://news.microsoft.com/facts-about-microsoft/) establish **1975**, **United States**. The Store page provides the current Paint palette icon and publisher identity; Microsoft product art can change without changing the package family. Confirm which Windows edition and Store channel are in scope.

## Analyst notes

[CVE-2026-83844](https://nvd.nist.gov/vuln/detail/CVE-2026-83844) is specifically mapped to Microsoft Paint versions 11.0.0.0 through before 11.2609.401.0. NVD currently shows Microsoft's revised **CVSS 3.1 7.0**, local attack vector and user interaction; early press reports cite superseded 8.1/network wording. Validate installed Store app version, not just Windows build.

## TPRM intake considerations

**Potential risk.** Untrusted image parsing can expose endpoint execution risk; generated or edited images may contain confidential screenshots or regulated data. **Intake evidence.** Record app version and Store update settings, vulnerable version inventory for CVE-2026-83844, accepted file types, AI feature policy, sensitive screenshot handling, local cache deletion, and whether managed updates reach all devices.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-07 through 2026-12-07 UTC and mention this product explicitly; checked 2026-12-07T03:36:56Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-83844](https://nvd.nist.gov/vuln/detail/CVE-2026-83844) | 2026-10-13 | Out-of-bounds read in Windows Paint can permit local code execution after user interaction. | 7.0 (v3.1, HIGH) |

## Threat intelligence and security research

- [Microsoft Fixes RCE Bug in Windows Paint After Weeks of Confusion](https://www.darkreading.com/application-security/microsoft-rce-bug-windows-paint-confusion) — 2026-11-09 (Third party). Third-party coverage of CVE-2026-83844 and Store-patch version confusion; current NVD/MSRC score is 7.0, superseding early 8.1 reports.

## Sources

- [Paint Store product](https://www.microsoft.com/et-ee/p/paint/9pcfs5b6t72h) (Third Party)
- [Store Paint executable path observation](https://github.com/deepseek-ai/deepseek-harness/discussions/13979) (Third Party)
- [Microsoft Q&A Store package report](https://learn.microsoft.com/en-in/answers/questions/5946752/paint-stopped-working-today-and-will-neither-unins) (Third Party)
- [NVD CVE-2026-83844](https://nvd.nist.gov/vuln/detail/CVE-2026-83844) (Third Party)
- [Dark Reading Paint security report](https://www.darkreading.com/application-security/microsoft-rce-bug-windows-paint-confusion) (Third Party)
- [Paint chart identity](https://www.microsoft.com/et-ee/p/paint/9pcfs5b6t72h) (Third party; exact Store/App Store product ID)
