---
title: Power BI Report Builder
slug: power-bi-report-builder
category: business-intelligence
summary: Windows authoring client for pixel-precise paginated reports, data connections, and Power BI publication.
vendor: Microsoft Corporation
website: https://learn.microsoft.com/en-us/power-bi/paginated-reports/report-builder-power-bi
updated: '2026-12-29'
updated_utc: '2026-12-29T23:35:55Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store desktop package 9N3BL69HC2MC and separately available Microsoft download-center installer; this detector is guarded to the Store image.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9N3BL69HC2MC?market=US&languages=en-US
  source_party: third-party
indicators:
  binaries:
  - value: PowerBIReportBuilder.exe
    role: Main report-authoring process in a versioned Microsoft Store package; require the WindowsApps image path.
    source: https://community.fabric.microsoft.com/discussions/reportserver/report-builder-no-longer-opens/4125384
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.PowerBIReportBuilder_*__8wekyb3d8bbwe\VFS\ProgramFilesX64\Power BI Report Builder\PowerBIReportBuilder.exe
    role: Version-tolerant Store image selector based on the observed package path; architecture and layout should be checked against the deployed build.
    source: https://community.fabric.microsoft.com/discussions/reportserver/report-builder-no-longer-opens/4125384
    source_party: third-party
  - value: C:\Program Files\WindowsApps\Microsoft.PowerBIReportBuilder_15.7.1811.0_x64__8wekyb3d8bbwe\VFS\ProgramFilesX64\Power BI Report Builder\PowerBIReportBuilder.exe
    role: Historical full image from a user crash report, shown for investigation context.
    source: https://community.fabric.microsoft.com/discussions/reportserver/report-builder-no-longer-opens/4125384
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# Power BI Report Builder

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Power+BI+Report+Builder). NVD's exact-name search returned no product-specific application CPE for this Windows authoring client; Power BI service and other Report Builder editions are not substituted.

## Application brief

[Power BI Report Builder](https://learn.microsoft.com/en-us/power-bi/paginated-reports/report-builder-power-bi) authors paginated `.rdl` reports with datasets, parameters, tables, charts, and print-oriented layouts. Users can connect to data sources, preview and export reports, and publish to Power BI workspaces when licensed and permitted. This is distinct from Power BI Desktop and SQL Server Report Builder. The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9N3BL69HC2MC?market=US&languages=en-US) identifies Store item **9N3BL69HC2MC**, package family `Microsoft.PowerBIReportBuilder_8wekyb3d8bbwe`, and a Windows desktop target.

## Operating system support

The reviewed Store item is a **Windows** desktop package. Microsoft's [product documentation](https://learn.microsoft.com/en-us/power-bi/paginated-reports/report-builder-power-bi) also describes a direct-download Windows installer. A browser accessing Power BI reports is not evidence of the authoring client.

## Endpoint footprint

A [Microsoft Fabric Community crash report](https://community.fabric.microsoft.com/discussions/reportserver/report-builder-no-longer-opens/4125384) records `PowerBIReportBuilder.exe` under `C:\Program Files\WindowsApps\Microsoft.PowerBIReportBuilder_15.7.1811.0_x64__8wekyb3d8bbwe\VFS\ProgramFilesX64\Power BI Report Builder\`. The package family matches the current catalog. The generated process hunt pairs the image name with a version-tolerant Store path; a direct-download installation at `C:\Program Files\Power BI Report Builder\` is contextual and not covered by this guarded selector. Confirm package full name, file version, and signature on a hit.

## Network telemetry

Report Builder may connect to Power BI workspaces, authentication endpoints, and configured data sources. Those destinations vary by tenant and report; no stable, app-exclusive host was established. Correlate network access with the guarded process, signed-in account, report definition, and approved data source. Traffic to Power BI alone does not prove the desktop client is present.

## Signing certificates

The Store record names **Microsoft Corporation** as publisher, but no installed Authenticode leaf certificate was sampled. Publisher metadata is not a signer observation. Collect the package signature and certificate chain from a known-good deployment before using a signing hunt.

## Company and iconography

[Microsoft's corporate timeline](https://news.microsoft.com/facts-about-microsoft/) dates the company to **1975** in the United States. The Power BI family uses yellow report and chart branding in the Microsoft Store and product documentation. Iconography can aid analyst orientation but cannot identify the executable without package or signature evidence.

## Analyst notes

The main operational distinction is **authoring** versus **viewing** a report. A process hit can indicate local editing of a report definition, yet it does not reveal whether a dataset was queried or a report was published. Inspect process path, workspace audit events, data-source connections, report files, and user entitlement.

## TPRM intake considerations

**Potential risk.** Report definitions can include queries, credentials or connection references, sensitive dataset names, and export rules. Publishing and subscriptions can distribute large row sets to other users or outside allowed boundaries, depending on Power BI configuration.

**Questions and evidence to request.** Identify approved workspaces and data sources, Build permissions, service-account use, credential storage, sharing and export restrictions, data residency, audit retention, report ownership, update channel, and incident response. Test whether report authors can query restricted datasets or publish subscriptions beyond their intended audience.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:28:12Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware or security article was verified as specifically assessing this Store client. Broader Power BI tenant incidents should be reviewed separately.

## Sources

- [Microsoft catalog for 9N3BL69HC2MC](https://displaycatalog.mp.microsoft.com/v7.0/products/9N3BL69HC2MC?market=US&languages=en-US) (Third-party platform; exact package family and Windows desktop scope; GET reviewed 2026-12-29 UTC)
- [Power BI Report Builder documentation](https://learn.microsoft.com/en-us/power-bi/paginated-reports/report-builder-power-bi) (First party; capabilities, publishing, and direct installer; GET reviewed 2026-12-29 UTC)
- [Fabric Community crash report](https://community.fabric.microsoft.com/discussions/reportserver/report-builder-no-longer-opens/4125384) (Third-party user observation on Microsoft forum; Store package full image and process; GET reviewed 2026-12-29 UTC)
- [Microsoft company timeline](https://news.microsoft.com/facts-about-microsoft/) (First party; founding year; GET reviewed 2026-12-29 UTC)
