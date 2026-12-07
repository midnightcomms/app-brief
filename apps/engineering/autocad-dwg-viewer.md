---
title: AutoCAD DWG Viewer & Editor
slug: autocad-dwg-viewer
category: engineering
summary: Windows Store DWG viewing and editing client tied to Autodesk cloud workflows.
vendor: Autodesk
website: https://www.autodesk.com/products/autocad-web/overview
updated: '2026-12-07'
updated_utc: '2026-12-07T04:02:07Z'
supported_os:
- name: Windows
  scope: Microsoft Store product 9WZDNCRFJCTK; other distributions or client variants require separate
    evidence.
  source: https://www.microsoft.com/en-us/p/autocad-dwg-viewer-editor/9wzdncrfjctk
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: AutoCAD360.exe
    role: Product-scoped Windows Store executable
    source: https://processchecker.com/file/AutoCad360.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\89006A2E.AutoCAD360_
    role: Versioned Windows Store package root; verify family suffix
    source: https://processchecker.com/file/AutoCad360.exe.html
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
chart_aliases:
- source_type: windows
  source_id: 9WZDNCRFJCTK
  name: AutoCAD - DWG Viewer & Editor
  identity_source: https://www.microsoft.com/en-us/p/autocad-dwg-viewer-editor/9wzdncrfjctk
  corroboration_source: https://www.autodesk.com/products/autocad-web/overview
  scope_note: The chart listing uses AutoCAD - DWG Viewer & Editor; this brief uses AutoCAD DWG Viewer
    & Editor for the same exact Store product ID. Endpoint indicators below are scoped to this package.
---

# AutoCAD DWG Viewer & Editor

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AutoCAD+DWG+Viewer+%26+Editor). No CPE was verified for this exact Windows Store package; broader vendor or product records require affected-build matching.

## Application brief

AutoCAD DWG Viewer & Editor is Autodesk’s Windows Store app for viewing and editing DWG drawings. Autodesk distinguishes this locally installed Store app from the browser-only AutoCAD web app, and says drawings must be uploaded into the app workflow. The package 89006A2E.AutoCAD360 is distinct from full AutoCAD desktop. [Store identity](https://www.microsoft.com/en-us/p/autocad-dwg-viewer-editor/9wzdncrfjctk) (third-party distributor metadata).

## Endpoint footprint

A third-party process inventory records AutoCAD360.exe in 89006A2E.AutoCAD360_8.14.0.0_x64__tf1gferkr813w\app\, plus older layouts. The subfolder changed, so the detection guards on the package root and verifies the family suffix. [Endpoint source](https://processchecker.com/file/AutoCad360.exe.html). Hunt for the exact executable only with path prefix C:\Program Files\WindowsApps\89006A2E.AutoCAD360_; validate full package family, signer, and installed version before attributing an event.

## Operating system support

The reviewed identity is the Windows Store product [9WZDNCRFJCTK](https://www.microsoft.com/en-us/p/autocad-dwg-viewer-editor/9wzdncrfjctk). This card does not infer a macOS or Linux native client from the same service or brand.

## Network telemetry

Drawing upload, account sign-in, cloud storage, and collaboration can use Autodesk services. No Store-only hostname was verified. Attribute transfers using the guarded process and Autodesk account logs.

## Signing certificates

The Store publisher and package identity are known, but no current executable leaf certificate fingerprint or independently verified signer subject was established. Verify the installed AppX and PE signature before a signer policy.

## Company and iconography

Autodesk was founded in 1982 in the United States and is headquartered in San Francisco. The AutoCAD red A wordmark and Store icon are business references. [Product or company source](https://help.autodesk.com/view/ACADWEB/ENU/?caas=caas%2Fsfdcarticles%2Fsfdcarticles%2FAutoCAD-on-the-web-not-listed-in-Windows-Apps-and-Features-settings.html) (first party).

## Analyst notes

Installation, launch, account sign-in, and content use are separate observations. The guarded package executable supports the narrower endpoint-presence claim. Confirm registration, version, file signature, user context, and service logs before drawing behavioral conclusions.

## TPRM intake considerations

**Potential risk.** DWG files may contain confidential engineering designs or infrastructure plans. Autodesk’s upload requirement makes cloud region, project sharing, and retention material questions.

**Questions and evidence to request.** Document data classification, cloud workspace and region, upload and sharing controls, collaborators, SSO and MFA, audit export, licensing, and signature validation.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:45:31Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month article was verified as specifically assessing this exact Windows Store package. Broader vendor, platform, and similarly named product stories need component and version matching before inclusion.

## Sources

- [Store listing](https://www.microsoft.com/en-us/p/autocad-dwg-viewer-editor/9wzdncrfjctk) (Third party)
- [Microsoft package metadata](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRFJCTK?market=US&languages=en-US) (Third party)
- [Executable evidence](https://processchecker.com/file/AutoCad360.exe.html) (Third party)
- [Product or company source](https://help.autodesk.com/view/ACADWEB/ENU/?caas=caas%2Fsfdcarticles%2Fsfdcarticles%2FAutoCAD-on-the-web-not-listed-in-Windows-Apps-and-Features-settings.html) (First party)
- [NVD CPE lookup](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AutoCAD+DWG+Viewer+%26+Editor) (Third party)
