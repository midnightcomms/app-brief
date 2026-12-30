---
title: IrfanView
slug: irfanview
category: graphics
summary: Irfan Škiljan’s Windows image viewer and batch converter, including distinct 32-bit and 64-bit Store listings.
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
updated: '2026-12-30'
updated_utc: '2026-12-30T00:06:00Z'
supported_os:
- name: Windows
  scope: IrfanView64 Store item 9PJZ3BTL5PV6 has a historical WindowsApps image observation; distinct IrfanView item 9NL0R0JNNZM0 is corroborated by conventional 32-bit endpoint evidence, while its Store image remains unmeasured.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9NL0R0JNNZM0?market=US&languages=en-US
  source_party: third-party
indicators:
  binaries:
  - value: i_view64.exe
    role: Store-installed IrfanView64 image and CLI executable
    source: https://hepokon365.hatenablog.com/entry/2024/04/06/210000
    source_party: third-party
  - value: i_view32.exe
    role: Conventional 32-bit IrfanView image; the distinct Store item has not had its image independently measured.
    source: https://strontic.github.io/xcyclopedia/library/i_view32.exe-EA39FDA0014FC6DD21CC55AEEE92ECCD.html
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\30067IrfanSkiljanIrfanVie.IrfanView64_
    role: Version-independent prefix of documented Store package containing i_view64.exe
    source: https://hepokon365.hatenablog.com/entry/2024/04/06/210000
    source_party: third-party
  - value: C:\Program Files (x86)\IrfanView\i_view32.exe
    role: Observed conventional 32-bit installation image, not the IrfanView Store package path.
    source: https://strontic.github.io/xcyclopedia/library/i_view32.exe-EA39FDA0014FC6DD21CC55AEEE92ECCD.html
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
windows_process_path_guard: true
---

# IrfanView

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=IrfanView). NVD lists historical IrfanView product CPEs, but neither reviewed Store package has a verified current-version mapping; do not apply a historical CPE to either Store item by display name alone.
## Application brief

[IrfanView](https://www.irfanview.com/) is a compact image viewer, editor, and converter with command-line batch processing. Microsoft lists separate Store products: [IrfanView item 9NL0R0JNNZM0](https://www.microsoft.com/en-us/p/irfanview/9nl0r0jnnzm0), package family `30067IrfanSkiljanIrfanVie.IrfanView_psgec73n2n7ne`, and [IrfanView64 item 9PJZ3BTL5PV6](https://apps.microsoft.com/detail/9pjz3btl5pv6). The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NL0R0JNNZM0?market=US&languages=en-US) and a [winget issue](https://github.com/microsoft/winget-pkgs/issues/388623) distinguish those two identities. This single application card covers both listed editions while preserving package and process scope. Its viewer can batch transform files; plugins and installer distributions have distinct footprints.

## Operating system support

Both reviewed Store listings target **Windows**. The IrfanView64 listing is the 64-bit edition; the separate IrfanView listing shares the vendor's 32-bit and 64-bit branding, so inspect package architecture on a host instead of inferring it from the title. The vendor offers conventional Windows installers. No native macOS or Linux build is asserted for these packages.

## Endpoint footprint

A [third-party operational write-up](https://hepokon365.hatenablog.com/entry/2024/04/06/210000) explicitly says it installed IrfanView64 from Microsoft Store and invoked `C:\Program Files\WindowsApps\30067IrfanSkiljanIrfanVie.IrfanView64_4.6.7.0_x64__psgec73n2n7ne\i_view64.exe`. The page also identifies `i_view64.exe` as the GUI and CLI binary. Use the version-independent package prefix with that process, then verify installed package family and signature. The observed version is historical; plugins may load under the same process and create additional file parsing exposure.

For the **separate IrfanView Store item**, the [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NL0R0JNNZM0?market=US&languages=en-US) establishes its own package family but does not supply a sampled executable image. A [third-party 32-bit process observation](https://strontic.github.io/xcyclopedia/library/i_view32.exe-EA39FDA0014FC6DD21CC55AEEE92ECCD.html) records `i_view32.exe` at `C:\Program Files (x86)\IrfanView\i_view32.exe` for a **conventional install**. The active selector adds that image and guarded path as a same-product Windows footprint, not as a claim about the Store package path. Verify package receipt, architecture, version, image, and signature before Store-specific attribution.

## Network telemetry

Core image viewing and local conversion can run offline. Optional update checks or externally opened links do not yield a stable network destination unique to this Store image. DNS to `irfanview.com` is browser or update context only and is not used as an installation detector.

## Signing certificates

Both Store listings identify Irfan Škiljan as publisher, but neither reviewed image observation exposes a current Authenticode leaf subject, certificate serial, or fingerprint. Verify installed `i_view32.exe` or `i_view64.exe` signatures and the exact MSIX package publisher before trust decisions.

## Company and iconography

IrfanView is an individual-developed product by **Irfan Škiljan**, first released in **1996** according to the [vendor’s history](https://www.irfanview.com/history_old.htm) (First party). The developer is Bosnia-born and based in Austria according to [third-party biographical material](https://en.wikipedia.org/wiki/IrfanView); treat **Austria** as development base rather than a corporate incorporation claim. The official IrfanView site and Store listing show the recognizable red animal image icon; it is not a signature.

## Analyst notes

An image-processing process can open untrusted media and plugin formats. Pair each image with its documented path, then confirm the package family to distinguish Store, portable, and conventional installations. Review plugin versions separately; historical NVD IrfanView CPE entries do not prove that either Store build is affected.

## TPRM intake considerations

**Potential risk.** Users may process confidential images, scanned documents, and metadata. File parsing and optional plugins expand attack surface for untrusted content, while CLI batch conversion can touch large directories.

**Questions and evidence to request.** Confirm commercial licensing, Store update policy, plugin inventory and provenance, supported file formats, handling of image metadata, file access scope, vulnerability notification and patch cadence, offline operation, signer evidence, and removal of caches or temporary converted files.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-30 through 2026-12-30 UTC; checked 2026-12-30T00:09:00Z. This is not a claim of zero vulnerabilities.
## Threat intelligence and security research

No verified IrfanView-specific malware or vulnerability research story in the six-month window was tied to this Store package. Older ZDI IrfanView and plugin advisories exist, but their publication dates precede the window and their version scope requires separate review.

## Sources

- [IrfanView official site](https://www.irfanview.com/) (First party)
- [IrfanView release history](https://www.irfanview.com/history_old.htm) (First party)
- [IrfanView64 Store item](https://apps.microsoft.com/detail/9pjz3btl5pv6) (Third party; exact 64-bit identity)
- [IrfanView Store catalog item](https://displaycatalog.mp.microsoft.com/v7.0/products/9NL0R0JNNZM0?market=US&languages=en-US) (Third-party platform; distinct package family, title, publisher, Windows target; GET reviewed 2026-12-30 UTC)
- [Vendor IrfanView FAQ](https://www.irfanview.com/faq.htm) (First party; 32-bit and 64-bit editions and Store app distinction; GET reviewed 2026-12-30 UTC)
- [32-bit process observation](https://strontic.github.io/xcyclopedia/library/i_view32.exe-EA39FDA0014FC6DD21CC55AEEE92ECCD.html) (Third party; historical conventional-install i_view32.exe full path; GET reviewed 2026-12-30 UTC)
- [Store installation and exact i_view64.exe path](https://hepokon365.hatenablog.com/entry/2024/04/06/210000) (Third party)
- [winget issue distinguishing both Store IDs](https://github.com/microsoft/winget-pkgs/issues/388623) (Third party; identity distinction)
- [NVD IrfanView x64 product family example](https://nvd.nist.gov/vuln/detail/CVE-2024-11514) (Third party; historical family scope)
