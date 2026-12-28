---
title: Adobe Acrobat Reader
slug: adobe-acrobat-reader
category: productivity
summary: PDF viewer and annotator with optional cloud, signing, and sharing features.
vendor: Adobe
website: https://www.adobe.com/acrobat/pdf-reader.html
chart_aliases:
- source_type: linux
  source_id: com.adobe.Reader
  name: Adobe Reader
  identity_source: https://flathub.org/apps/com.adobe.Reader
  corroboration_source: https://github.com/flathub/com.adobe.Reader/blob/master/com.adobe.Reader.yaml
  scope_note: Exact legacy Adobe Reader 9.5.5 Linux Flatpak. Adobe ended 9.x support in 2013; do not apply current
    Reader security fixes or executable claims to this package without version-specific evidence.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Windows
  scope: Desktop app; feature and version support follow the linked vendor requirements.
  source: https://helpx.adobe.com/reader/desktop/system-requirements.html
- name: macOS
  scope: Desktop app; feature and version support follow the linked vendor requirements.
  source: https://helpx.adobe.com/reader/desktop/system-requirements.html
- name: Linux
  scope: Legacy Adobe Reader 9.5.5 community Flatpak only; the vendor ended support for Reader 9.x in 2013.
  source: https://flathub.org/apps/com.adobe.Reader
  source_party: third-party
- name: Android
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://helpx.adobe.com/reader/desktop/system-requirements.html
- name: iOS
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://helpx.adobe.com/reader/desktop/system-requirements.html
indicators:
  binaries:
  - value: AcroRd32.exe
    role: Windows Reader process documented by Adobe; verify edition and bitness
    source: https://helpx.adobe.com/acrobat/desktop/troubleshoot/performance-issues/collect-logs-crash-freeze.html
  paths:
  - value: C:\Program Files (x86)\Adobe\Acrobat Reader DC\Reader\
    role: Windows 32-bit Reader DC directory observed in a 2023 crash report; installation tracks can differ
    source: https://community.adobe.com/questions-9/adobe-reader-dc-32-bit-crash-0xc0000005-when-updated-to-december-23-008-2042x-planned-update-1288816
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: acroread
      role: Native Adobe Reader 9 32-bit ELF image observed independently; Flatpak install prefix is package-specific
      source: https://github.com/antonio-morales/Fuzzing101/issues/20
      source_party: third-party
    paths:
    - value: /app/extra/Adobe/Reader9/Reader/intellinux/bin/acroread
      role: Native 32-bit Reader image under the exact Flatpak install prefix; verify on the installed build
      source: https://github.com/flathub/com.adobe.Reader/blob/master/com.adobe.Reader.yaml
      source_party: third-party
    - value: /app/extra/Adobe/Reader9/bin/acroread
      role: Adobe-supplied Linux launcher invoked by the exact Flatpak wrapper; context only, not an ELF image
      source: https://github.com/flathub/com.adobe.Reader/blob/master/com.adobe.Reader.yaml
      source_party: third-party
      detect: false
    - value: /app/bin/acroread
      role: Community Flatpak shell wrapper; context only
      source: https://github.com/flathub/com.adobe.Reader/blob/master/com.adobe.Reader.yaml
      source_party: third-party
      detect: false
    - value: ~/.var/app/com.adobe.Reader/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: AdobeReader
      role: Acrobat Reader macOS process observed for build 24.002.21005 in third-party endpoint reporting
      source: https://www.lightroomqueen.com/community/threads/still-trying-to-remove-rosetta-versions-from-mac.55175/
      source_party: third-party
    paths:
    - value: /Applications/Adobe Acrobat Reader.app/Contents/MacOS/AdobeReader
      role: Reader executable path in the same report; verify current installation track
      source: https://www.lightroomqueen.com/community/threads/still-trying-to-remove-rosetta-versions-from-mac.55175/
      source_party: third-party
    - value: /Applications/Adobe Acrobat Reader.app
      role: Adobe documented Continuous-track Reader bundle; context only, not an executable image
      source: https://www.adobe.com/devnet-docs/acrobatetk/tools/AdminGuide_Mac/macintosh_deployment.html
      source_party: first-party
      detect: false
recent_research:
- title: Security update available for Adobe Acrobat Reader | APSB26-141
  url: https://helpx.adobe.com/uk/security/products/acrobat/apsb26-141.html
  published_utc: '2026-09-08'
  scope_note: Adobe published a security update for Acrobat Reader; assess the installed edition and version against the bulletin
    before assigning exposure.
- title: A Fake Adobe Update Can Give Attackers a Genuine Remote Connection
  url: https://blog.checkpoint.com/security/a-fake-adobe-update-can-give-attackers-a-genuine-remote-connection/
  published_utc: '2026-12-02'
  scope_note: Check Point analyzed Adobe Reader-branded phishing pages that delivered ScreenConnect, not a compromise
    of Adobe Reader or of the legacy Linux Flatpak.
---

# Adobe Acrobat Reader

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:adobe:acrobat_reader:*:*:*:*:*:*:*:*`, `cpe:2.3:a:adobe:acrobat_reader_dc:*:*:*:*:*:*:*:*`, `cpe:2.3:a:adobe:acrobat_reader_2017:*:*:*:*:*:*:*:*`, `cpe:2.3:a:adobe:reader:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Adobe+Acrobat+Reader). Reader and Reader DC product families are included; paid Acrobat is excluded. The com.adobe.Reader Linux Flatpak carries end-of-support Reader 9.5.5, so current Reader CVE counts and fixes do not establish exposure or patch coverage for that legacy package without version-specific evidence.

## Application brief

[Adobe Acrobat Reader](https://www.adobe.com/acrobat/pdf-reader.html) is a PDF viewer and annotator with optional cloud, signing, and sharing features. It handles document content, forms, links, and optional Adobe account services. Features and OS support can vary by package and plan; see the support table below.

The [community Linux Flatpak](https://flathub.org/apps/com.adobe.Reader) is the last Adobe Reader for Linux release, **9.5.5**, repackaged with a 32-bit runtime. Adobe has not maintained this Linux version since the [Reader 9.x end-of-support date](https://helpx.adobe.com/archive/acrobat/acrobat-8-troubleshooting.pdf#page=291) of June 26, 2013. It is not equivalent to current Reader for Windows or macOS.

## Operating system support

Adobe currently publishes Reader for **Windows** and **macOS**, with separate Android and iOS apps. The exact `com.adobe.Reader` package is a **Linux** desktop Flatpak of unsupported Reader 9.5.5. The Linux coverage below does not establish current Adobe support. Windows and macOS processes, install paths, versions and signing must be assessed through their own channels.

## Endpoint footprint

[Adobe's current crash-log guide](https://helpx.adobe.com/acrobat/desktop/troubleshoot/performance-issues/collect-logs-crash-freeze.html) identifies `AcroRd32.exe` as a Reader process on Windows. A [third-party Reader DC 32-bit crash report](https://community.adobe.com/questions-9/adobe-reader-dc-32-bit-crash-0xc0000005-when-updated-to-december-23-008-2042x-planned-update-1288816) observed `C:\Program Files (x86)\Adobe\Acrobat Reader DC\Reader\AcroRd32.exe`; the 64-bit Reader shares a different Acrobat application path, so this directory is edition- and bitness-specific. Verify the observed file hash and signer. The generated searches are presence leads; a filename can be copied or renamed.

[Adobe’s macOS deployment guide](https://www.adobe.com/devnet-docs/acrobatetk/tools/AdminGuide_Mac/macintosh_deployment.html) (First party) gives `/Applications/Adobe Acrobat Reader.app` as the Continuous-track bundle. A [third-party endpoint report](https://www.lightroomqueen.com/community/threads/still-trying-to-remove-rosetta-versions-from-mac.55175/) identifies `AdobeReader` at `/Applications/Adobe Acrobat Reader.app/Contents/MacOS/AdobeReader` for build 24.002.21005. This path may change with installation track or relocation; verify the observed executable, bundle ID, and Adobe signature.

For Linux, the [exact Flatpak manifest](https://github.com/flathub/com.adobe.Reader/blob/master/com.adobe.Reader.yaml) installs `/app/bin/acroread` as a community wrapper and sets `command: acroread`. That wrapper executes Adobe's installed `/app/extra/Adobe/Reader9/bin/acroread` shell launcher. An [independent Reader 9 observation](https://github.com/antonio-morales/Fuzzing101/issues/20) identifies `Reader/intellinux/bin/acroread` as a 32-bit ELF image; the Flatpak installer sets `/app/extra` as its install prefix, yielding `/app/extra/Adobe/Reader9/Reader/intellinux/bin/acroread`. The manifest fetches Adobe's 9.5.5 Linux tarball as extra data rather than compiling a maintained Reader release. Confirm the native image path, Flatpak ref and 32-bit package scope on the installed build before interpreting a Linux `acroread` hit.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

The legacy Linux Flatpak manifest does not grant general `--share=network` access. Its reviewed presence evidence is local executable and package telemetry, not a destination hostname.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

No Linux executable signer subject or leaf-certificate fingerprint was verified for the `com.adobe.Reader` package. Its community Flathub manifest is not an Adobe code-signing certificate; verify the Flatpak remote, package commit and extra-data checksum separately.

## Company and iconography

The product is published under the **Adobe** brand. The [official product site](https://www.adobe.com/acrobat/pdf-reader.html) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

Flathub displays the legacy Reader 9 icon but explicitly labels this Linux package as unverified and unaffiliated with Adobe. Visual similarity to a current Adobe installer cannot establish its origin.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Untrusted PDFs and externally shared documents create parser and confidentiality exposure. Assess the actual configuration and access scope before assigning a control rating.

**Linux 9.5.5 exception.** Adobe ended Reader 9.x product and security support in 2013. Decide whether this unsupported Flatpak may process any untrusted PDF at all; document isolation, removal or replacement, and an exception owner if it remains installed.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: PDF content, form fields, annotations, account identifiers, and shared files. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 33.** CVEs published from 2026-06-28 through 2026-12-28 UTC and associated with the mapped CPE family; checked 2026-12-28T14:02:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-82001](https://nvd.nist.gov/vuln/detail/CVE-2026-82001) | 2026-09-08 | Acrobat Reader is affected by an Uncontrolled Resource Consumption vulnerability that could lead to application denial-of-service. An attacker could exploit this vulnerability to exhaust system resources, resulting in an application denial-of-service condition. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81997](https://nvd.nist.gov/vuln/detail/CVE-2026-81997) | 2026-09-08 | Acrobat Reader is affected by an Incorrect Authorization vulnerability that could result in a Security feature bypass. An attacker could leverage this vulnerability to bypass security measures and gain unauthorized write access. Exploitation of this issue requires user interaction in that a victim must open a malicious file. Scope is changed. | 6.3 (v3.1, MEDIUM) |
| [CVE-2026-81996](https://nvd.nist.gov/vuln/detail/CVE-2026-81996) | 2026-09-08 | Acrobat Reader is affected by an Incorrect Authorization vulnerability that could result in privilege escalation. A low-privileged attacker could exploit this vulnerability to gain elevated access. Exploitation of this issue does not require user interaction. Scope is changed. | 8.8 (v3.1, HIGH) |
| [CVE-2026-81994](https://nvd.nist.gov/vuln/detail/CVE-2026-81994) | 2026-09-08 | Acrobat Reader is affected by an Improperly Controlled Modification of Object Prototype Attributes ('Prototype Pollution') vulnerability that could lead to arbitrary file system read. An attacker could exploit this vulnerability to access sensitive files and directories outside the intended access scope. Exploitation of this issue requires user… | 6.3 (v3.1, MEDIUM) |
| [CVE-2026-81993](https://nvd.nist.gov/vuln/detail/CVE-2026-81993) | 2026-09-08 | Acrobat Reader is affected by a Heap-based Buffer Overflow vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81992](https://nvd.nist.gov/vuln/detail/CVE-2026-81992) | 2026-09-08 | Acrobat Reader is affected by a Heap-based Buffer Overflow vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81991](https://nvd.nist.gov/vuln/detail/CVE-2026-81991) | 2026-09-08 | Acrobat Reader is affected by an out-of-bounds read vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81990](https://nvd.nist.gov/vuln/detail/CVE-2026-81990) | 2026-09-08 | Acrobat Reader is affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81989](https://nvd.nist.gov/vuln/detail/CVE-2026-81989) | 2026-09-08 | Acrobat Reader is affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81988](https://nvd.nist.gov/vuln/detail/CVE-2026-81988) | 2026-09-08 | Acrobat Reader is affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81987](https://nvd.nist.gov/vuln/detail/CVE-2026-81987) | 2026-09-08 | Acrobat Reader is affected by an Integer Overflow or Wraparound vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81986](https://nvd.nist.gov/vuln/detail/CVE-2026-81986) | 2026-09-08 | Acrobat Reader is affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81985](https://nvd.nist.gov/vuln/detail/CVE-2026-81985) | 2026-09-08 | Acrobat Reader is affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81984](https://nvd.nist.gov/vuln/detail/CVE-2026-81984) | 2026-09-08 | Acrobat Reader is affected by a Use After Free vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81983](https://nvd.nist.gov/vuln/detail/CVE-2026-81983) | 2026-09-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81982](https://nvd.nist.gov/vuln/detail/CVE-2026-81982) | 2026-09-08 | Acrobat Reader is affected by an out-of-bounds read vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81981](https://nvd.nist.gov/vuln/detail/CVE-2026-81981) | 2026-09-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81980](https://nvd.nist.gov/vuln/detail/CVE-2026-81980) | 2026-09-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81979](https://nvd.nist.gov/vuln/detail/CVE-2026-81979) | 2026-09-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81978](https://nvd.nist.gov/vuln/detail/CVE-2026-81978) | 2026-09-08 | Acrobat Reader is affected by an out-of-bounds read vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81977](https://nvd.nist.gov/vuln/detail/CVE-2026-81977) | 2026-09-08 | Acrobat Reader is affected by an Integer Underflow (Wrap or Wraparound) vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81976](https://nvd.nist.gov/vuln/detail/CVE-2026-81976) | 2026-09-08 | Acrobat Reader is affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81975](https://nvd.nist.gov/vuln/detail/CVE-2026-81975) | 2026-09-08 | Acrobat Reader is affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81973](https://nvd.nist.gov/vuln/detail/CVE-2026-81973) | 2026-09-08 | Acrobat Reader is affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-80162](https://nvd.nist.gov/vuln/detail/CVE-2026-80162) | 2026-09-08 | Acrobat Reader is affected by a Use After Free vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-80161](https://nvd.nist.gov/vuln/detail/CVE-2026-80161) | 2026-09-08 | Acrobat Reader is affected by an Access of Resource Using Incompatible Type ('Type Confusion') vulnerability that could result in arbitrary code execution in the context of the current user. An attacker could exploit this vulnerability to execute arbitrary code. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-80160](https://nvd.nist.gov/vuln/detail/CVE-2026-80160) | 2026-09-08 | Acrobat Reader is affected by an out-of-bounds read vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-80159](https://nvd.nist.gov/vuln/detail/CVE-2026-80159) | 2026-09-08 | Acrobat Reader is affected by an Untrusted Search Path vulnerability that could result in privilege escalation. An attacker with high privileges could leverage this vulnerability to gain elevated access. Exploit depends on conditions beyond the attacker's control. Exploitation of this issue requires user interaction in that a victim must open a malicious… | 4.0 (v3.1, MEDIUM) |
| [CVE-2026-79910](https://nvd.nist.gov/vuln/detail/CVE-2026-79910) | 2026-09-08 | Acrobat Reader is affected by an out-of-bounds read vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-79909](https://nvd.nist.gov/vuln/detail/CVE-2026-79909) | 2026-09-08 | Acrobat Reader is affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-79908](https://nvd.nist.gov/vuln/detail/CVE-2026-79908) | 2026-09-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-79907](https://nvd.nist.gov/vuln/detail/CVE-2026-79907) | 2026-09-08 | Acrobat Reader is affected by a Double Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-48373](https://nvd.nist.gov/vuln/detail/CVE-2026-48373) | 2026-07-17 | Acrobat Reader is affected by a Heap-based Buffer Overflow vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-28:

- [Security update available for Adobe Acrobat Reader | APSB26-141](https://helpx.adobe.com/uk/security/products/acrobat/apsb26-141.html) — 2026-09-08 UTC. Adobe published a security update for Acrobat Reader; assess the installed edition and version against the bulletin before assigning exposure.
- [A Fake Adobe Update Can Give Attackers a Genuine Remote Connection](https://blog.checkpoint.com/security/a-fake-adobe-update-can-give-attackers-a-genuine-remote-connection/) — 2026-12-02 UTC. Check Point investigated Adobe Reader-themed phishing pages delivering ScreenConnect. This was brand impersonation, not evidence that legitimate Reader binaries or the Linux Flatpak were compromised.

## Sources

- [Adobe Reader product page](https://www.adobe.com/acrobat/pdf-reader.html) (First party; current Reader product function and branding; reviewed 2026-12-28 UTC)
- [Exact legacy Linux Flathub listing](https://flathub.org/apps/com.adobe.Reader) (Third party; Linux package ID, version, unverified publisher status and icon; reviewed 2026-12-28 UTC)
- [Exact Linux Flatpak manifest](https://github.com/flathub/com.adobe.Reader/blob/master/com.adobe.Reader.yaml) (Third party; 9.5.5 extra-data source, install and launcher path, permissions; reviewed 2026-12-28 UTC)
- [Reader 9 native ELF observation](https://github.com/antonio-morales/Fuzzing101/issues/20) (Third party; independently observed `Reader/intellinux/bin/acroread` ELF path; reviewed 2026-12-28 UTC)
- [Adobe Reader Windows process guide](https://helpx.adobe.com/acrobat/desktop/troubleshoot/performance-issues/collect-logs-crash-freeze.html) (First party; `AcroRd32.exe` Reader process; reviewed 2026-12-28 UTC)
- [Reader DC 32-bit crash report](https://community.adobe.com/questions-9/adobe-reader-dc-32-bit-crash-0xc0000005-when-updated-to-december-23-008-2042x-planned-update-1288816) (Third party; observed 2023 `AcroRd32.exe` path and 32-bit edition; reviewed 2026-12-28 UTC)
- [Adobe Reader Linux security archive](https://helpx.adobe.com/security/products/reader-linux.html) (First party; historical Linux Reader advisory family; reviewed 2026-12-28 UTC)
- [Adobe Reader 9.x end-of-support notice](https://helpx.adobe.com/archive/acrobat/acrobat-8-troubleshooting.pdf#page=291) (First party; June 26, 2013 support cutoff and version scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; per-app data directory convention; reviewed 2026-12-28 UTC)
- [Adobe Acrobat Reader security bulletin](https://helpx.adobe.com/uk/security/products/acrobat/apsb26-141.html) (First party; current Reader security update, not automatically applicable to Linux 9.5.5; reviewed 2026-12-28 UTC)
- [Check Point Adobe Reader brand-impersonation research](https://blog.checkpoint.com/security/a-fake-adobe-update-can-give-attackers-a-genuine-remote-connection/) (Third party; phishing lure and ScreenConnect payload, not a Reader package compromise; reviewed 2026-12-28 UTC)
