---
title: Power BI Desktop
slug: power-bi-desktop
category: business-intelligence
summary: Windows report authoring application for Power Query, semantic models, and interactive Power BI reports.
vendor: Microsoft
website: https://powerbi.microsoft.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T14:58:13Z'
supported_os:
- name: Windows
  scope: Native Desktop authoring application; current Microsoft requirements specify Windows 10 or Windows Server 2016 and later. The Power BI service and mobile apps are separate products.
  source: https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-get-the-desktop
  source_party: first-party
indicators:
  binaries:
  - value: PBIDesktop.exe
    role: Main Windows authoring process, present in the direct-download package and Store installation
    source: https://github.com/microsoft/skills-for-fabric/issues/128
    source_party: third-party
  - value: msmdsrv.exe
    role: Local Analysis Services engine packaged with a reviewed direct-download build; supporting component, not unique alone
    detect: false
    source: https://addremoveprograms.com/application/power-bi-desktop/
    source_party: third-party
  - value: Microsoft.Mashup.Container.NetFX45.exe
    role: Power Query mashup container in a reviewed direct-download build; supporting component
    detect: false
    source: https://addremoveprograms.com/application/power-bi-desktop/
    source_party: third-party
  - value: SqlDumper.exe
    role: Diagnostic executable in a reviewed direct-download build; generic filename
    detect: false
    source: https://addremoveprograms.com/application/power-bi-desktop/
    source_party: third-party
  paths:
  - value: C:\Program Files\Microsoft Power BI Desktop\bin\
    role: Direct-download installation directory observed in a reviewed 2.157.1354.0 package; INSTALLLOCATION can change it
    source: https://addremoveprograms.com/application/power-bi-desktop/
    source_party: third-party
  - value: C:\Program Files\WindowsApps\Microsoft.MicrosoftPowerBIDesktop_
    role: Versioned Microsoft Store package directory prefix observed in a 2.159.1231.0 issue report
    source: https://github.com/microsoft/skills-for-fabric/issues/128
    source_party: third-party
  domains:
  - value: app.powerbi.com
    role: Shared Power BI service endpoint in Microsoft's Desktop proxy guidance; requires process and tenant correlation
    detect: false
    source: https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-troubleshooting-sign-in
    source_party: first-party
  - value: api.powerbi.com
    role: Shared Power BI API endpoint in Microsoft's Desktop proxy guidance; requires process and tenant correlation
    detect: false
    source: https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-troubleshooting-sign-in
    source_party: first-party
  certificates: []
recent_research:
- title: Phishing Campaign Abuses Microsoft Power BI to Deploy Rogue RMMs
  url: https://www.huntress.com/blog/screenconnect-power-bi
  published_utc: '2026-10-07'
  scope_note: Huntress describes attacker-controlled content on public Power BI service pages leading to rogue ScreenConnect downloads; it does not establish compromise of Power BI Desktop or its installer.
---

# Power BI Desktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Power%20BI%20Desktop). No Desktop-specific CPE was verified. Do not apply mobile Power BI, Power BI service, or Power BI Report Server CPEs to this Windows application.

## Application brief

[Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-getting-started) is Microsoft's local Windows authoring tool for connecting to files, databases, and web services; transforming source data in Power Query; defining data models and measures; and building interactive reports. Authors can save `.pbix` or project files locally and publish reports or semantic models to the Power BI service. Local Analysis Services and mashup processes may run under the main application; their names alone do not prove which report, connector, or tenant was used. The Store and direct-download packages are two supported install channels, while the Report Server-optimized Desktop edition is a separate installation.

## Endpoint footprint

The [Microsoft Store install issue](https://github.com/microsoft/skills-for-fabric/issues/128) (Third party, user-submitted in a Microsoft repository) observed `PBIDesktop.exe` below `C:\Program Files\WindowsApps\Microsoft.MicrosoftPowerBIDesktop_<version>_x64__8wekyb3d8bbwe\bin\`. The [direct-download package inventory](https://addremoveprograms.com/application/power-bi-desktop/) (Third party) observed `PBIDesktop.exe`, `msmdsrv.exe`, `Microsoft.Mashup.Container.NetFX45.exe`, and `SqlDumper.exe` below `%ProgramFiles%\Microsoft Power BI Desktop\bin`. Only the main executable is used as a standalone process presence lead; the others are supporting components and need parent-process and path correlation. Microsoft's [installer documentation](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-get-the-desktop) permits an `INSTALLLOCATION` override, so a different direct-download path is possible. Confirm package family, version, hash, and signature on the endpoint.

## Operating system support

Microsoft describes Desktop as a [Windows application](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-getting-started). Its [current install requirements](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-get-the-desktop) specify Windows 10 or Windows Server 2016 or later, a 64-bit processor, .NET, and WebView2; the 32-bit Desktop release is no longer supported. A Mac or Linux user can access browser-based Power BI features, but that does not establish a native Power BI Desktop executable on those operating systems.

## Network telemetry

Microsoft's [Desktop proxy troubleshooting guide](https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-troubleshooting-sign-in) (First party) lists `app.powerbi.com`, `api.powerbi.com`, and `*.analysis.windows.net` for the commercial service, with separate government-cloud equivalents. These are shared service endpoints and are therefore listed for context without standalone hostname detectors. Data-source connectors can reach tenant-selected databases, APIs, and sites; WebView2 or authentication child processes may own some requests. Investigate outbound traffic with `PBIDesktop.exe`, child process, URL, user, tenant, and connector context before calling it Desktop activity. A browser visit to a Power BI dashboard is not evidence that Desktop is installed.

## Signing certificates

The [reviewed installer inventory](https://addremoveprograms.com/application/power-bi-desktop/) (Third party) reports the 2.157.1354.0 **direct-download installer** signed by **Microsoft Corporation** on 2026-08-31, with a certificate valid through 2027-04-15. That observation does not prove the signer of every installed `PBIDesktop.exe` or Microsoft Store package. No product-specific certificate fingerprint was verified for those installed files, so no certificate fingerprint search is published. Collect Authenticode subject, thumbprint, chain, and file hash from the installed package before adding a signature rule.

## Company and iconography

[Microsoft's company facts](https://news.microsoft.com/facts-about-microsoft/) (First party) state that the company was founded in 1975 and moved from Albuquerque, New Mexico in 1979, establishing a US origin. Microsoft Corporation is the Store publisher displayed for product `9NTXR16HNW1T`; enterprise procurement should confirm the regional contracting entity and any reseller. The [official product page](https://powerbi.microsoft.com/) and [Microsoft Store listing](https://www.microsoft.com/en-us/p/power-bi-desktop/9ntxr16hnw1t) are the references for current yellow Power BI bar-chart iconography and branding. The icon is referenced, not copied into this repository.

## Analyst notes

An installed authoring tool can connect to sensitive datasets without publishing anything. Review recent `.pbix` or `.pbip` files, connector credentials, gateway and tenant settings, local cache, external tools, and publish events to assess use. The Huntress phishing campaign used public Power BI **service** pages to entice downloads; its indicators belong to web and ScreenConnect investigations, not to a `PBIDesktop.exe` presence search. The reviewed third-party inventory incorrectly ties a mobile Power BI CVE to this Desktop build, illustrating why product and platform scope must be checked against the CVE record.

## TPRM intake considerations

**Potential risk.** Desktop can import, transform, cache, and export regulated or proprietary data and publish it to workspaces subject to tenant controls. Custom connectors, web queries, external tools, and report files expand the data and code trust boundary. The supported servicing model is monthly, and Microsoft [supports only the latest Desktop release](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-get-the-desktop).

**Questions and evidence to request.**

- Identify the business owner, report authors, data classifications, approved connectors and external tools, destination tenants, workspaces, and sharing permissions.
- Document where source credentials, local report files, caches, exports, diagnostic traces, and gateway configurations reside; define retention, deletion, and offboarding controls.
- Confirm whether Store or direct-download deployment is approved, who can update it, the installed build and signer, and how monthly patches and unsupported builds are handled.
- Review tenant audit logs, DLP, sensitivity labels, row-level security, external sharing, public publish permissions, privacy terms, incident contacts, and the contracting entity.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Phishing Campaign Abuses Microsoft Power BI to Deploy Rogue RMMs](https://www.huntress.com/blog/screenconnect-power-bi) — Huntress, reported 2026-10-07 (Third party). Public Power BI service content served as a phishing lure before rogue ScreenConnect installation. The report does **not** identify Power BI Desktop as a compromised binary or vulnerable component.

## Sources

- [Power BI Desktop installation and support](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-get-the-desktop) (First party)
- [Power BI Desktop overview](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-getting-started) (First party)
- [Desktop proxy and service endpoints](https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-troubleshooting-sign-in) (First party)
- [Microsoft Store product listing](https://www.microsoft.com/en-us/p/power-bi-desktop/9ntxr16hnw1t) (First party)
- [Microsoft company facts](https://news.microsoft.com/facts-about-microsoft/) (First party)
- [Microsoft Store executable path report](https://github.com/microsoft/skills-for-fabric/issues/128) (Third party, user-submitted)
- [Direct-download package inventory and installer signer](https://addremoveprograms.com/application/power-bi-desktop/) (Third party)
- [Huntress Power BI service phishing research](https://www.huntress.com/blog/screenconnect-power-bi) (Third party)
- [CVE-2026-26133 platform scope](https://www.cve.org/CVERecord?id=CVE-2026-26133) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Power%20BI%20Desktop) (Third party)
