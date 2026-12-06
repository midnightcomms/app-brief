---
title: Microsoft Excel
slug: microsoft-excel
category: productivity
summary: Microsoft 365 spreadsheet application for calculations, analysis, and collaboration.
vendor: Microsoft
website: https://www.microsoft.com/microsoft-365/excel
updated: '2026-12-06'
updated_utc: '2026-12-06T13:48:00Z'
supported_os:
- name: Windows
  scope: Desktop app; feature and version support follow the linked vendor requirements.
  source: https://support.microsoft.com/en-us/office/system-requirements/system-requirements-for-microsoft-365-for-home-use
- name: macOS
  scope: Desktop app; feature and version support follow the linked vendor requirements.
  source: https://support.microsoft.com/en-us/office/system-requirements/system-requirements-for-microsoft-365-for-home-use
- name: Android
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://support.microsoft.com/en-us/office/system-requirements/system-requirements-for-microsoft-365-for-home-use
- name: iOS
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://support.microsoft.com/en-us/office/system-requirements/system-requirements-for-microsoft-365-for-home-use
indicators:
  binaries:
  - value: EXCEL.EXE
    role: Windows application process
    source: https://support.microsoft.com/en-au/office/lifecycle/command-line-switches-for-microsoft-office-products
  paths:
  - value: C:\Program Files\Microsoft Office\root\Office16\
    role: Documented Windows application directory
    source: https://support.microsoft.com/en-au/office/lifecycle/command-line-switches-for-microsoft-office-products
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Microsoft Excel
      role: macOS application executable observed in a product-specific crash report
      source: https://learn.microsoft.com/en-us/answers/questions/5369430/excel-keep-crashing-on-macbook-air-m1-i-reinstalle
      source_party: third-party
    paths:
    - value: /Applications/Microsoft Excel.app/Contents/MacOS/Microsoft Excel
      role: macOS application executable path observed in a product-specific crash report
      source: https://learn.microsoft.com/en-us/answers/questions/5369430/excel-keep-crashing-on-macbook-air-m1-i-reinstalle
      source_party: third-party
recent_research: []
---

# Microsoft Excel

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:microsoft:excel:*:*:*:*:*:*:*:*`, `cpe:2.3:a:microsoft:excel_for_mac:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Excel). The reviewed NVD application family identifies Microsoft Excel; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[Microsoft Excel](https://www.microsoft.com/microsoft-365/excel) is microsoft 365 spreadsheet application for calculations, analysis, and collaboration. Its desktop process handles workbooks, external data connections, add-ins, and cloud coauthoring. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `EXCEL.EXE` on Windows. [Review the source](https://support.microsoft.com/en-au/office/lifecycle/command-line-switches-for-microsoft-office-products) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files\Microsoft Office\root\Office16\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

For macOS, a [product-specific crash report in Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5369430/excel-keep-crashing-on-macbook-air-m1-i-reinstalle) (Third party, user-submitted evidence) records the `Microsoft Excel` process at `/Applications/Microsoft Excel.app/Contents/MacOS/Microsoft Excel`. [Microsoft's deployment guide](https://learn.microsoft.com/en-us/microsoft-365-apps/mac/deploy-mac-app-store) (First party) confirms a Mac App Store distribution. The path is an observed installation example, not a guarantee for every package or version; validate the bundle identity and signature on the endpoint.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Microsoft** brand. The [official product site](https://www.microsoft.com/microsoft-365/excel) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Workbooks can hold sensitive business data and active content; review macros and external connections. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Workbook cells, formulas, external data, comments, and sharing metadata. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 97.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-85875](https://nvd.nist.gov/vuln/detail/CVE-2026-85875) | 2026-09-08 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81960](https://nvd.nist.gov/vuln/detail/CVE-2026-81960) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81959](https://nvd.nist.gov/vuln/detail/CVE-2026-81959) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81958](https://nvd.nist.gov/vuln/detail/CVE-2026-81958) | 2026-09-08 | Use of uninitialized resource in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81957](https://nvd.nist.gov/vuln/detail/CVE-2026-81957) | 2026-09-08 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81956](https://nvd.nist.gov/vuln/detail/CVE-2026-81956) | 2026-09-08 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81954](https://nvd.nist.gov/vuln/detail/CVE-2026-81954) | 2026-09-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81953](https://nvd.nist.gov/vuln/detail/CVE-2026-81953) | 2026-09-08 | Stack-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81951](https://nvd.nist.gov/vuln/detail/CVE-2026-81951) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81950](https://nvd.nist.gov/vuln/detail/CVE-2026-81950) | 2026-09-08 | Double free in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81949](https://nvd.nist.gov/vuln/detail/CVE-2026-81949) | 2026-09-08 | Integer overflow or wraparound in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81948](https://nvd.nist.gov/vuln/detail/CVE-2026-81948) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81947](https://nvd.nist.gov/vuln/detail/CVE-2026-81947) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81401](https://nvd.nist.gov/vuln/detail/CVE-2026-81401) | 2026-09-08 | Access of resource using incompatible type ('type confusion') in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81400](https://nvd.nist.gov/vuln/detail/CVE-2026-81400) | 2026-09-08 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81399](https://nvd.nist.gov/vuln/detail/CVE-2026-81399) | 2026-09-08 | Buffer over-read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81398](https://nvd.nist.gov/vuln/detail/CVE-2026-81398) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81397](https://nvd.nist.gov/vuln/detail/CVE-2026-81397) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81396](https://nvd.nist.gov/vuln/detail/CVE-2026-81396) | 2026-09-08 | Stack-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81395](https://nvd.nist.gov/vuln/detail/CVE-2026-81395) | 2026-09-08 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81394](https://nvd.nist.gov/vuln/detail/CVE-2026-81394) | 2026-09-08 | Exposure of sensitive system information to an unauthorized control sphere in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81393](https://nvd.nist.gov/vuln/detail/CVE-2026-81393) | 2026-09-08 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81392](https://nvd.nist.gov/vuln/detail/CVE-2026-81392) | 2026-09-08 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81391](https://nvd.nist.gov/vuln/detail/CVE-2026-81391) | 2026-09-08 | Use of uninitialized resource in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81390](https://nvd.nist.gov/vuln/detail/CVE-2026-81390) | 2026-09-08 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81389](https://nvd.nist.gov/vuln/detail/CVE-2026-81389) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.0 (v3.1, HIGH) |
| [CVE-2026-81388](https://nvd.nist.gov/vuln/detail/CVE-2026-81388) | 2026-09-08 | Stack-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-81387](https://nvd.nist.gov/vuln/detail/CVE-2026-81387) | 2026-09-08 | Exposure of sensitive system information to an unauthorized control sphere in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-81386](https://nvd.nist.gov/vuln/detail/CVE-2026-81386) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-78518](https://nvd.nist.gov/vuln/detail/CVE-2026-78518) | 2026-09-08 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-70328](https://nvd.nist.gov/vuln/detail/CVE-2026-70328) | 2026-08-11 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-70327](https://nvd.nist.gov/vuln/detail/CVE-2026-70327) | 2026-08-11 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-68817](https://nvd.nist.gov/vuln/detail/CVE-2026-68817) | 2026-08-11 | Stack-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68816](https://nvd.nist.gov/vuln/detail/CVE-2026-68816) | 2026-08-11 | Stack-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68815](https://nvd.nist.gov/vuln/detail/CVE-2026-68815) | 2026-08-11 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68814](https://nvd.nist.gov/vuln/detail/CVE-2026-68814) | 2026-08-11 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68812](https://nvd.nist.gov/vuln/detail/CVE-2026-68812) | 2026-08-11 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68811](https://nvd.nist.gov/vuln/detail/CVE-2026-68811) | 2026-08-11 | Access of resource using incompatible type ('type confusion') in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68810](https://nvd.nist.gov/vuln/detail/CVE-2026-68810) | 2026-08-11 | Untrusted pointer dereference in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68808](https://nvd.nist.gov/vuln/detail/CVE-2026-68808) | 2026-08-11 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-68807](https://nvd.nist.gov/vuln/detail/CVE-2026-68807) | 2026-08-11 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68806](https://nvd.nist.gov/vuln/detail/CVE-2026-68806) | 2026-08-11 | Out-of-bounds write in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68805](https://nvd.nist.gov/vuln/detail/CVE-2026-68805) | 2026-08-11 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68804](https://nvd.nist.gov/vuln/detail/CVE-2026-68804) | 2026-08-11 | Numeric truncation error in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68803](https://nvd.nist.gov/vuln/detail/CVE-2026-68803) | 2026-08-11 | Access of resource using incompatible type ('type confusion') in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68802](https://nvd.nist.gov/vuln/detail/CVE-2026-68802) | 2026-08-11 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-68801](https://nvd.nist.gov/vuln/detail/CVE-2026-68801) | 2026-08-11 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68800](https://nvd.nist.gov/vuln/detail/CVE-2026-68800) | 2026-08-11 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68799](https://nvd.nist.gov/vuln/detail/CVE-2026-68799) | 2026-08-11 | Use of uninitialized resource in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-68797](https://nvd.nist.gov/vuln/detail/CVE-2026-68797) | 2026-08-11 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-68796](https://nvd.nist.gov/vuln/detail/CVE-2026-68796) | 2026-08-11 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68795](https://nvd.nist.gov/vuln/detail/CVE-2026-68795) | 2026-08-11 | Stack-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68794](https://nvd.nist.gov/vuln/detail/CVE-2026-68794) | 2026-08-11 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-68793](https://nvd.nist.gov/vuln/detail/CVE-2026-68793) | 2026-08-11 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-65807](https://nvd.nist.gov/vuln/detail/CVE-2026-65807) | 2026-08-11 | Access of resource using incompatible type ('type confusion') in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-62870](https://nvd.nist.gov/vuln/detail/CVE-2026-62870) | 2026-08-04 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-58618](https://nvd.nist.gov/vuln/detail/CVE-2026-58618) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55949](https://nvd.nist.gov/vuln/detail/CVE-2026-55949) | 2026-07-14 | Use of uninitialized resource in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55948](https://nvd.nist.gov/vuln/detail/CVE-2026-55948) | 2026-07-14 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55947](https://nvd.nist.gov/vuln/detail/CVE-2026-55947) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55899](https://nvd.nist.gov/vuln/detail/CVE-2026-55899) | 2026-07-14 | Stack-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55898](https://nvd.nist.gov/vuln/detail/CVE-2026-55898) | 2026-07-14 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 7.1 (v3.1, HIGH) |
| [CVE-2026-55141](https://nvd.nist.gov/vuln/detail/CVE-2026-55141) | 2026-07-14 | Stack-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55138](https://nvd.nist.gov/vuln/detail/CVE-2026-55138) | 2026-07-14 | Untrusted pointer dereference in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-55137](https://nvd.nist.gov/vuln/detail/CVE-2026-55137) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55136](https://nvd.nist.gov/vuln/detail/CVE-2026-55136) | 2026-07-14 | Untrusted pointer dereference in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55131](https://nvd.nist.gov/vuln/detail/CVE-2026-55131) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55122](https://nvd.nist.gov/vuln/detail/CVE-2026-55122) | 2026-07-14 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 7.1 (v3.1, HIGH) |
| [CVE-2026-55058](https://nvd.nist.gov/vuln/detail/CVE-2026-55058) | 2026-07-14 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55054](https://nvd.nist.gov/vuln/detail/CVE-2026-55054) | 2026-07-14 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-55053](https://nvd.nist.gov/vuln/detail/CVE-2026-55053) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55048](https://nvd.nist.gov/vuln/detail/CVE-2026-55048) | 2026-07-14 | Integer overflow or wraparound in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55046](https://nvd.nist.gov/vuln/detail/CVE-2026-55046) | 2026-07-14 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-55044](https://nvd.nist.gov/vuln/detail/CVE-2026-55044) | 2026-07-14 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55041](https://nvd.nist.gov/vuln/detail/CVE-2026-55041) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55039](https://nvd.nist.gov/vuln/detail/CVE-2026-55039) | 2026-07-14 | Integer underflow (wrap or wraparound) in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55037](https://nvd.nist.gov/vuln/detail/CVE-2026-55037) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55036](https://nvd.nist.gov/vuln/detail/CVE-2026-55036) | 2026-07-14 | Buffer over-read in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55031](https://nvd.nist.gov/vuln/detail/CVE-2026-55031) | 2026-07-14 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55029](https://nvd.nist.gov/vuln/detail/CVE-2026-55029) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55025](https://nvd.nist.gov/vuln/detail/CVE-2026-55025) | 2026-07-14 | Access of resource using incompatible type ('type confusion') in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55024](https://nvd.nist.gov/vuln/detail/CVE-2026-55024) | 2026-07-14 | Access of resource using incompatible type ('type confusion') in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-54988](https://nvd.nist.gov/vuln/detail/CVE-2026-54988) | 2026-07-14 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-50678](https://nvd.nist.gov/vuln/detail/CVE-2026-50678) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 3.3 (v3.1, LOW) |
| [CVE-2026-50675](https://nvd.nist.gov/vuln/detail/CVE-2026-50675) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-50408](https://nvd.nist.gov/vuln/detail/CVE-2026-50408) | 2026-07-14 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-48580](https://nvd.nist.gov/vuln/detail/CVE-2026-48580) | 2026-07-14 | Untrusted pointer dereference in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-45649](https://nvd.nist.gov/vuln/detail/CVE-2026-45649) | 2026-06-09 | Improper access control in Office for Android allows an unauthorized attacker to perform spoofing locally. | 7.1 (v3.1, HIGH) |
| [CVE-2026-45469](https://nvd.nist.gov/vuln/detail/CVE-2026-45469) | 2026-06-09 | Integer underflow (wrap or wraparound) in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-45455](https://nvd.nist.gov/vuln/detail/CVE-2026-45455) | 2026-06-09 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 4.3 (v3.1, MEDIUM) |
| [CVE-2026-44823](https://nvd.nist.gov/vuln/detail/CVE-2026-44823) | 2026-06-09 | Numeric truncation error in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-44822](https://nvd.nist.gov/vuln/detail/CVE-2026-44822) | 2026-06-09 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information over a network. | 8.2 (v3.1, HIGH) |
| [CVE-2026-44820](https://nvd.nist.gov/vuln/detail/CVE-2026-44820) | 2026-06-09 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-44818](https://nvd.nist.gov/vuln/detail/CVE-2026-44818) | 2026-06-09 | Concurrent execution using shared resource with improper synchronization ('race condition') in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.0 (v3.1, HIGH) |
| [CVE-2026-44817](https://nvd.nist.gov/vuln/detail/CVE-2026-44817) | 2026-06-09 | Access of resource using incompatible type ('type confusion') in Microsoft Office Excel allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-44812](https://nvd.nist.gov/vuln/detail/CVE-2026-44812) | 2026-06-09 | Integer overflow or wraparound in Windows Win32K - GRFX allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-44803](https://nvd.nist.gov/vuln/detail/CVE-2026-44803) | 2026-06-09 | Integer overflow or wraparound in Windows Win32K - GRFX allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
