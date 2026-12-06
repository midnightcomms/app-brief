---
title: 7-Zip
slug: seven-zip
category: productivity
summary: Archive manager for creating and extracting compressed and encrypted files.
vendor: 7-Zip
website: https://www.7-zip.org/
updated: '2026-12-05'
updated_utc: '2026-12-05T23:06:58Z'
supported_os:
- name: Windows
  scope: Desktop archive manager; feature and version support follow the linked vendor requirements.
  source: https://www.7-zip.org/download.html
- name: Linux
  scope: Command-line tools; feature and version support follow the linked vendor requirements.
  source: https://www.7-zip.org/download.html
- name: macOS
  scope: Command-line tools; feature and version support follow the linked vendor requirements.
  source: https://www.7-zip.org/download.html
indicators:
  binaries:
  - value: 7zFM.exe
    role: File Manager GUI
    source: https://github.com/ScoopInstaller/Main/blob/master/bucket/7zip.json
  - value: 7zG.exe
    role: Windows GUI helper
    source: https://github.com/ScoopInstaller/Main/blob/master/bucket/7zip.json
  - value: 7z.exe
    role: Full-featured console archiver
    source: https://github.com/ip7z/7zip/blob/main/DOC/readme.txt
    source_party: first-party
  - value: 7za.exe
    role: Standalone console archiver for major formats
    source: https://github.com/ip7z/7zip/blob/main/DOC/readme.txt
    source_party: first-party
  - value: 7zr.exe
    role: Reduced standalone console archiver
    source: https://github.com/ip7z/7zip/blob/main/DOC/readme.txt
    source_party: first-party
  - value: 7zz.exe
    role: Standalone console archiver for all formats
    source: https://github.com/ip7z/7zip/blob/main/DOC/readme.txt
    source_party: first-party
  paths:
  - value: C:\Program Files\7-Zip\
    role: Installer example directory; configurable at install time
    source: https://www.7-zip.org/faq.html
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: 7z
      role: Homebrew full-featured console archiver
      source: https://github.com/Homebrew/homebrew-core/blob/main/Formula/s/sevenzip.rb
    - value: 7za
      role: Homebrew standalone console archiver
      source: https://github.com/Homebrew/homebrew-core/blob/main/Formula/s/sevenzip.rb
    - value: 7zr
      role: Homebrew reduced console archiver
      source: https://github.com/Homebrew/homebrew-core/blob/main/Formula/s/sevenzip.rb
    - value: 7zz
      role: Homebrew or official standalone console archiver
      source: https://github.com/Homebrew/homebrew-core/blob/main/Formula/s/sevenzip.rb
    paths:
    - value: /opt/homebrew/bin/7zz
      role: Homebrew script at the Apple Silicon default prefix; prefix can vary
      source: https://github.com/Homebrew/homebrew-core/blob/main/Formula/s/sevenzip.rb
    - value: /usr/local/bin/7zz
      role: Homebrew script at the Intel macOS default prefix; prefix can vary
      source: https://github.com/Homebrew/homebrew-core/blob/main/Formula/s/sevenzip.rb
  Linux:
    processes:
    - value: 7z
      role: Debian package console archiver
      source: https://packages.debian.org/trixie/amd64/7zip/filelist
    - value: 7za
      role: Debian package standalone archiver
      source: https://packages.debian.org/trixie/amd64/7zip/filelist
    - value: 7zr
      role: Debian package reduced archiver
      source: https://packages.debian.org/trixie/amd64/7zip/filelist
    - value: 7zz
      role: Debian standalone archiver
      source: https://packages.debian.org/trixie/amd64/7zip-standalone/filelist
    paths:
    - value: /usr/bin/7z
      role: Debian launcher
      source: https://packages.debian.org/trixie/amd64/7zip/filelist
    - value: /usr/bin/7zz
      role: Debian standalone launcher
      source: https://packages.debian.org/trixie/amd64/7zip-standalone/filelist
    - value: /usr/lib/7zip/
      role: Debian package executable directory
      source: https://packages.debian.org/trixie/amd64/7zip/filelist
recent_research:
- title: 7-Zip XZ Decompression Heap-based Buffer Overflow Remote Code Execution Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-444/
  published_utc: '2026-07-15'
  scope_note: ZDI reports CVE-2026-14266 in XZ decompression; opening malicious content requires user interaction and 7-Zip
    26.02 contains the fix.
---

# 7-Zip

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:7-zip:7-zip:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=7-Zip). The 7-Zip family excludes the separate p7zip port and third-party archive extensions.

## Application brief

[7-Zip](https://www.7-zip.org/) is a local archive manager and command-line file archiver. It creates and extracts 7z, ZIP, and other formats; 7z supports high compression and AES-256 encryption. The Windows build includes a File Manager and console tools. Linux and macOS packages provide command-line tools, with executable names varying by distribution and package manager. Archive handling can create or extract executable content, making process context and extracted-file provenance useful during triage.

## Endpoint footprint

[The upstream source inventory](https://github.com/ip7z/7zip/blob/main/DOC/readme.txt) (First party) describes the Windows console variants `7z.exe`, `7za.exe`, `7zr.exe`, and `7zz.exe`; the [Scoop package manifest](https://github.com/ScoopInstaller/Main/blob/master/bucket/7zip.json) (Third party) also names the File Manager and GUI helper. The [vendor FAQ](https://www.7-zip.org/faq.html) (First party) uses `C:\Program Files\7-Zip\` as an installer example and says the directory can be changed. The [Homebrew formula](https://github.com/Homebrew/homebrew-core/blob/main/Formula/s/sevenzip.rb) (Third party) builds `7z`, `7za`, `7zr`, and `7zz` for macOS and Linux, with launcher scripts under its prefix and binaries under `libexec`. [Debian package file lists](https://packages.debian.org/trixie/amd64/7zip/filelist) (Third party) provide concrete Linux `/usr/bin` and `/usr/lib/7zip` paths. These package-specific paths are leads, not universal installation guarantees.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

7-Zip is an individual-led software project associated with developer **Igor Pavlov**. The [Library of Congress format record](https://www.loc.gov/preservation/digital/formats/fdd/fdd000539.shtml) (Third party) dates the project to 1999; this is a product-history date, not a verified company incorporation date. The [vendor FAQ](https://www.7-zip.org/faq.html) (First party) states that use is free, including in commercial organizations, without registration or payment. The [official project site](https://www.7-zip.org/) (First party) identifies the product brand and iconography; package distributors may use their own artwork. A contracting entity, headquarters, and country of origin are not established by these sources, so intake should request them if a vendor relationship exists.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Archive extraction and encryption can affect malware exposure and data egress visibility. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Record the package source (vendor download, Homebrew, Debian, or another distributor), version, device scope, and update owner. For this local utility, verify who can invoke the tool and whether scripts use it; SSO and hosted-account controls are generally outside its function.
- Map the data processed: Archive contents, extracted files, passwords entered by users, and recent file paths. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 10.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-14266](https://nvd.nist.gov/vuln/detail/CVE-2026-14266) | 2026-07-29 | 7-Zip XZ Decompression Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of 7-Zip. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within… | 7.8 (v3.1, HIGH) |
| [CVE-2026-58052](https://nvd.nist.gov/vuln/detail/CVE-2026-58052) | 2026-06-28 | 7-Zip for Windows through 26.01 fails to preserve the Mark-of-the-Web when extracting a crafted RAR5 archive, because its guard that suppresses an archive-supplied Zone.Identifier stream matches the exact name 'Zone.Identifier' while a RAR5 STM record named ':Zone.Identifier:$DATA' is not matched and NTFS canonicalizes it to the same stream, overwriting… | 4.8 (v4.0, MEDIUM) |
| [CVE-2026-48112](https://nvd.nist.gov/vuln/detail/CVE-2026-48112) | 2026-06-05 | 7-Zip is a file archiver with a high compression ratio. Versions 9.18 through 26.00 contain a heap out-of-bounds read in 7-Zip Ar handler BSD SYMDEF parser. A 4-byte heap out-of-bounds read exists in the Unix ar archive parser in 7-Zip. When parsing a BSD-style __.SYMDEF symbol table, the ParseLibSymbols function reads a 32-bit namesSize field via Get32… | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-48111](https://nvd.nist.gov/vuln/detail/CVE-2026-48111) | 2026-06-05 | 7-Zip is a file archiver with a high compression ratio. Versions 9.21 through 26.00 contain an off-by-one out-of-bounds read vulnerability in the ParseDepedencyExpression function of the UEFI firmware image parser(CPP/7zip/Archive/UefiHandler.cpp). The function validates an attacker-controlled opcode byte using &gt; instead of &gt;= against the element count… | 7.1 (v3.1, HIGH) |
| [CVE-2026-48104](https://nvd.nist.gov/vuln/detail/CVE-2026-48104) | 2026-06-05 | 7-Zip is a file archiver with a high compression ratio. Versions 9.18 through 26.00 contain an uninitialized heap read in the SquashFS archive handler caused by a sparsely populated index array. In the SquashFS handler, _blockToNode is allocated with capacity for every metadata block but populated only when an inode crosses a block boundary, so a crafted… | 4.2 (v3.1, MEDIUM) |
| [CVE-2026-48103](https://nvd.nist.gov/vuln/detail/CVE-2026-48103) | 2026-06-05 | 7-Zip is a file archiver with a high compression ratio. Versions 9.34 through 26.00 contain an off-by-one heap out-of-bounds read in the WIM (Windows Imaging) archive handler's security descriptor lookup. In CHandler::GetSecurity (CPP/7zip/Archive/Wim/WimHandler.cpp), the per-image SecurOffsets table holds numEntries + 1 cumulative offsets, but the check… | 7.1 (v3.1, HIGH) |
| [CVE-2026-48102](https://nvd.nist.gov/vuln/detail/CVE-2026-48102) | 2026-06-05 | 7-Zip is a file archiver with a high compression ratio. Versions 9.11 through 26.00 contain a heap out-of-bounds read of up to 3 bytes in the UDF disc image handler's File Identifier Descriptor parser. In CFileId::Parse (CPP/7zip/Archive/Udf/UdfIn.cpp), after validating size &lt; 38 + idLen + impLen and advancing processed to 38 + impLen + idLen, the… | 4.3 (v3.1, MEDIUM) |
| [CVE-2026-48101](https://nvd.nist.gov/vuln/detail/CVE-2026-48101) | 2026-06-05 | 7-Zip is a file archiver with a high compression ratio. Versions 9.21 through 26.00 contain an An uninitialized memory disclosure vulnerability in the UEFI capsule (.scap) parser in 7-Zip. The OpenCapsule function allocates a heap buffer of attacker-declared CapsuleImageSize (up to 1 GiB) without zero-initialization, then reads the file contents into it… | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-48095](https://nvd.nist.gov/vuln/detail/CVE-2026-48095) | 2026-06-05 | 7-Zip is a file archiver with a high compression ratio. Versions 26.00 and prior contain a heap buffer overflow vulnerability caused by an under-allocation in the NTFS compressed stream buffer (GetCuSize shift UB), potentially allowing attackers to cause arbitrary code execution or application crashes. CInStream::GetCuSize() in the NTFS handler computes… | 8.8 (v3.1, HIGH) |
| [CVE-2026-48092](https://nvd.nist.gov/vuln/detail/CVE-2026-48092) | 2026-06-05 | 7-Zip is a file archiver with a high compression ratio. Versions 9.34 through 26.00 contain a heap memory disclosure via SquashFS fragment offset integer overflow on 32-bit builds. 32-bit integer overflow in the SquashFS ReadBlock function allows an attacker-controlled node.Offset value to bypass the fragment bounds check, causing memcpy to read heap… | 8.1 (v3.1, HIGH) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [7-Zip XZ Decompression Heap-based Buffer Overflow Remote Code Execution Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-444/) — 2026-07-15 UTC. ZDI reports CVE-2026-14266 in XZ decompression; opening malicious content requires user interaction and 7-Zip 26.02 contains the fix.
