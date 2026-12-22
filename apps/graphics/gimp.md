---
title: GNU Image Manipulation Program
slug: gimp
category: graphics
summary: Open-source raster image editor with layered documents, plug-ins, scripting, and many
  image importers.
vendor: The GIMP team
website: https://www.gimp.org/
updated: '2026-12-22'
updated_utc: '2026-12-22T20:15:14Z'
chart_aliases:
- source_type: windows
  source_id: 9PNSJCLXDZ0V
  name: GIMP
  identity_source: https://www.microsoft.com/de-at/p/gimp/9pnsjclxdz0v
  corroboration_source: https://www.gimp.org/news/2026/05/20/gimp-msix-bump/
  scope_note: Official GIMP Store MSIX corresponds to this exact Store listing; the observed executable image path is scoped to the 3.0.60.0 x64 package and current layouts need endpoint confirmation.
supported_os:
- name: Windows
  scope: Direct installer supports Windows 10 1903 or newer; Microsoft Store item 9PNSJCLXDZ0V uses the GIMP.43237F745459_nq49gba4h4mx8 MSIX family and requires Windows 11 or Windows Server 2022 build 20348 or newer.
  source: https://www.gimp.org/downloads/
  source_party: first-party
- name: macOS
  scope: GIMP macOS GUI image; app bundle may be installed outside /Applications.
  source: https://www.gimp.org/downloads/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.gimp.GIMP
  source_party: third-party
indicators:
  binaries:
  - value: gimp-3.0.exe
    role: Official GIMP 3 Windows executable name for the product family; the exact Store build has a separately observed gimp-3.exe image
    source: https://docs.gimp.org/3.0/en/gimp-fire-up.html
    source_party: first-party
  - value: gimp-3.exe
    role: Windows Store GIMP 3 image observed in version 3.0.60.0 under exact package family GIMP.43237F745459_nq49gba4h4mx8
    source: https://toggen.com.au/it-tips/adding-windows-store-gimp-3-exe-path-to-irfanview/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\GIMP.43237F745459_*\VFS\ProgramFilesX64\GIMP\bin\gimp-3.exe
    role: Versioned Windows Store MSIX image path pattern observed at version 3.0.60.0; x64 package scope only
    source: https://toggen.com.au/it-tips/adding-windows-store-gimp-3-exe-path-to-irfanview/
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: gimp
      role: GIMP macOS GUI executable in the standard Applications installation
      source: https://developer.gimp.org/core/debug/debugging-tips/
      source_party: first-party
    paths:
    - value: /Applications/GIMP.app/Contents/MacOS/gimp
      role: GIMP macOS GUI executable in the standard Applications installation
      source: https://developer.gimp.org/core/debug/debugging-tips/
      source_party: first-party
  Linux:
    processes:
    - value: gimp
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.gimp.GIMP/blob/master/org.gimp.GIMP.json
      source_party: third-party
    paths:
    - value: /app/bin/gimp
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.gimp.GIMP/blob/master/org.gimp.GIMP.json
      source_party: third-party
    - value: ~/.var/app/org.gimp.GIMP/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: GIMP PSP File Parsing Integer Overflow Remote Code Execution Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-633/
  published_utc: '2026-09-09'
  scope_note: ZDI describes crafted PSP image processing and a GIMP update; affected builds must
    be checked separately.
---

# GNU Image Manipulation Program

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:gimp:gimp:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GIMP). NVD has the product family a:gimp:gimp; match affected versions to the installed Flathub build.

## Application brief

GIMP creates and edits layered raster graphics, XCF projects, masks, filters, color-managed images, and batch transformations. It parses many untrusted image formats and supports third-party plug-ins and automation. The reviewed Flathub build allows host filesystem access and a persistent GIMP configuration directory. [Official product](https://www.gimp.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.gimp.GIMP) (Third party).

## Operating system support

- **Windows:** The [direct installer](https://www.gimp.org/downloads/) supports Windows 10 1903 or newer. The current [Microsoft Store MSIX](https://www.gimp.org/news/2026/05/20/gimp-msix-bump/) requires Windows 11 or Windows Server 2022 build 20348 or newer. The [GIMP 3 manual](https://docs.gimp.org/3.0/en/gimp-fire-up.html) names `gimp-3.0.exe` for the Windows product family. An [independent installed Store example](https://toggen.com.au/it-tips/adding-windows-store-gimp-3-exe-path-to-irfanview/) identifies `gimp-3.exe` under the exact Store package family `GIMP.43237F745459_nq49gba4h4mx8` at version 3.0.60.0; the [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9PNSJCLXDZ0V?market=US&languages=en-US) maps that family to Store ID `9PNSJCLXDZ0V` and lists a Windows.Desktop bundle at version 3.2.80.0 in the US response reviewed 2026-12-22T20:14:41Z. (First-party GIMP and third-party Store/installation evidence.)
- **macOS:** GIMP macOS GUI image; app bundle may be installed outside /Applications. [Source](https://developer.gimp.org/core/debug/debugging-tips/) (First party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.gimp.GIMP) (third-party).

## Endpoint footprint

The [official GIMP 3 manual](https://docs.gimp.org/3.0/en/gimp-fire-up.html) names Windows process `gimp-3.0.exe` and the per-user configuration folder `%APPDATA%\GIMP\3.0\`. The [official download page](https://www.gimp.org/downloads/) offers Windows installer and Microsoft Store builds. The [vendor's 2026 packaging note](https://www.gimp.org/news/2026/05/20/gimp-msix-bump/) confirms that the current Store edition uses MSIX and treats `%AppData%\GIMP` differently during updates. The general `gimp-3.0.exe` name applies to the Windows product family. The [third-party Store installation report](https://toggen.com.au/it-tips/adding-windows-store-gimp-3-exe-path-to-irfanview/) records `C:\Program Files\WindowsApps\GIMP.43237F745459_3.0.60.0_x64__nq49gba4h4mx8\VFS\ProgramFilesX64\GIMP\bin\gimp-3.exe` in a registry open command. The [exact Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9PNSJCLXDZ0V?market=US&languages=en-US) confirms that package family for Store ID `9PNSJCLXDZ0V`. The Store path hunt combines the version-independent family with the `VFS\ProgramFilesX64\GIMP\bin\gimp-3.exe` suffix; the current 3.2.80.0 image has not been separately observed. A process-name-only hit still needs package, path, version, and signature corroboration. The configuration folder is context, not a process-path detector.

The [GIMP developer debugging guide](https://developer.gimp.org/core/debug/debugging-tips/) names `gimp` at `/Applications/GIMP.app/Contents/MacOS/gimp` for a standard macOS installation. The official macOS build guide separately names `gimp` inside the packaged `GIMP.app`; the Homebrew cask places that bundle in `/Applications`. Match this full GUI image path with package provenance, because older GIMP builds and alternate install locations can use different names. [Build guide](https://gimp-web-devel-f10491.pages.gitlab.gnome.org/core/setup/build/macos/) (First party); [Homebrew cask](https://formulae.brew.sh/cask/gimp) (Third party).

The reviewed [Flatpak manifest](https://github.com/flathub/org.gimp.GIMP/blob/master/org.gimp.GIMP.json) declares `gimp` as its launch command. The Linux process inventory includes `gimp`, with executable path `/app/bin/gimp`. The Flatpak per-app data and configuration root is `~/.var/app/org.gimp.GIMP/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Image editing is local. The Flatpak permits network access, but an endpoint connection needs process and destination context; plug-ins and user actions can produce traffic unrelated to GIMP infrastructure. No stable runtime domain was verified for an automatic presence query.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build or the Windows Store image. The Microsoft catalog package publisher identity is not a measured `gimp-3.exe` Authenticode leaf certificate. The publisher shown by Flathub is **The GIMP team** [on the package listing](https://flathub.org/apps/org.gimp.GIMP) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The GIMP team is the entity used for this brief's founding or project history. The sourced project year is 1995; country of origin is United States. [History source](https://www.gimp.org/about/prehistory.html) (First party). The [Flathub package page](https://flathub.org/apps/org.gimp.GIMP) (Third party) displays the current application icon; confirm its version and branding against the installed package before using icon appearance as evidence.

## Analyst notes

The Windows chart listing `9PNSJCLXDZ0V` maps to the same Store package family as the observed `gimp-3.exe` path. The general `gimp-3.0.exe` process is not proof of that Store package; use the package-qualified path hunt and verify the installed bundle before attribution. The Windows configuration folder can survive uninstall or upgrades and cannot independently establish installation.

The manifest launches gimp; versioned internal binaries or plug-in subprocesses can differ by release. Hunt on the sourced launch path and corroborate the Flatpak app ID. The reviewed Linux and macOS executable inventories provide presence leads; confirm package provenance, version, and local context before attribution. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Require approved plug-in sources, review imported untrusted image files, control access to sensitive source artwork, and track patches for image parsers. Check the installed GIMP version against the product-specific CVEs below.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 35.** CVEs published from 2026-06-15 through 2026-12-15 UTC and associated with the mapped CPE family; checked 2026-12-15T20:09:59Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-90949](https://nvd.nist.gov/vuln/detail/CVE-2026-90949) | 2026-09-14 | A flaw was found in GIMP's PSP (Paint Shop Pro) file loader. When processing a compressed selection channel, a heap-based buffer overflow can occur due to a mismatch between the allocated buffer size and the amount of data decompressed. A remote attacker could exploit this vulnerability by crafting a malicious PSP file. Opening this file in GIMP could… | 7.8 (v3.1, HIGH) |
| [CVE-2026-90948](https://nvd.nist.gov/vuln/detail/CVE-2026-90948) | 2026-09-14 | A flaw was found in GIMP's ICO file loader. When processing an ICO file containing an embedded PNG image, an integer overflow can occur during the calculation of the required buffer size. This leads to an undersized buffer being allocated, causing a heap-based buffer overflow when the decoded pixel data is written. A remote attacker could exploit this by… | 7.8 (v3.1, HIGH) |
| [CVE-2026-90947](https://nvd.nist.gov/vuln/detail/CVE-2026-90947) | 2026-09-14 | A flaw was found in GIMP. When processing a specially crafted lighting preset file, the Lighting Effects filter does not properly validate the number of light sources. This can lead to an out-of-bounds write, corrupting memory. An attacker could exploit this by convincing a user to open a malicious preset file, potentially causing a crash or enabling… | 7.8 (v3.1, HIGH) |
| [CVE-2026-82343](https://nvd.nist.gov/vuln/detail/CVE-2026-82343) | 2026-08-28 | A flaw was found in the file-psd plugin in GIMP. When processing a specially crafted PSD image file, the plugin does not properly validate the channel-count parameter. This incorrect validation leads to improper memory bounds checking, resulting in both a heap out-of-bounds read and a stack out-of-bounds access. This issue can result in an application… | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-82330](https://nvd.nist.gov/vuln/detail/CVE-2026-82330) | 2026-08-28 | A flaw was found in the file-pvr plugin in GIMP. When processing a specially crafted PVR image file, the VQ (compressed) decoder does not properly perform memory bounds checking. This missing validation results in a heap out-of-bounds read. This issue can result in an application crash, leading to a denial of service or a limited information disclosure… | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-82328](https://nvd.nist.gov/vuln/detail/CVE-2026-82328) | 2026-08-28 | A flaw was found in the file-ico plugin in GIMP. When processing a specially crafted ICO image file, the plugin does not properly validate the used_clrs (palette count) parameter. This incorrect validation leads to improper memory bounds checking, resulting in a heap out-of-bounds read. This issue can result in an application crash, leading to a denial… | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-82324](https://nvd.nist.gov/vuln/detail/CVE-2026-82324) | 2026-08-28 | A flaw was found in the file-iff (IFF/ILBM) plugin in GIMP. When processing a specially crafted IFF/ILBM image file, the plugin does not properly validate the HAM row size and improperly handles cases where the number of color planes (nPlanes) is zero. This causes a row size mismatch that bypasses memory bounds checking, resulting in heap out-of-bounds… | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-79902](https://nvd.nist.gov/vuln/detail/CVE-2026-79902) | 2026-08-26 | A flaw was found in the Seattle FilmWorks plugin in GIMP. When processing a specially crafted SFW image file, the plugin allocates a Variable-Length Array (VLA) on the stack without integer overflow checks, causing an unbounded stack allocation. This issue leads to an application crash, resulting in a denial of service. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-80101](https://nvd.nist.gov/vuln/detail/CVE-2026-80101) | 2026-08-25 | A flaw was found in the file-xwd plugin in GIMP. When processing a specially crafted XWD image file, the plugin validates the image width and bytes-per-line parameters independently rather than ensuring their combined values are consistent with the allocated buffer size. This incorrect validation leads to improper bounds checking, causing a heap… | 4.4 (v3.1, MEDIUM) |
| [CVE-2026-78475](https://nvd.nist.gov/vuln/detail/CVE-2026-78475) | 2026-08-24 | A flaw was found in the file-pix (ESM) plugin in GIMP. When processing a specially crafted PIX image file, the plugin allocates a Variable-Length Array (VLA) on the stack without proper bounds checking, causing an unbounded stack allocation followed by a 21-byte stack over-read. This can result in a denial of service due to stack exhaustion and a limited… | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-78465](https://nvd.nist.gov/vuln/detail/CVE-2026-78465) | 2026-08-24 | A flaw was found in the file-pcx plugin in GIMP, affecting 32-bit builds only. When processing a PCX image file, the plugin calculates memory allocation sizes based on the image dimensions and the number of color planes. If a crafted file sets the number of planes to 4 alongside sufficiently large dimensions, the calculation exceeds the 32-bit integer… | 7.0 (v3.1, HIGH) |
| [CVE-2026-18309](https://nvd.nist.gov/vuln/detail/CVE-2026-18309) | 2026-08-20 | GIMP APNG File Parsing Integer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of GIMP. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within the parsing… | 7.8 (v3.0, HIGH) |
| [CVE-2026-18308](https://nvd.nist.gov/vuln/detail/CVE-2026-18308) | 2026-08-20 | GIMP TIF File Parsing Integer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of GIMP. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within the parsing… | 7.8 (v3.0, HIGH) |
| [CVE-2026-18307](https://nvd.nist.gov/vuln/detail/CVE-2026-18307) | 2026-08-20 | GIMP TIF File Parsing Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of GIMP. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within… | 7.8 (v3.0, HIGH) |
| [CVE-2026-18306](https://nvd.nist.gov/vuln/detail/CVE-2026-18306) | 2026-08-20 | GIMP SGI File Parsing Integer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of GIMP. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within the parsing… | 7.8 (v3.0, HIGH) |
| [CVE-2026-18305](https://nvd.nist.gov/vuln/detail/CVE-2026-18305) | 2026-08-20 | GIMP TIF File Parsing Integer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of GIMP. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within the parsing… | 7.8 (v3.0, HIGH) |
| [CVE-2026-18304](https://nvd.nist.gov/vuln/detail/CVE-2026-18304) | 2026-08-20 | GIMP TIF File Parsing Integer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of GIMP. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within the parsing… | 7.8 (v3.0, HIGH) |
| [CVE-2026-18303](https://nvd.nist.gov/vuln/detail/CVE-2026-18303) | 2026-08-20 | GIMP TIF File Parsing Stack-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of GIMP. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within… | 7.8 (v3.0, HIGH) |
| [CVE-2026-18302](https://nvd.nist.gov/vuln/detail/CVE-2026-18302) | 2026-08-20 | GIMP TIF File Parsing Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of GIMP. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within… | 7.8 (v3.0, HIGH) |
| [CVE-2026-18301](https://nvd.nist.gov/vuln/detail/CVE-2026-18301) | 2026-08-20 | GIMP PSD File Parsing Integer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of GIMP. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within the parsing… | 7.8 (v3.0, HIGH) |
| [CVE-2026-18300](https://nvd.nist.gov/vuln/detail/CVE-2026-18300) | 2026-08-20 | GIMP HDR File Parsing Integer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of GIMP. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within the parsing… | 7.8 (v3.0, HIGH) |
| [CVE-2026-59091](https://nvd.nist.gov/vuln/detail/CVE-2026-59091) | 2026-08-10 | A flaw was found in GIMP's file format plugins, including those for PSD and PAA files. A remote attacker could exploit these vulnerabilities by tricking a user into opening a specially crafted image file. This could lead to unexpected application behavior or other potential security impacts without requiring further user interaction. | 7.8 (v3.1, HIGH) |
| [CVE-2026-59090](https://nvd.nist.gov/vuln/detail/CVE-2026-59090) | 2026-08-10 | A flaw was found in GIMP's PSD file format plugin. This vulnerability, an unsigned integer underflow in the `block_rem` variable, occurs when a user opens a specially crafted `.psd` image file. The underflow leads to parser confusion, enabling an attacker to inject arbitrary data as layer resource blocks. This can ultimately result in arbitrary code… | 9.9 (v3.1, CRITICAL) |
| [CVE-2026-59088](https://nvd.nist.gov/vuln/detail/CVE-2026-59088) | 2026-08-10 | A flaw was found in GIMP. A signed integer overflow vulnerability exists in the `file-fli` plugin when processing FLI image files. This occurs due to an incorrect calculation during memory allocation for image buffers, where the multiplication of image width and height can exceed the maximum integer value. A remote attacker could exploit this by tricking… | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-59087](https://nvd.nist.gov/vuln/detail/CVE-2026-59087) | 2026-08-10 | A flaw was found in the GIMP image manipulation program, specifically within its Seattle Filmworks file loader. A remote attacker could exploit this vulnerability by tricking a user into opening a specially crafted Seattle Filmworks file. This could lead to a heap overflow, allowing the attacker to write several kilobytes of controlled data beyond the… | 7.8 (v3.1, HIGH) |
| [CVE-2026-6695](https://nvd.nist.gov/vuln/detail/CVE-2026-6695) | 2026-08-03 | A flaw was found in GIMP. A remote attacker could exploit this by tricking a user into opening a specially crafted PAA (Paint Shop Pro Array) image file. This vulnerability, a heap-based out-of-bounds write in the decode_lzss() function of the PAA file format plugin, allows data to be written beyond the intended memory buffer. This could lead to heap… | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-66759](https://nvd.nist.gov/vuln/detail/CVE-2026-66759) | 2026-07-27 | A flaw was found in the file-icns plugin in GIMP. When applying a decompressed mask during ICNS image processing, the plugin reads from the mask data buffer without verifying if the cursor exceeds the allocated resource size. If a crafted file contains a truncated mask resource, the icns_decompress function continues reading past the bounds of the… | 7.1 (v3.1, HIGH) |
| [CVE-2026-66758](https://nvd.nist.gov/vuln/detail/CVE-2026-66758) | 2026-07-27 | A flaw was found in the file-fits plugin in GIMP. When processing a FITS image file, the plugin calculates memory allocation sizes using signed 32-bit integers for width and height. If a crafted file sets both values to large values, their product exceeds 2^31 and overflows, resulting in an undersized heap-based buffer allocation. This integer overflow… | 7.8 (v3.1, HIGH) |
| [CVE-2026-66757](https://nvd.nist.gov/vuln/detail/CVE-2026-66757) | 2026-07-27 | A flaw was found in the file-sgi plugin in GIMP. When processing an RLE-compressed SGI image, the plugin allocates memory for a row table. The image header dimensions (ysize and zsize) are read as 16-bit unsigned integers. If a crafted file sets both dimensions to their maximum value (65535), the multiplication ysize * zsize overflows the standard 32-bit… | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-58384](https://nvd.nist.gov/vuln/detail/CVE-2026-58384) | 2026-07-07 | A flaw was found in GIMP's PSD parser. An integer overflow in read_RLE_channel() can cause an undersized heap allocation for the RLE row-length table, after which subsequent per-row writes corrupt heap memory. This could lead to memory corruption, potentially resulting in denial of service or arbitrary code execution. | 7.8 (v3.1, HIGH) |
| [CVE-2026-59089](https://nvd.nist.gov/vuln/detail/CVE-2026-59089) | 2026-07-06 | A flaw was found in GIMP. The PlayStation TIM loader, responsible for handling PlayStation image files, incorrectly calculates the size of the Color Look-Up Table (CLUT) due to an integer overflow. This occurs when multiplying num_colors and num_cluts, both 16-bit unsigned short integers, resulting in a value exceeding the maximum integer limit. An… | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-58380](https://nvd.nist.gov/vuln/detail/CVE-2026-58380) | 2026-07-06 | A flaw was found in GIMP's PNM file format parser. When parsing a specially crafted PNM file, the pnmscanner_gettoken() function writes a null terminator one byte past the end of a stack-allocated buffer due to an off-by-one error in the loop boundary check. This could lead to memory corruption, potentially resulting in denial of service or arbitrary… | 7.8 (v3.1, HIGH) |
| [CVE-2026-58379](https://nvd.nist.gov/vuln/detail/CVE-2026-58379) | 2026-07-03 | A flaw was found in GIMP's Paint Shop Pro (PSP) file format parser. This heap buffer overflow vulnerability allows a remote attacker to cause arbitrary code execution or a denial of service (DoS) by tricking a user into opening a specially crafted PSP image file. The vulnerability occurs because the software incorrectly calculates buffer sizes when… | 7.3 (v3.1, HIGH) |
| [CVE-2026-58381](https://nvd.nist.gov/vuln/detail/CVE-2026-58381) | 2026-07-02 | A flaw was found in GIMP's PSP file format parser. A double-free condition occurs in the read_layer_block() function when processing a specially crafted PSP file. This could allow an attacker to cause memory corruption, potentially leading to denial of service or arbitrary code execution. | 7.3 (v3.1, HIGH) |
| [CVE-2026-2050](https://nvd.nist.gov/vuln/detail/CVE-2026-2050) | 2026-06-24 | GIMP HDR File Parsing Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of GIMP. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within… | 7.8 (v3.1, HIGH) |

## Threat intelligence and security research

- [GIMP PSP File Parsing Integer Overflow Remote Code Execution Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-633/) (2026-09-09 UTC): ZDI describes crafted PSP image processing and a GIMP update; affected builds must be checked separately.

## Sources

- [GNU Image Manipulation Program Flathub package and icon](https://flathub.org/apps/org.gimp.GIMP) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.gimp.GIMP/blob/master/org.gimp.GIMP.json) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://www.gimp.org/downloads/) (First party)
- [Official GIMP 3 Windows executable and configuration folder](https://docs.gimp.org/3.0/en/gimp-fire-up.html) (First party)
- [Ranked Windows Store item 9PNSJCLXDZ0V](https://www.microsoft.com/de-at/p/gimp/9pnsjclxdz0v) (Third party; exact listing)
- [Microsoft catalog package family and Windows.Desktop bundle](https://displaycatalog.mp.microsoft.com/v7.0/products/9PNSJCLXDZ0V?market=US&languages=en-US) (Third party; Store metadata reviewed 2026-12-22T20:14:41Z)
- [Observed version 3.0.60.0 Windows Store image path](https://toggen.com.au/it-tips/adding-windows-store-gimp-3-exe-path-to-irfanview/) (Third party; registry path observation)
- [GIMP Store MSIX requirements and upgrade behavior](https://www.gimp.org/news/2026/05/20/gimp-msix-bump/) (First party)
- [Publisher or project history](https://www.gimp.org/about/prehistory.html) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GIMP) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
