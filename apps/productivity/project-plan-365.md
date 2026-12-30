---
title: Project Plan 365
slug: project-plan-365
category: productivity
summary: Project scheduling and collaboration application for creating, editing, viewing, and sharing Microsoft Project MPP plans.
vendor: Housatonic Software Inc.
website: https://www.projectplan365.com/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:57:06Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store item 9WZDNCRDFC3M is a Windows.Desktop package. A third-party installed-file observation covers Store package version 21.42.1126.0; newer versions require recheck.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRDFC3M?market=US&languages=en-US
  source_party: third-party
- name: macOS
  scope: Vendor offers a separate Mac application; this brief's process and path selector is scoped to the Windows Store package.
  source: https://www.projectplan365.com/about/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: ProjectPlan.exe
    role: Main Project Plan 365 Windows executable, corroborated by vendor command-line documentation and an installed Store-package observation
    source: https://www.processchecker.com/file/ProjectPlan.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\05980FDA.ProjectPlan365_
    role: Version-independent Microsoft Store package prefix observed with ProjectPlan.exe in version 21.42.1126.0; verify current installed build
    source: https://www.processchecker.com/file/ProjectPlan.exe.html
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Project Plan 365

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Project%20Plan%20365). Live NVD keyword search returned no exact Housatonic Project Plan 365 CPE on 2026-12-29.

## Application brief

[Project Plan 365](https://www.projectplan365.com/) is Housatonic's project scheduling and collaboration application. It opens and edits Microsoft Project `.mpp` schedules and exposes Gantt Chart, Task Sheet, resource, calendar, and other planning views. The [Store listing](https://www.microsoft.com/en-us/p/project-plan-365/9wzdncrdfc3m) describes a free viewer mode and subscription functions for saving, advanced planning, and collaboration. The vendor's [About page](https://www.projectplan365.com/about/) describes subscription offerings, real-time collaboration, and personal or shared cloud storage. These functions can put project timelines, costs, resources, and partner information in scope.

The exact chart item is Microsoft Store product `9WZDNCRDFC3M`, published by **HOUSATONIC SOFTWARE INC.** Its [catalog package family](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRDFC3M?market=US&languages=en-US) is `05980FDA.ProjectPlan365_nmsmjdffts02y`, so it should not be matched to another app that happens to handle `.mpp` files.

## Operating system support

The vendor offers Project Plan 365 for **Windows** and **macOS**, plus web and mobile access, according to its [company About page](https://www.projectplan365.com/about/). The ranked item and endpoint detection here are specifically for the Windows Store package. The Mac product can have a different executable, bundle ID, and path; this card does not assert those indicators. Browser or mobile use is not evidence of a Windows or Mac installation.

## Endpoint footprint

Housatonic's [Windows command-line instructions](https://www.projectplan365.com/articles/export-to-csv) name `ProjectPlan.exe`. A separate [third-party installed-file report](https://www.processchecker.com/file/ProjectPlan.exe.html) observes `C:\Program Files\WindowsApps\05980FDA.ProjectPlan365_21.42.1126.0_x86__nmsmjdffts02y\ProjectPlan.exe`, and the live Microsoft catalog confirms that Store package family. The generated selector guards `ProjectPlan.exe` with the version-independent `C:\Program Files\WindowsApps\05980FDA.ProjectPlan365_` prefix. The report is historical; obtain the exact current version and package signature from the endpoint before attributing a hit.

The same vendor also distributes a conventional installer under a Housatonic program directory, as its [Windows help](https://www.projectplan365.com/articles/print-for-windows/) illustrates. Its `ProjectPlan.exe` basename is not sufficient to distinguish that channel from the ranked Store item. `.mpp` files, schedule exports, and cache files can help reconstruct use but should not be treated as installation proof without the guarded process or package receipt.

The macOS product is a separate application. No current Mac executable or bundle path was established in this review, so these Windows paths do not establish Mac presence.

## Network telemetry

The [vendor's product information](https://www.projectplan365.com/about/) documents personal and shared cloud storage and real-time collaboration, while the [Store listing](https://www.microsoft.com/en-us/p/project-plan-365/9wzdncrdfc3m) references Dropbox, OneDrive, Google Drive, Box, and SharePoint Online. Destinations depend on the user's selected account and storage provider; no verified app-exclusive hostname is included in this card. Correlate the guarded process with proxy uploads, authenticated cloud accounts, and `.mpp` file activity before attributing external project-data transfer.

## Signing certificates

The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRDFC3M?market=US&languages=en-US) lists package publisher DN `CN=9DAF8F87-8D52-4493-B694-E0788217F093` and display publisher **HOUSATONIC SOFTWARE INC.** This Store identity field is not a sampled signing certificate. No current leaf signer subject, serial number, or certificate fingerprint was verified for `ProjectPlan.exe`; inspect the installed package before using signer-based detection.

## Company and iconography

The [vendor About page](https://www.projectplan365.com/about/) says Housatonic has operated since **2001**. Its [software EULA](https://www.projectplan365.com/articles/eulapp365/) identifies Housatonic Software as a **Massachusetts corporation**, establishing the United States as its country of incorporation. The Store's publisher spelling and package identity provide stronger catalog identity than an unverified icon. The Project Plan 365 listing and vendor site carry product artwork, but artwork can be copied and is not an endpoint authentication indicator.

## Analyst notes

The guarded executable is a presence lead for the Windows Store build, not proof that a user opened or exported any particular plan. Check the installed version, MSIX family, user, parent process, `.mpp` file-open events, export destinations, cloud account, and plan permissions. The vendor's direct installer and Mac app are separate channel scopes. The Store path observation covers an older x86 release, so verify the current path on representative managed devices.

## TPRM intake considerations

**Potential risk.** Project plans can expose budgets, staffing, milestones, customer names, and confidential business strategy. Shared plans, exports, and linked cloud storage create access and retention questions even when the application is used only as a viewer.

**Questions and evidence to request.** Identify the subscription tier, allowed users and guests, SSO/MFA and role controls, where plan files and revisions are stored, which external storage providers are enabled, export and sharing controls, audit records, encryption and retention terms, data residency, vendor subprocessors, incident notification, and account/file offboarding. Confirm separate patch and deployment ownership for Store and direct-installer channels.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:56:36Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No dated threat-intelligence, malware, or security research story from the past six months was verified for this exact Project Plan 365 application. Microsoft Project and unrelated project-planning software are separate scopes.

## Sources

- [Microsoft Store catalog item 9WZDNCRDFC3M](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRDFC3M?market=US&languages=en-US) (Third party; exact Store name, publisher, Windows package family; reviewed 2026-12-29 UTC)
- [Vendor Project Plan 365 About page](https://www.projectplan365.com/about/) (First party; functions, supported platforms, company history; reviewed 2026-12-29 UTC)
- [Vendor Windows command-line documentation](https://www.projectplan365.com/articles/export-to-csv) (First party; Windows executable name and export operation; reviewed 2026-12-29 UTC)
- [Observed ProjectPlan.exe Store package path](https://www.processchecker.com/file/ProjectPlan.exe.html) (Third party; exact historical WindowsApps installed image; reviewed 2026-12-29 UTC)
- [Vendor EULA](https://www.projectplan365.com/articles/eulapp365/) (First party; company incorporation; reviewed 2026-12-29 UTC)
