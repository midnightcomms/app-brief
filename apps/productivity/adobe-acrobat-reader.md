---
title: Adobe Acrobat Reader
slug: adobe-acrobat-reader
category: productivity
summary: PDF viewer and annotator with optional cloud, signing, and sharing features.
vendor: Adobe
website: https://www.adobe.com/acrobat/pdf-reader.html
updated: '2026-12-06'
updated_utc: '2026-12-06T21:18:35Z'
supported_os:
- name: Windows
  scope: Desktop app; feature and version support follow the linked vendor requirements.
  source: https://helpx.adobe.com/reader/desktop/system-requirements.html
- name: macOS
  scope: Desktop app; feature and version support follow the linked vendor requirements.
  source: https://helpx.adobe.com/reader/desktop/system-requirements.html
- name: Android
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://helpx.adobe.com/reader/desktop/system-requirements.html
- name: iOS
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://helpx.adobe.com/reader/desktop/system-requirements.html
indicators:
  binaries:
  - value: AcroRd32.exe
    role: Windows application process
    source: https://helpx.adobe.com/acrobat/kb/cant-view-pdf-web.html
  paths:
  - value: C:\Program Files (x86)\Adobe\Acrobat Reader\Reader\
    role: Documented Windows application directory
    source: https://helpx.adobe.com/acrobat/kb/cant-view-pdf-web.html
  domains: []
  certificates: []
platform_indicators:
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
---

# Adobe Acrobat Reader

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:adobe:acrobat_reader:*:*:*:*:*:*:*:*`, `cpe:2.3:a:adobe:acrobat_reader_dc:*:*:*:*:*:*:*:*`, `cpe:2.3:a:adobe:acrobat_reader_2017:*:*:*:*:*:*:*:*`, `cpe:2.3:a:adobe:reader:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Adobe+Acrobat+Reader). Reader and Reader DC product families are included; paid Acrobat is excluded.

## Application brief

[Adobe Acrobat Reader](https://www.adobe.com/acrobat/pdf-reader.html) is pDF viewer and annotator with optional cloud, signing, and sharing features. It handles document content, forms, links, and optional Adobe account services. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `AcroRd32.exe` on Windows. [Review the source](https://helpx.adobe.com/acrobat/kb/cant-view-pdf-web.html) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files (x86)\Adobe\Acrobat Reader\Reader\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

[Adobe’s macOS deployment guide](https://www.adobe.com/devnet-docs/acrobatetk/tools/AdminGuide_Mac/macintosh_deployment.html) (First party) gives `/Applications/Adobe Acrobat Reader.app` as the Continuous-track bundle. A [third-party endpoint report](https://www.lightroomqueen.com/community/threads/still-trying-to-remove-rosetta-versions-from-mac.55175/) identifies `AdobeReader` at `/Applications/Adobe Acrobat Reader.app/Contents/MacOS/AdobeReader` for build 24.002.21005. This path may change with installation track or relocation; verify the observed executable, bundle ID, and Adobe signature.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Adobe** brand. The [official product site](https://www.adobe.com/acrobat/pdf-reader.html) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Untrusted PDFs and externally shared documents create parser and confidentiality exposure. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: PDF content, form fields, annotations, account identifiers, and shared files. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 57.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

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
| [CVE-2020-9713](https://nvd.nist.gov/vuln/detail/CVE-2020-9713) | 2026-06-23 | Adobe Acrobat and Reader versions 2020.009.20074 and earlier, 2020.001.30002, 2017.011.30171 and earlier, and 2015.006.30523 and earlier are affected by an out-of-bounds read vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires… | 5.5 (v3.1, MEDIUM) |
| [CVE-2020-9711](https://nvd.nist.gov/vuln/detail/CVE-2020-9711) | 2026-06-23 | Acrobat Reader versions 2020.009.20074, 2020.001.30002, 2017.011.30171, 2015.006.30523 and earlier are affected by an out-of-bounds read vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim… | 5.5 (v3.1, MEDIUM) |
| [CVE-2020-9695](https://nvd.nist.gov/vuln/detail/CVE-2020-9695) | 2026-06-23 | Acrobat Reader versions 2020.009.20074, 2020.001.30002, 2017.011.30171, 2015.006.30523 and earlier are affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47965](https://nvd.nist.gov/vuln/detail/CVE-2026-47965) | 2026-06-12 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47961](https://nvd.nist.gov/vuln/detail/CVE-2026-47961) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by an out-of-bounds read vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-47959](https://nvd.nist.gov/vuln/detail/CVE-2026-47959) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by a Stack-based Buffer Overflow vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47955](https://nvd.nist.gov/vuln/detail/CVE-2026-47955) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47952](https://nvd.nist.gov/vuln/detail/CVE-2026-47952) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by a Heap-based Buffer Overflow vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47937](https://nvd.nist.gov/vuln/detail/CVE-2026-47937) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by an Uncontrolled Search Path Element vulnerability that could result in arbitrary code execution in the context of the current user. An attacker with high privileges could exploit this vulnerability to execute arbitrary code. Exploitation of this issue requires user interaction… | 7.7 (v3.1, HIGH) |
| [CVE-2026-47926](https://nvd.nist.gov/vuln/detail/CVE-2026-47926) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by an out-of-bounds read vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-47925](https://nvd.nist.gov/vuln/detail/CVE-2026-47925) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by an Integer Overflow or Wraparound vulnerability that could result in an application denial-of-service. An attacker could exploit this vulnerability to crash the application, leading to a denial-of-service condition. Exploitation of this issue requires user interaction in that… | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-47924](https://nvd.nist.gov/vuln/detail/CVE-2026-47924) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by a Use After Free vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-47923](https://nvd.nist.gov/vuln/detail/CVE-2026-47923) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by an out-of-bounds read vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-47921](https://nvd.nist.gov/vuln/detail/CVE-2026-47921) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47920](https://nvd.nist.gov/vuln/detail/CVE-2026-47920) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47919](https://nvd.nist.gov/vuln/detail/CVE-2026-47919) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47918](https://nvd.nist.gov/vuln/detail/CVE-2026-47918) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47917](https://nvd.nist.gov/vuln/detail/CVE-2026-47917) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47916](https://nvd.nist.gov/vuln/detail/CVE-2026-47916) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47915](https://nvd.nist.gov/vuln/detail/CVE-2026-47915) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47914](https://nvd.nist.gov/vuln/detail/CVE-2026-47914) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47913](https://nvd.nist.gov/vuln/detail/CVE-2026-47913) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47912](https://nvd.nist.gov/vuln/detail/CVE-2026-47912) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by a Use After Free vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47911](https://nvd.nist.gov/vuln/detail/CVE-2026-47911) | 2026-06-09 | Acrobat Reader versions 24.001.30365, 26.001.21651 and earlier are affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [Security update available for Adobe Acrobat Reader | APSB26-141](https://helpx.adobe.com/uk/security/products/acrobat/apsb26-141.html) — 2026-09-08 UTC. Adobe published a security update for Acrobat Reader; assess the installed edition and version against the bulletin before assigning exposure.
