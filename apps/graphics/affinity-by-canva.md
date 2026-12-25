---
title: Affinity by Canva
slug: affinity-by-canva
category: graphics
summary: Unified desktop vector, pixel, and page-layout editor from Canva.
vendor: Canva Pty Ltd
website: https://www.affinity.studio/
chart_aliases:
- source_type: windows
  source_id: 9NW9CX6H2JGL
  name: Affinity by Canva
  identity_source: https://www.microsoft.com/en-us/p/affinity-by-canva/9nw9cx6h2jgl
  corroboration_source: https://techdows.com/download-affinity-designer-for-pc-windows-11-10-mac.html
  scope_note: Exact Store product is unified Affinity 3.x by Canva. An observed Canva.Affinity_ WindowsApps
    path contains App/Affinity.exe. Legacy Serif Affinity Photo/Designer/Publisher 2 are excluded.
updated: '2026-12-25'
updated_utc: '2026-12-25T16:40:36Z'
supported_os:
- name: Windows
  scope: Unified Affinity by Canva 3.x, Microsoft Store and separate publisher EXE/MSIX download channels;
    path below is for Store/MSIX.
  source: https://www.canva.com/help/install-affinity/
  source_party: first-party
- name: macOS
  scope: Publisher macOS desktop distribution of unified Affinity 3.x; package-specific Mac process/path
    not established here.
  source: https://www.canva.com/help/install-affinity/
  source_party: first-party
indicators:
  binaries:
  - value: Affinity.exe
    role: Main unified Affinity 3.x executable observed inside Canva.Affinity_ Store/MSIX package.
    source: https://www.reddit.com/r/Affinity/comments/1p71xpv/where_does_the_new_affinity_gets_installed/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Canva.Affinity_
    role: Version-independent prefix of the unified Affinity by Canva Store/MSIX package.
    source: https://www.reddit.com/r/Affinity/comments/1p71xpv/where_does_the_new_affinity_gets_installed/
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research:
- title: 'CVE-2026-81546: Crafted Affinity document stack overflow'
  url: https://radar.cloudflare.com/zero-wire/cves/CVE-2026-81546
  published_utc: '2026-09-17'
  scope_note: Third-party display of Canva CNA disclosure for the unified Affinity by Canva app before
    3.3.0; user-opened crafted document can lead to code execution.
- title: Canva Affinity 3.3.1 security fixes for document parsing and macOS QuickLook
  url: https://www.reddit.com/r/Affinity/comments/1x0zdoo/improvements_and_fixes_october_2026_4940/
  published_utc: '2026-10-09'
  scope_note: Community release summary links the Canva Trust disclosures; seven Canva CNA CVEs in the
    six-month window are itemized in the CVE table. Verify current build and platform.
---

# Affinity by Canva

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Canva%20Affinity). Canva CNA records use canva:affinity for the unified 3.x product, but an exact NVD CPE Dictionary match for that edition was not independently verified; exclude legacy Serif Affinity Photo/Designer/Publisher CPEs.

## Application brief

[Affinity by Canva](https://www.affinity.studio/) unifies vector graphics, pixel/image editing, and page layout in one desktop application with a shared Affinity document format. A Canva account activates the free core features; Canva plans can add AI features. [Canva's installation guide](https://www.canva.com/help/install-affinity/) distinguishes publisher downloads and the Microsoft Store distribution. This card tracks the unified **3.x** product, especially Store ID **9NW9CX6H2JGL**, not Serif's separate Affinity Photo 2, Designer 2, or Publisher 2 apps.

## Endpoint footprint

A [user-observed install path](https://www.reddit.com/r/Affinity/comments/1p71xpv/where_does_the_new_affinity_gets_installed/) is `C:\Program Files\WindowsApps\Canva.Affinity_3.0.1.3808_x64__8a0j1tnjnt4a4\App\Affinity.exe`. An [independent DxO integration thread](https://forum.dxo.com/t/how-to-set-up-photolab-and-pureraw-to-export-to-affinity-v3-in-windows/56016) confirms `Affinity.exe` inside the WindowsApps package and notes that its versioned directory changes after updates. The hunt therefore requires both `Affinity.exe` and `Canva.Affinity_` path prefix. `aflaunch.exe` is discussed as a later launcher in the DxO thread, but its current package placement was not verified and it is excluded from detection. The macOS product is supported; its process and executable path remain a research gap.

## Operating system support

**Windows** and **macOS** are documented by [Canva](https://www.canva.com/help/install-affinity/). Windows Store/MSIX path evidence applies only to Windows. The reviewed sources did not establish a Linux edition or a Mac process/path suitable for detection.

## Network telemetry

The app requires a Canva account for first-time activation and can integrate with Canva services, but the reviewed evidence did not establish fixed hostnames unique to Affinity 3.x. `canva.com` traffic alone would be shared with the web editor and other Canva apps, so no domain-only presence indicator is generated. Correlate observed connections to the guarded `Canva.Affinity_` process and user sign-in workflow.

## Signing certificates

The [Store listing](https://apps.microsoft.com/detail/9nw9cx6h2jgl) and [Canva installation guide](https://www.canva.com/help/install-affinity/) identify **Canva** as publisher. Neither source provides a validated leaf certificate subject, serial, or fingerprint for this Store `Affinity.exe` version. Verify the installed MSIX and executable signature before signer-based controls.

## Company and iconography

[Canva's own timeline](https://www.canva.com/newsroom/news/canva-10-year-timeline/) dates the company to **2013**; its [launch announcement](https://www.canva.com/newsroom/news/canva-makes-graphic-design-amazingly-simple-everyone/) identifies **Sydney, Australia** as the origin. Canva acquired Serif and released the unified Affinity by Canva later; the corporate founding date is not the Affinity product launch date. The [Affinity product page](https://www.affinity.studio/) is the current icon and visual-identity reference.

## Analyst notes

Several 2026 Canva CVEs describe crafted document parsing and two macOS QuickLook preview paths. Check whether the installed Affinity build is before **3.3.0** or **3.3.1** as specified in each CVE. Do not attribute those CVEs to the separate Canva Desktop app or to unrelated Affinity 2 packages without edition and version confirmation. A filename-only `Affinity.exe` search would be too broad for this Store product.

## TPRM intake considerations

**Potential risk.** The editor processes untrusted images, PDFs, and Affinity documents and may handle confidential design files and brand assets. Account activation, optional AI features, document exchange, and plug-ins or scripts change data exposure. **Intake evidence.** Request data residency and retention terms; AI training/processing controls; SSO and account lifecycle; software update and CVE remediation SLA; current binary signer; supported file-format hardening; scripting policy; subprocessor list; incident notice; and deletion/export process. Include opening externally supplied design files in endpoint threat modeling.

## CVEs published in the past six months

**Verified NVD product mentions: at least 14.** These CVEs were published from 2026-06-25 through 2026-12-25 UTC and mention this product explicitly; checked 2026-12-25T16:29:28Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-133515](https://nvd.nist.gov/vuln/detail/CVE-2026-133515) | 2026-12-22 | The Affinity by Canva app before 3.3.4 did not properly validate page information when loading Affinity document files, leading to a NULL pointer dereference. A threat actor could craft an Affinity document that, when opened by a user in Affinity, could result in an application crash. | 2.5 (v3.1, LOW) |
| [CVE-2026-133514](https://nvd.nist.gov/vuln/detail/CVE-2026-133514) | 2026-12-22 | The Affinity by Canva app before 3.3.4 did not properly validate image dimensions when processing image masks in EPS files, leading to an integer overflow that produced an invalid memory copy length. A threat actor could craft an EPS file that, when opened by a user in Affinity, could result in an application crash. | 2.5 (v3.1, LOW) |
| [CVE-2026-133513](https://nvd.nist.gov/vuln/detail/CVE-2026-133513) | 2026-12-22 | The Affinity by Canva app before 3.3.4 did not correctly calculate the buffer size when decoding RLE-compressed TGA files with very large dimensions, leading to an integer overflow and subsequent heap overflow. A threat actor could craft a TGA file that, when opened by a user in Affinity, could result in heap memory corruption or an application crash. | 2.5 (v3.1, LOW) |
| [CVE-2026-133512](https://nvd.nist.gov/vuln/detail/CVE-2026-133512) | 2026-12-22 | The Affinity by Canva app before 3.3.4 did not properly initialize memory when decoding RLE-compressed image data in PSD files, leading to the use of uninitialized memory. A threat actor could craft a PSD file that, when opened by a user in Affinity, could cause leftover heap memory from the same file to be included in the rendered image. | 2.5 (v3.1, LOW) |
| [CVE-2026-133511](https://nvd.nist.gov/vuln/detail/CVE-2026-133511) | 2026-12-22 | The Affinity by Canva app before 3.3.4 did not properly validate the layer count when parsing PSD files, leading to a NULL pointer dereference. A threat actor could craft a PSD file that, when opened by a user in Affinity, could result in an application crash. | 2.5 (v3.1, LOW) |
| [CVE-2026-133510](https://nvd.nist.gov/vuln/detail/CVE-2026-133510) | 2026-12-22 | The Affinity by Canva app before 3.3.4 did not perform adequate bounds checking when decoding RLE-compressed image data in PSD files, leading to a heap-based buffer overflow. A threat actor could craft a PSD file that, when opened by a user in Affinity, could result in heap memory corruption or an application crash. | 4.7 (v3.1, MEDIUM) |
| [CVE-2026-96396](https://nvd.nist.gov/vuln/detail/CVE-2026-96396) | 2026-10-09 | Affinity by Canva for macOS before 3.3.1 can overflow a QuickLook image buffer when Finder previews a crafted Affinity document, potentially crashing the preview extension. | 4.9 (v3.1, MEDIUM) |
| [CVE-2026-96395](https://nvd.nist.gov/vuln/detail/CVE-2026-96395) | 2026-10-09 | macOS QuickLook thumbnail or preview can disclose adjacent heap data before 3.3.1. | 3.6 (v3.1, LOW) |
| [CVE-2026-96394](https://nvd.nist.gov/vuln/detail/CVE-2026-96394) | 2026-10-09 | macOS QuickLook thumbnail or preview can read beyond its image buffer before 3.3.1. | 2.9 (v3.1, LOW) |
| [CVE-2026-96393](https://nvd.nist.gov/vuln/detail/CVE-2026-96393) | 2026-10-09 | Crafted Affinity document can cause an out-of-bounds pointer dereference and application crash before 3.3.1. | 3.6 (v3.1, LOW) |
| [CVE-2026-103220](https://nvd.nist.gov/vuln/detail/CVE-2026-103220) | 2026-10-09 | Raster-image parsing in crafted Affinity documents can cause an out-of-bounds read and memory corruption before 3.3.1. | 4.5 (v3.1, MEDIUM) |
| [CVE-2026-101130](https://nvd.nist.gov/vuln/detail/CVE-2026-101130) | 2026-10-09 | String-array parsing in crafted Affinity documents can cause a heap buffer over-read before 3.3.1. | 3.6 (v3.1, LOW) |
| [CVE-2026-101094](https://nvd.nist.gov/vuln/detail/CVE-2026-101094) | 2026-10-09 | Incomplete UTF-8 sequences in crafted Affinity documents can cause a heap buffer over-read before 3.3.1. | 3.6 (v3.1, LOW) |
| [CVE-2026-81546](https://nvd.nist.gov/vuln/detail/CVE-2026-81546) | 2026-09-17 | Crafted Affinity document can trigger a stack-based buffer overflow and possible code execution before 3.3.0. | 7.7 (v3.1, HIGH) |

## Threat intelligence and security research

- [CVE-2026-81546: Crafted Affinity document stack overflow](https://radar.cloudflare.com/zero-wire/cves/CVE-2026-81546) — 17 September 2026. Canva CNA disclosure, with an affected range before 3.3.0.
- [Canva Affinity 3.3.1 security fixes for document parsing and macOS QuickLook](https://www.reddit.com/r/Affinity/comments/1x0zdoo/improvements_and_fixes_october_2026_4940/) — 9 October 2026. Community summary linking the Canva Trust disclosures; CVE rows above give exact IDs and scopes.

## Sources

- [Microsoft Store product 9NW9CX6H2JGL](https://apps.microsoft.com/detail/9nw9cx6h2jgl) (Third Party; exact Store identity)
- [Canva Affinity installation and publisher](https://www.canva.com/help/install-affinity/) (First Party)
- [Observed Canva.Affinity Store path](https://www.reddit.com/r/Affinity/comments/1p71xpv/where_does_the_new_affinity_gets_installed/) (Third Party)
- [Independent Affinity 3 executable observation](https://forum.dxo.com/t/how-to-set-up-photolab-and-pureraw-to-export-to-affinity-v3-in-windows/56016) (Third Party)
- [Canva company timeline](https://www.canva.com/newsroom/news/canva-10-year-timeline/) (First Party)
- [Canva 2013 Sydney launch](https://www.canva.com/newsroom/news/canva-makes-graphic-design-amazingly-simple-everyone/) (First Party)
- [Canva Trust and Security portal](https://trust.canva.com/) (First Party)
