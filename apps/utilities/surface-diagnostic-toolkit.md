---
title: Surface Diagnostic Toolkit
slug: surface-diagnostic-toolkit
category: utilities
summary: Microsoft Surface hardware diagnostic and repair utility with tests, logs, and device calibration workflows.
vendor: Microsoft Corporation
website: https://learn.microsoft.com/en-us/surface/service-guides/surface-software-repair-tools
updated: '2026-12-29'
updated_utc: '2026-12-29T23:41:06Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store desktop item 9NF1MR6C60ZF for supported Surface PCs; the observed calibration helper is package-specific, while standalone service media can differ.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9NF1MR6C60ZF?market=US&languages=en-US
  source_party: third-party
indicators:
  binaries:
  - value: GetTDMCalibrationData_x64.exe
    role: Store-package touch-display calibration helper observed during Surface Diagnostic Toolkit activity; this narrow selector does not cover every toolkit run.
    source: https://www.reddit.com/r/crowdstrike/comments/1ssovmf/
    source_party: third-party
  - value: Microsoft.Surface.Diagnostics.App.Wpf.exe
    role: Main repair-media executable named by Microsoft; Store package relationship was not measured, so context only.
    source: https://learn.microsoft.com/en-us/surface/service-guides/surface-software-repair-tools
    source_party: first-party
    detect: false
  - value: SDT.exe
    role: Store app execution alias observed in a user report; alias is not a stable main-image detector.
    source: https://www.reddit.com/r/crowdstrike/comments/1ssovmf/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.SurfaceDiagnostics_*__8wekyb3d8bbwe\Diagnostics.App.Wpf.DesktopBridge\Scripts\GetTDMCalibrationData\arch_x64\GetTDMCalibrationData_x64.exe
    role: Version-tolerant Store helper image based on a versioned sensor observation; active only when this calibration workflow runs.
    source: https://www.reddit.com/r/crowdstrike/comments/1ssovmf/
    source_party: third-party
  - value: C:\Program Files\WindowsApps\Microsoft.SurfaceDiagnostics_2.242.139.0_x64__8wekyb3d8bbwe\Diagnostics.App.Wpf.DesktopBridge\Scripts\GetTDMCalibrationData\arch_x64\GetTDMCalibrationData_x64.exe
    role: Historical complete image from a user report, included for package and version context.
    source: https://www.reddit.com/r/crowdstrike/comments/1ssovmf/
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# Surface Diagnostic Toolkit

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Surface+Diagnostic+Toolkit). NVD's reviewed exact-name search returned no product-specific application CPE for this toolkit; Surface firmware, drivers, and other diagnostic software are separate.

## Application brief

[Surface Diagnostic Toolkit](https://learn.microsoft.com/en-us/surface/service-guides/surface-software-repair-tools) runs hardware diagnostic tests and service or repair workflows for supported Microsoft Surface devices. Microsoft's guide describes device checks, log collection, repair setup, display calibration, and saved results. The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NF1MR6C60ZF?market=US&languages=en-US) identifies Store item **9NF1MR6C60ZF** and package family `Microsoft.SurfaceDiagnostics_8wekyb3d8bbwe`. Diagnostic activity may be expected on support, repair, or fleet-management endpoints.

## Operating system support

The reviewed Store package targets **Windows** on supported Surface hardware. Microsoft's [service guide](https://learn.microsoft.com/en-us/surface/service-guides/surface-software-repair-tools) also describes service-media use. Do not transfer the Store package path to standalone downloaded tools or other Surface apps.

## Endpoint footprint

A [public endpoint-sensor report](https://www.reddit.com/r/crowdstrike/comments/1ssovmf/) records `GetTDMCalibrationData_x64.exe` under `C:\Program Files\WindowsApps\Microsoft.SurfaceDiagnostics_2.242.139.0_x64__8wekyb3d8bbwe\Diagnostics.App.Wpf.DesktopBridge\Scripts\GetTDMCalibrationData\arch_x64\`. This matches the exact Store family and supports a **narrow calibration-helper presence hunt**. The same report shows an `SDT.exe` execution alias. Microsoft's [service guide](https://learn.microsoft.com/en-us/surface/service-guides/surface-software-repair-tools) names `Microsoft.Surface.Diagnostics.App.Wpf.exe` for a repair workflow, but it does not prove that image name resides in the Store build; both are context only. A missing helper hit does not rule out toolkit installation or other workflows.

## Network telemetry

Diagnostic upload, update, and support destinations can vary by tenant and repair procedure. No fixed app-exclusive hostname was verified. Correlate network events with the Store package identity, diagnostic session, user or technician, and approved service case; generic Microsoft traffic is not sufficient.

## Signing certificates

The Store catalog names **Microsoft Corporation** as publisher, while the public sensor report discussed a certificate-chain validation error for one helper sample. Neither establishes a trusted current leaf certificate for the installed package. Collect the package signature, certificate chain, file hash, and version from a known-good managed Surface before adding signer logic or classifying an alert.

## Company and iconography

[Microsoft's timeline](https://news.microsoft.com/facts-about-microsoft/) dates the company to **1975** in the United States. Surface service branding on the [toolkit listing](https://www.microsoft.com/en-us/p/surface-diagnostic-toolkit/9nf1mr6c60zf) is an analyst orientation cue; package metadata and signed files are stronger identifiers.

## Analyst notes

Calibration helpers can legitimately appear during device repair and may be launched by app-service mechanisms. Review the complete package family, installation path, file hash and signature, service ticket, parent process, and user session. A helper-process hit is not evidence that a repair succeeded or that all tests ran.

## TPRM intake considerations

**Potential risk.** Hardware diagnostics and repair operations can collect device identifiers and logs, alter calibration state, and expose support data. Inappropriate use can affect device availability or leak local diagnostic records.

**Questions and evidence to request.** Establish approved support roles, data included in saved or uploaded logs, diagnostic retention, remote-support access, firmware or calibration permissions, update channel, validation of replacement parts, service-ticket linkage, and incident escalation. Verify the executable signature before allowing a service tool exception.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:28:12Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware or security article was verified as specifically assessing this Store package. An older community discussion of a sensor alert is treated as sample context, not a confirmed compromise.

## Sources

- [Microsoft catalog for 9NF1MR6C60ZF](https://displaycatalog.mp.microsoft.com/v7.0/products/9NF1MR6C60ZF?market=US&languages=en-US) (Third-party platform; exact Windows package identity; GET reviewed 2026-12-29 UTC)
- [Surface Diagnostic Toolkit user guide](https://learn.microsoft.com/en-us/surface/service-guides/surface-software-repair-tools) (First party; tool purpose, repair-media image, and workflows; GET reviewed 2026-12-29 UTC)
- [Endpoint report of versioned Store helper](https://www.reddit.com/r/crowdstrike/comments/1ssovmf/) (Third-party user observation; exact package helper path and execution alias; GET reviewed 2026-12-29 UTC)
- [Microsoft company timeline](https://news.microsoft.com/facts-about-microsoft/) (First party; company origin; GET reviewed 2026-12-29 UTC)
