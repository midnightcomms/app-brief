---
title: Blender
slug: blender
category: graphics
summary: Open-source 3D creation suite for modeling, animation, rendering, compositing, and video work.
vendor: Blender Foundation
website: https://www.blender.org/
updated: '2026-12-22'
updated_utc: '2026-12-22T22:23:02Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store desktop package ID 9PP3C07GTVRH, family BlenderFoundation.Blender_ppwjx1n5r4v9t; vendor installer, ZIP, and Steam builds are separate installation channels.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9PP3C07GTVRH?market=US&languages=en-US
  source_party: third-party
- name: macOS
  scope: Official vendor desktop download; no macOS executable or package path is asserted by this Store-focused card.
  source: https://www.blender.org/download/
  source_party: first-party
- name: Linux
  scope: Official vendor desktop download; distro, Flatpak, and archive layouts require separate evidence.
  source: https://www.blender.org/download/
  source_party: first-party
indicators:
  binaries:
  - value: blender.exe
    role: Main Blender process in the Windows Store package; guard against the versioned package directory to distinguish other distribution channels
    source: https://developer.blender.org/docs/handbook/bug_reports/making_good_bug_reports/windows_information/
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\BlenderFoundation.Blender_*__ppwjx1n5r4v9t\Blender\blender.exe
    role: Version- and architecture-tolerant Store image pattern derived from the exact catalog package family and observed 5.1.2 image; the wildcard is one WindowsApps package segment
    source: https://github.com/BlenderKit/Blendkit/issues/2148
    source_party: third-party
  - value: C:\Program Files\WindowsApps\BlenderFoundation.Blender_5.1.2.0_x64__ppwjx1n5r4v9t\Blender\blender.exe
    role: Full 5.1.2 x64 Store image observed in BlenderKit troubleshooting logs; version- and architecture-specific context, not a durable selector
    source: https://github.com/BlenderKit/Blendkit/issues/2148
    source_party: third-party
    detect: false
  - value: C:\Users\<user>\AppData\Local\Packages\BlenderFoundation.Blender_ppwjx1n5r4v9t\LocalCache\Roaming\Blender Foundation\Blender\
    role: Store package's versioned per-user configuration root observed in Blender project support; placeholder path is analyst context only
    source: https://projects.blender.org/blender/blender/issues/98926
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research:
- title: Blender before 4.5.15 and 5.x before 5.2.3 Heap Buffer Overflow via Point Cache
  url: https://www.vulncheck.com/advisories/blender-before-4.5.15-and-5-x-before-5.2.3-heap-buffer-overflow-via-point-cache
  published_utc: '2026-10-30'
  scope_note: VulnCheck reports a crafted point-cache file handling flaw in Blender, affecting versions below the stated fixes; determine the installed Store package version before assessing exposure.
---

# Blender

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:blender:blender:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Blender). NVD maps the Blender application family to a:blender:blender. The Microsoft Store product is one distribution of this family. Check installed versions before applying the mapped CVEs to an endpoint.

## Application brief

[Blender](https://www.blender.org/) is an open-source 3D production suite. Artists and studios use its modeling, sculpting, rigging, animation, simulation, Cycles and EEVEE rendering, compositing, motion tracking, scripting, and video-editing capabilities to produce assets and finished media. `.blend` project files can contain proprietary meshes, scenes, textures, scripts, linked libraries, and paths to external assets. The Windows Store product at ID **9PP3C07GTVRH** is the Blender Foundation's desktop package; the vendor installer, portable ZIP, and Steam release can share `blender.exe` but have different install and update layouts.

## Operating system support

The [Blender download page](https://www.blender.org/download/) lists **Windows, macOS, and Linux**. This chart entry and its Windows detection are scoped to the Microsoft Store package. The [pinned Microsoft catalog product](https://displaycatalog.mp.microsoft.com/v7.0/products/9PP3C07GTVRH?market=US&languages=en-US) identifies `BlenderFoundation.Blender_ppwjx1n5r4v9t` and a `Windows.Desktop` target; the reviewed catalog included 5.3.1.0 x64 and Arm64 packages. Mac and Linux package paths are intentionally unasserted here.

## Endpoint footprint

Blender's [developer troubleshooting guide](https://developer.blender.org/docs/handbook/bug_reports/making_good_bug_reports/windows_information/) places Microsoft Store builds at `C:\Program Files\WindowsApps\BlenderFoundation.EXTRA_DETAILS\Blender\blender.exe`. A [BlenderKit issue](https://github.com/BlenderKit/Blendkit/issues/2148) shows the exact Store 5.1.2 x64 image `C:\Program Files\WindowsApps\BlenderFoundation.Blender_5.1.2.0_x64__ppwjx1n5r4v9t\Blender\blender.exe`. The detector combines `blender.exe` with a package image pattern that anchors the publisher ID `ppwjx1n5r4v9t` and the `\Blender\blender.exe` suffix while allowing the version and CPU architecture segment to change. Verify package family, installed package full name, version, and publisher before assigning a hit to this Store identity. Blender's [project tracker](https://projects.blender.org/blender/blender/issues/98926) also documents per-user Store data beneath `%LOCALAPPDATA%\Packages\BlenderFoundation.Blender_ppwjx1n5r4v9t\LocalCache\Roaming\Blender Foundation\Blender\`; the path is context only because usernames and version subfolders vary.

The macOS and Linux editions are supported by Blender, but their installed process images and package paths were not reviewed for this brief. No Mac or Linux detection is generated from the Windows Store observations.

## Network telemetry

No stable, Store-package-specific hostname was verified. Blender can retrieve extensions, add-ons, assets, and documentation, while render farms and collaboration workflows may use third-party destinations. DNS or web access to `blender.org` alone does not prove that the desktop application is installed. Correlate network events with the guarded process image, package metadata, user action, and add-on configuration.

## Signing certificates

The [Microsoft product catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9PP3C07GTVRH?market=US&languages=en-US) displays **Blender Foundation** as publisher for ID **9PP3C07GTVRH**. That is publisher metadata, not a sampled Authenticode leaf certificate. The reviewed package family has publisher ID `ppwjx1n5r4v9t`; a current signer subject, certificate serial, and fingerprint remain unverified. Capture a known-good Store package signature before using signer equality in a hunt.

## Company and iconography

The [Blender Foundation](https://www.blender.org/about/foundation/) is an independent Dutch public-benefit organization established in **2002** and based in **Amsterdam, Netherlands**. The [project history](https://www.blender.org/about/history/) distinguishes the software's earlier development from the foundation's creation. Its orange Blender symbol and current application icon are displayed on the [official product site](https://www.blender.org/) and Store listing; icon resemblance is only an analyst orientation cue.

## Analyst notes

The Store package family and `WindowsApps` path distinguish this distribution from common vendor-install and Steam Blender copies. The `blender.exe` process name alone is not proof of the Store package or authorized use. A versioned path sample is evidence of a build, not a permanent file location. Check whether a workstation imports untrusted `.blend` files, uses third-party extensions, runs scripts, or processes files unattended.

## TPRM intake considerations

**Potential risk.** Project files and linked assets can contain confidential product designs, unreleased media, source imagery, and customer data. Blender supports Python scripting and third-party add-ons. The [Blender security manual](https://docs.blender.org/manual/id/latest/advanced/scripting/security.html) warns that scripts in `.blend` files can run code and that automatic execution is disabled by default, subject to user settings and workflow. File parsers and thumbnailers also handle untrusted media, and rendering can consume substantial GPU/CPU capacity.

**Questions and evidence to request.** Identify the package channel and installed version, update owner and cadence, extension sources and approval process, script auto-run policy, project-file trust model, render-farm and cloud workflows, asset storage and retention, access to linked libraries, incident response contact, and vulnerability remediation process. Determine whether files from marketplaces or external collaborators are previewed, imported, or rendered in shared production environments.

## CVEs published in the past six months

**NVD count for mapped CPE: 5.** CVEs published from 2026-06-22 through 2026-12-22 UTC and associated with the mapped CPE family; checked 2026-12-22T22:10:05Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-119722](https://nvd.nist.gov/vuln/detail/CVE-2026-119722) | 2026-10-30 | Blender before 4.5.15 and 5.x before 5.2.3 contains a heap out-of-bounds access vulnerability in read_struct() that skips size validation when a .blend file's SDNA struct layout compares equal. Attackers can supply a crafted .blend file with short blocks so field reads, writes, and pointer dereferences overrun heap memory, causing crashes or code execution. | 8.5 (v4.0, HIGH) |
| [CVE-2026-119721](https://nvd.nist.gov/vuln/detail/CVE-2026-119721) | 2026-10-30 | Blender before 4.5.15 and 5.x before 5.2.3 contains an out-of-bounds read vulnerability in blo_bhead_id_* accessors in readfile.cc that read ID fields without block length checks. Attackers can supply a crafted .blend file with short ID blocks that, when browsed or appended from, causes heap over-reads leading to crashes or heap memory disclosure. | 6.9 (v4.0, MEDIUM) |
| [CVE-2026-119720](https://nvd.nist.gov/vuln/detail/CVE-2026-119720) | 2026-10-30 | Blender before 4.5.15 and 5.x before 5.2.3 contains a heap out-of-bounds read vulnerability in read_file_dna() that reads a GLOB block field without validating its declared length. Attackers can supply a crafted .blend file with a truncated GLOB block that, when opened, triggers the out-of-bounds read and crashes Blender. | 6.8 (v4.0, MEDIUM) |
| [CVE-2026-119719](https://nvd.nist.gov/vuln/detail/CVE-2026-119719) | 2026-10-30 | Blender before 4.5.15 and 5.x before 5.2.3 contains a heap buffer overflow vulnerability in the blend file thumbnail extractor caused by 32-bit integer overflow in thumb_data_vertical_flip(). Attackers can craft a .blend file with malicious TEST block dimensions that trigger an out-of-bounds write when blender-thumbnailer or the Windows shell extension… | 8.5 (v4.0, HIGH) |
| [CVE-2026-119718](https://nvd.nist.gov/vuln/detail/CVE-2026-119718) | 2026-10-30 | Blender before 4.5.15 and 5.x before 5.2.3 contains a heap buffer overflow vulnerability caused by integer overflow in ptcache_data_alloc() when reading point cache files. Attackers can supply a crafted point cache file with a large totpoint value alongside a .blend file to crash Blender or execute code as the user. | 8.5 (v4.0, HIGH) |

## Threat intelligence and security research

[VulnCheck's October 2026 point-cache advisory](https://www.vulncheck.com/advisories/blender-before-4.5.15-and-5-x-before-5.2.3-heap-buffer-overflow-via-point-cache) describes a crafted-file memory corruption issue in Blender before 4.5.15 or 5.2.3. This is product-family research, not evidence that the current Store release is vulnerable or that exploitation occurred. The [Blender scripting security guidance](https://docs.blender.org/manual/id/latest/advanced/scripting/security.html) is an enduring operational concern, not a six-month incident report.

## Sources

- [Microsoft catalog for Store ID 9PP3C07GTVRH](https://displaycatalog.mp.microsoft.com/v7.0/products/9PP3C07GTVRH?market=US&languages=en-US) (Third party; exact product, publisher, Windows.Desktop target and package family; GET reviewed 2026-12-22T20:18:08Z)
- [Blender download page](https://www.blender.org/download/) (First party; supported desktop operating systems)
- [Blender Windows Store troubleshooting guide](https://developer.blender.org/docs/handbook/bug_reports/making_good_bug_reports/windows_information/) (First party; Store executable layout)
- [BlenderKit Store 5.1.2 image observation](https://github.com/BlenderKit/Blendkit/issues/2148) (Third party; exact versioned full image)
- [Blender Store package configuration observation](https://projects.blender.org/blender/blender/issues/98926) (First-party project issue; older build context)
- [Blender Foundation history](https://www.blender.org/about/history/) (First party; establishment and location)
- [Blender scripting security guidance](https://docs.blender.org/manual/id/latest/advanced/scripting/security.html) (First party)
- [NVD Blender CPE and point-cache CVE](https://nvd.nist.gov/vuln/detail/CVE-2026-119718) (Third party; product-family vulnerability record)
- [VulnCheck Blender point-cache advisory](https://www.vulncheck.com/advisories/blender-before-4.5.15-and-5-x-before-5.2.3-heap-buffer-overflow-via-point-cache) (Third party; research published 2026-10-30)
