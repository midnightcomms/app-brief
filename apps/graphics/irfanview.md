---
title: IrfanView
slug: irfanview
category: graphics
summary: Irfan Škiljan’s Windows image viewer and batch converter; this card tracks the 64-bit Microsoft
  Store package.
vendor: Irfan Škiljan
website: https://www.irfanview.com/
chart_aliases:
- source_type: windows
  source_id: 9PJZ3BTL5PV6
  name: IrfanView64
  identity_source: https://www.microsoft.com/en-us/p/irfanview64/9pjz3btl5pv6
  corroboration_source: https://apps.microsoft.com/detail/9pjz3btl5pv6
  scope_note: A Store installation report records i_view64.exe under 30067IrfanSkiljanIrfanVie.IrfanView64_;
    historical version 4.6.7 requires current validation.
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: 64-bit Microsoft Store IrfanView64 item 9PJZ3BTL5PV6; historical WindowsApps package path. Store item 9NL0R0JNNZM0 is a separate IrfanView listing.
  source: https://apps.microsoft.com/detail/9pjz3btl5pv6
  source_party: third-party
indicators:
  binaries:
  - value: i_view64.exe
    role: Store-installed IrfanView64 image and CLI executable
    source: https://hepokon365.hatenablog.com/entry/2024/04/06/210000
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\30067IrfanSkiljanIrfanVie.IrfanView64_
    role: Version-independent prefix of documented Store package containing i_view64.exe
    source: https://hepokon365.hatenablog.com/entry/2024/04/06/210000
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
windows_process_path_guard: true
---

# IrfanView

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=IrfanView64%20Microsoft%20Store). NVD lists IrfanView x64 CPEs for historical versions, but a distinct Store package CPE and current-version applicability were not verified for 64-bit Store item 9PJZ3BTL5PV6.

## Application brief

[IrfanView](https://www.irfanview.com/) is a compact image viewer, editor, and converter with command-line batch processing. The ranked product is the **64-bit Microsoft Store edition**, [item 9PJZ3BTL5PV6](https://apps.microsoft.com/detail/9pjz3btl5pv6). A [2026 winget issue](https://github.com/microsoft/winget-pkgs/issues/388623) lists separate Store products `IrfanView` 9NL0R0JNNZM0 and `IrfanView64` 9PJZ3BTL5PV6; the source for the endpoint footprint below links the latter. Its viewer executable can also transform files using options such as `/convert`; plugins and non-Store installer distributions have different footprints and should be inventoried separately.

## Operating system support

The reviewed Store client is **Windows 64-bit**. The vendor offers other Windows installers; no macOS or Linux native build is asserted for this package.

## Endpoint footprint

A [third-party operational write-up](https://hepokon365.hatenablog.com/entry/2024/04/06/210000) explicitly says it installed IrfanView64 from Microsoft Store and invoked `C:\Program Files\WindowsApps\30067IrfanSkiljanIrfanVie.IrfanView64_4.6.7.0_x64__psgec73n2n7ne\i_view64.exe`. The page also identifies `i_view64.exe` as the GUI and CLI binary. Use the version-independent package prefix with that process, then verify installed package family and signature. The observed version is historical; plugins may load under the same process and create additional file parsing exposure.

## Network telemetry

Core image viewing and local conversion can run offline. Optional update checks or externally opened links do not yield a stable network destination unique to this Store image. DNS to `irfanview.com` is browser or update context only and is not used as an installation detector.

## Signing certificates

The Store lists an IrfanView publisher identity, but the reviewed path report does not expose an Authenticode leaf subject, certificate serial, or fingerprint. Verify the installed `i_view64.exe` signature and MSIX package publisher before trust decisions.

## Company and iconography

IrfanView is an individual-developed product by **Irfan Škiljan**, first released in **1996** according to the [vendor’s history](https://www.irfanview.com/history_old.htm) (First party). The developer is Bosnia-born and based in Austria according to [third-party biographical material](https://en.wikipedia.org/wiki/IrfanView); treat **Austria** as development base rather than a corporate incorporation claim. The official IrfanView site and Store listing show the recognizable red animal image icon; it is not a signature.

## Analyst notes

An image-processing process can open untrusted media and plugin formats. Pair `i_view64.exe` with the Store package prefix to avoid confusing it with portable, MSI, or renamed copies. Review plugin versions separately; NVD x64 IrfanView CPE entries do not prove a Store build is affected.

## TPRM intake considerations

**Potential risk.** Users may process confidential images, scanned documents, and metadata. File parsing and optional plugins expand attack surface for untrusted content, while CLI batch conversion can touch large directories.

**Questions and evidence to request.** Confirm commercial licensing, Store update policy, plugin inventory and provenance, supported file formats, handling of image metadata, file access scope, vulnerability notification and patch cadence, offline operation, signer evidence, and removal of caches or temporary converted files.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No verified IrfanView-specific malware or vulnerability research story in the six-month window was tied to this Store package. Older ZDI IrfanView and plugin advisories exist, but their publication dates precede the window and their version scope requires separate review.

## Sources

- [IrfanView official site](https://www.irfanview.com/) (First party)
- [IrfanView release history](https://www.irfanview.com/history_old.htm) (First party)
- [IrfanView64 Store item](https://apps.microsoft.com/detail/9pjz3btl5pv6) (Third party; exact 64-bit identity)
- [Store installation and exact i_view64.exe path](https://hepokon365.hatenablog.com/entry/2024/04/06/210000) (Third party)
- [winget issue distinguishing both Store IDs](https://github.com/microsoft/winget-pkgs/issues/388623) (Third party; identity distinction)
- [NVD IrfanView x64 product family example](https://nvd.nist.gov/vuln/detail/CVE-2024-11514) (Third party; historical family scope)
