---
title: Microsoft Word
slug: microsoft-word
category: productivity
summary: Microsoft 365 word processor for documents, templates, comments, and collaboration.
vendor: Microsoft
website: https://www.microsoft.com/microsoft-365/word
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
  - value: WINWORD.EXE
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
    - value: Microsoft Word
      role: macOS application executable observed in a product-specific crash report
      source: https://learn.microsoft.com/en-us/answers/questions/5733355/just-installed-microsoft-365-on-mac-ms-word-excel
      source_party: third-party
    paths:
    - value: /Applications/Microsoft Word.app/Contents/MacOS/Microsoft Word
      role: macOS application executable path observed in a product-specific crash report
      source: https://learn.microsoft.com/en-us/answers/questions/5733355/just-installed-microsoft-365-on-mac-ms-word-excel
      source_party: third-party
recent_research: []
---

# Microsoft Word

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:microsoft:word:*:*:*:*:*:*:*:*`, `cpe:2.3:a:microsoft:word_for_mac:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Word). The reviewed NVD application family identifies Microsoft Word; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[Microsoft Word](https://www.microsoft.com/microsoft-365/word) is microsoft 365 word processor for documents, templates, comments, and collaboration. Its desktop process opens document content and may authenticate to OneDrive or SharePoint for coauthoring and autosave. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `WINWORD.EXE` on Windows. [Review the source](https://support.microsoft.com/en-au/office/lifecycle/command-line-switches-for-microsoft-office-products) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files\Microsoft Office\root\Office16\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

For macOS, a [product-specific crash report in Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5733355/just-installed-microsoft-365-on-mac-ms-word-excel) (Third party, user-submitted evidence) records the `Microsoft Word` process at `/Applications/Microsoft Word.app/Contents/MacOS/Microsoft Word`. [Microsoft's deployment guide](https://learn.microsoft.com/en-us/microsoft-365-apps/mac/deploy-mac-app-store) (First party) confirms a Mac App Store distribution. The path is an observed installation example, not a guarantee for every package or version; validate the bundle identity and signature on the endpoint.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Microsoft** brand. The [official product site](https://www.microsoft.com/microsoft-365/word) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Macros, add-ins, and shared documents create data exposure and execution risk if controls are weak. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Document text, comments, metadata, credentials, and cloud sharing settings. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 67.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-83951](https://nvd.nist.gov/vuln/detail/CVE-2026-83951) | 2026-09-08 | Buffer over-read in Microsoft Office Word allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-83949](https://nvd.nist.gov/vuln/detail/CVE-2026-83949) | 2026-09-08 | Buffer over-read in Microsoft Office Word allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-80090](https://nvd.nist.gov/vuln/detail/CVE-2026-80090) | 2026-09-08 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-80085](https://nvd.nist.gov/vuln/detail/CVE-2026-80085) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-80080](https://nvd.nist.gov/vuln/detail/CVE-2026-80080) | 2026-09-08 | Double free in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-80079](https://nvd.nist.gov/vuln/detail/CVE-2026-80079) | 2026-09-08 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-78525](https://nvd.nist.gov/vuln/detail/CVE-2026-78525) | 2026-09-08 | Use after free in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-78522](https://nvd.nist.gov/vuln/detail/CVE-2026-78522) | 2026-09-08 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-78521](https://nvd.nist.gov/vuln/detail/CVE-2026-78521) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-78520](https://nvd.nist.gov/vuln/detail/CVE-2026-78520) | 2026-09-08 | Out-of-bounds read in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-78517](https://nvd.nist.gov/vuln/detail/CVE-2026-78517) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-78514](https://nvd.nist.gov/vuln/detail/CVE-2026-78514) | 2026-09-08 | Use after free in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-78512](https://nvd.nist.gov/vuln/detail/CVE-2026-78512) | 2026-09-08 | Numeric truncation error in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-78511](https://nvd.nist.gov/vuln/detail/CVE-2026-78511) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-78509](https://nvd.nist.gov/vuln/detail/CVE-2026-78509) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. | 9.8 (v3.1, CRITICAL) |
| [CVE-2026-78506](https://nvd.nist.gov/vuln/detail/CVE-2026-78506) | 2026-09-08 | Improper null termination in Microsoft Office Word allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-78504](https://nvd.nist.gov/vuln/detail/CVE-2026-78504) | 2026-09-08 | Stack-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-78503](https://nvd.nist.gov/vuln/detail/CVE-2026-78503) | 2026-09-08 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-78502](https://nvd.nist.gov/vuln/detail/CVE-2026-78502) | 2026-09-08 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-77911](https://nvd.nist.gov/vuln/detail/CVE-2026-77911) | 2026-09-08 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-77901](https://nvd.nist.gov/vuln/detail/CVE-2026-77901) | 2026-09-08 | Null pointer dereference in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-72976](https://nvd.nist.gov/vuln/detail/CVE-2026-72976) | 2026-09-08 | Out-of-bounds read in Microsoft Office Word allows an authorized attacker to disclose information locally. | 5.0 (v3.1, MEDIUM) |
| [CVE-2026-72973](https://nvd.nist.gov/vuln/detail/CVE-2026-72973) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-72972](https://nvd.nist.gov/vuln/detail/CVE-2026-72972) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-69764](https://nvd.nist.gov/vuln/detail/CVE-2026-69764) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-69759](https://nvd.nist.gov/vuln/detail/CVE-2026-69759) | 2026-09-08 | Stack-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-69734](https://nvd.nist.gov/vuln/detail/CVE-2026-69734) | 2026-09-08 | Integer overflow or wraparound in Microsoft Office Word allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-69722](https://nvd.nist.gov/vuln/detail/CVE-2026-69722) | 2026-09-08 | Stack-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-69719](https://nvd.nist.gov/vuln/detail/CVE-2026-69719) | 2026-09-08 | Buffer over-read in Microsoft Office Word allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-69686](https://nvd.nist.gov/vuln/detail/CVE-2026-69686) | 2026-09-08 | Stack-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-69671](https://nvd.nist.gov/vuln/detail/CVE-2026-69671) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-69556](https://nvd.nist.gov/vuln/detail/CVE-2026-69556) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-70105](https://nvd.nist.gov/vuln/detail/CVE-2026-70105) | 2026-08-20 | Improper input validation in Microsoft Office Word allows an unauthorized attacker to disclose information over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-70318](https://nvd.nist.gov/vuln/detail/CVE-2026-70318) | 2026-08-11 | Improper input validation in Microsoft Office Excel allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-70311](https://nvd.nist.gov/vuln/detail/CVE-2026-70311) | 2026-08-11 | Use after free in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-70310](https://nvd.nist.gov/vuln/detail/CVE-2026-70310) | 2026-08-11 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-66810](https://nvd.nist.gov/vuln/detail/CVE-2026-66810) | 2026-08-11 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-66809](https://nvd.nist.gov/vuln/detail/CVE-2026-66809) | 2026-08-11 | Out-of-bounds read in Microsoft Office allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-66806](https://nvd.nist.gov/vuln/detail/CVE-2026-66806) | 2026-08-11 | Off-by-one error in Microsoft Office Word allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-64917](https://nvd.nist.gov/vuln/detail/CVE-2026-64917) | 2026-08-11 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-64915](https://nvd.nist.gov/vuln/detail/CVE-2026-64915) | 2026-08-11 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-64907](https://nvd.nist.gov/vuln/detail/CVE-2026-64907) | 2026-08-11 | Stack-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-64905](https://nvd.nist.gov/vuln/detail/CVE-2026-64905) | 2026-08-11 | Buffer over-read in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-63531](https://nvd.nist.gov/vuln/detail/CVE-2026-63531) | 2026-08-11 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-63530](https://nvd.nist.gov/vuln/detail/CVE-2026-63530) | 2026-08-11 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-63528](https://nvd.nist.gov/vuln/detail/CVE-2026-63528) | 2026-08-11 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-63527](https://nvd.nist.gov/vuln/detail/CVE-2026-63527) | 2026-08-11 | Stack-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-63525](https://nvd.nist.gov/vuln/detail/CVE-2026-63525) | 2026-08-11 | Numeric truncation error in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-63521](https://nvd.nist.gov/vuln/detail/CVE-2026-63521) | 2026-08-11 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-63518](https://nvd.nist.gov/vuln/detail/CVE-2026-63518) | 2026-08-11 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55142](https://nvd.nist.gov/vuln/detail/CVE-2026-55142) | 2026-07-14 | Numeric truncation error in Microsoft Office Word allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-55134](https://nvd.nist.gov/vuln/detail/CVE-2026-55134) | 2026-07-14 | Stack-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55132](https://nvd.nist.gov/vuln/detail/CVE-2026-55132) | 2026-07-14 | Double free in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55130](https://nvd.nist.gov/vuln/detail/CVE-2026-55130) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55128](https://nvd.nist.gov/vuln/detail/CVE-2026-55128) | 2026-07-14 | Use after free in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55127](https://nvd.nist.gov/vuln/detail/CVE-2026-55127) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55124](https://nvd.nist.gov/vuln/detail/CVE-2026-55124) | 2026-07-14 | Improper validation of specified type of input in Microsoft Office Word allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-55055](https://nvd.nist.gov/vuln/detail/CVE-2026-55055) | 2026-07-14 | Stack-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55050](https://nvd.nist.gov/vuln/detail/CVE-2026-55050) | 2026-07-14 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-55038](https://nvd.nist.gov/vuln/detail/CVE-2026-55038) | 2026-07-14 | Stack-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55033](https://nvd.nist.gov/vuln/detail/CVE-2026-55033) | 2026-07-14 | Integer overflow or wraparound in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55032](https://nvd.nist.gov/vuln/detail/CVE-2026-55032) | 2026-07-14 | Use after free in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-45649](https://nvd.nist.gov/vuln/detail/CVE-2026-45649) | 2026-06-09 | Improper access control in Office for Android allows an unauthorized attacker to perform spoofing locally. | 7.1 (v3.1, HIGH) |
| [CVE-2026-45471](https://nvd.nist.gov/vuln/detail/CVE-2026-45471) | 2026-06-09 | Untrusted pointer dereference in Microsoft Office Word allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-45458](https://nvd.nist.gov/vuln/detail/CVE-2026-45458) | 2026-06-09 | Use after free in Microsoft Office allows an unauthorized attacker to execute code locally. | 8.4 (v3.1, HIGH) |
| [CVE-2026-44812](https://nvd.nist.gov/vuln/detail/CVE-2026-44812) | 2026-06-09 | Integer overflow or wraparound in Windows Win32K - GRFX allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-44803](https://nvd.nist.gov/vuln/detail/CVE-2026-44803) | 2026-06-09 | Integer overflow or wraparound in Windows Win32K - GRFX allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
