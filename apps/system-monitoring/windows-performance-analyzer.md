---
title: Windows Performance Analyzer
slug: windows-performance-analyzer
category: system-monitoring
summary: Microsoft ETW trace viewer and analysis interface for Windows performance investigations.
vendor: Microsoft Corporation
website: https://learn.microsoft.com/en-us/windows-hardware/test/wpt/getting-started--windows-performance-analyzer--wpa-
chart_aliases:
- source_type: windows
  source_id: 9N0W1B2BXGNZ
  name: Windows Performance Analyzer
  identity_source: https://www.microsoft.com/en-us/p/windows-performance-analyzer/9n0w1b2bxgnz
  corroboration_source: https://github.com/microsoft/MSO-Scripts/blob/main/src/INCLUDE.WPA.ps1
  scope_note: Exact Microsoft Store Windows Performance Analyzer package; ADK-installed Windows Performance
    Toolkit and portable builds have distinct install roots.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Exact Microsoft Store desktop package Microsoft.WindowsPerformanceAnalyzer_8wekyb3d8bbwe; ADK channel
    separately documented.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9N0W1B2BXGNZ?market=US&languages=en-US
  source_party: third-party
indicators:
  binaries:
  - value: wpa.exe
    role: Windows Performance Analyzer user interface image; require Store package root because ADK also installs
      wpa.exe
    source: https://github.com/microsoft/MSO-Scripts/blob/main/src/INCLUDE.WPA.ps1
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.WindowsPerformanceAnalyzer_*__8wekyb3d8bbwe
    role: Default version- and architecture-tolerant Store package image root derived from exact catalog family
      and Microsoft MSIX package-volume rules
    source: https://displaycatalog.mp.microsoft.com/v7.0/products/9N0W1B2BXGNZ?market=US&languages=en-US
    source_party: third-party
  - value: C:\Program Files (x86)\Windows Kits\10\Windows Performance Toolkit\wpa.exe
    role: ADK-installed alternate channel; context only and excluded from Store selector
    source: https://techcommunity.microsoft.com/blog/testingspotblog/cook-book-on-windows-mobile-app-performance-using-windows-performance-analyzerwp/367760
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# Windows Performance Analyzer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Windows+Performance+Analyzer). NVD search did not establish an exact CPE for the reviewed Windows Performance Analyzer product. Similar names and other editions are excluded.

## Application brief

[Microsoft’s WPA guide](https://learn.microsoft.com/en-us/windows-hardware/test/wpt/getting-started--windows-performance-analyzer--wpa-) describes a graphical analyzer for Event Tracing for Windows (ETW) recordings from Windows Performance Recorder, Xperf, or assessment workflows. It pivots CPU, I/O, memory, and other event data through graphs and tables, with symbol resolution when configured. [Microsoft’s own script](https://github.com/microsoft/MSO-Scripts/blob/main/src/INCLUDE.WPA.ps1) points to this exact Store ID as a WPA acquisition path. The Store app is an analysis client, not an always-on endpoint sensor; it does not by itself create every ETL trace it reads.

## Operating system support

This card covers **Windows desktop** via the exact Store listing. The [Windows Performance Toolkit documentation](https://learn.microsoft.com/en-us/windows-hardware/test/wpt/) also describes ADK delivery, but the ADK installation directory is excluded from this package detector. No matching native macOS or Linux WPA client is established.

## Endpoint footprint

The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9N0W1B2BXGNZ?market=US&languages=en-US) identifies package family `Microsoft.WindowsPerformanceAnalyzer_8wekyb3d8bbwe` and application IDs for the analyzer and companion exporter/Xperf components. Microsoft’s script names `wpa.exe` and links Store ID `9N0W1B2BXGNZ`. [Bruce Dawson’s Store-versus-SDK field review](https://randomascii.wordpress.com/2021/11/12/windows-performance-analyzer-from-store-or-sdk/) independently binds that exact Store ID to the `wpa.exe` app execution alias and also lists `wpaexporter.exe` and `xperf.exe` aliases shared with a separate Store SKU; those alias basenames alone do not prove this package launched. The [MSIX installation guide](https://learn.microsoft.com/en-us/windows/msix/desktop/desktop-to-uwp-behind-the-scenes) documents the default `C:\Program Files\WindowsApps\<package_full_name>` volume, so the detector pairs `wpa.exe` with that exact package-family root. The root is derived from package metadata and MSIX installation rules rather than a sampled image path; verify the installed package image on the target device. A package can be moved to another volume; verify its installed location. `wpa.exe` under `Windows Kits` identifies an ADK channel and is deliberately context only. The catalog’s component IDs do not by themselves establish every companion process basename.

## Network telemetry

Opening local ETL files may involve no application-specific network access. Configured symbol servers, including Microsoft symbol services, and user-provided remote traces can create traffic that reflects analyst workflow rather than installation. No stable WPA-only hostname was verified for a presence detector. Review symbol path, source of traces, and outbound transfers when investigating data movement.

## Signing certificates

The [Store catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9N0W1B2BXGNZ?market=US&languages=en-US) reports package publisher name `CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US`. This is package publisher metadata; no current leaf signing certificate fingerprint, issuer, serial, or expiry for the Store image was established. Validate locally when assurance requires a specific signature.

## Company and iconography

[Microsoft’s company facts](https://news.microsoft.com/facts-about-microsoft/) identify a 1975 United States founding. The [Store card](https://www.microsoft.com/en-us/p/windows-performance-analyzer/9n0w1b2bxgnz) carries Microsoft’s WPA application icon and publisher label. Icon and title are visual cues; package family and image path provide the stronger endpoint identity.

## Analyst notes

An ETL file can contain command lines, file names, machine identifiers, performance data, and other sensitive operational detail. A `wpa.exe` process does not show which trace was read or exported. Pair package identity and process start with file-access and export activity before drawing conclusions.

## TPRM intake considerations

**Potential risk.** Trace files may include confidential system details. Public symbol-service lookups and trace sharing can disclose module paths or debugging context; third-party plugins and profiles may extend the analysis surface. Improper trace collection can also impose endpoint overhead.

**Questions and evidence to request.** Which users can capture and open traces? Where are ETL files, profiles, and symbol caches stored, shared, retained, and deleted? Which symbol servers and extensions are permitted? Request package provenance, update owner, signer validation, access controls, data-classification handling, and incident process. Record whether Store or ADK delivery is approved.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:16:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware story was established for this exact Store package during this review. General ETW or Windows platform findings should not be attached to WPA without product-specific evidence.

## Sources

- [Exact Store listing](https://www.microsoft.com/en-us/p/windows-performance-analyzer/9n0w1b2bxgnz) (Store platform; ranked product identity and icon; reviewed 2026-12-28T16:14:39Z)
- [Exact Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9N0W1B2BXGNZ?market=US&languages=en-US) (Store platform; package family, publisher subject, desktop package and component IDs; reviewed 2026-12-28T16:14:39Z)
- [Microsoft WPA guide](https://learn.microsoft.com/en-us/windows-hardware/test/wpt/getting-started--windows-performance-analyzer--wpa-) (First party; functionality and trace types; reviewed 2026-12-28T16:14:39Z)
- [Microsoft WPT overview](https://learn.microsoft.com/en-us/windows-hardware/test/wpt/) (First party; ADK channel and component distinction; reviewed 2026-12-28T16:14:39Z)
- [Microsoft script linking Store ID and wpa.exe](https://github.com/microsoft/MSO-Scripts/blob/main/src/INCLUDE.WPA.ps1) (First party; Store identity and process name; reviewed 2026-12-28T16:14:39Z)
- [Microsoft MSIX installation rules](https://learn.microsoft.com/en-us/windows/msix/desktop/desktop-to-uwp-behind-the-scenes) (First party; default package volume and caveat; reviewed 2026-12-28T16:14:39Z)
- [Store-versus-SDK alias analysis](https://randomascii.wordpress.com/2021/11/12/windows-performance-analyzer-from-store-or-sdk/) (Third party; exact Store ID and WPA/companion execution aliases; reviewed 2026-12-28 UTC)
- [Microsoft company facts](https://news.microsoft.com/facts-about-microsoft/) (First party; founding and country; reviewed 2026-12-28T16:14:39Z)
