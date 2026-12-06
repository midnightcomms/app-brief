---
title: Microsoft PowerPoint
slug: microsoft-powerpoint
category: productivity
summary: Microsoft 365 presentation application for slide creation and collaboration.
vendor: Microsoft
website: https://www.microsoft.com/microsoft-365/powerpoint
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
  - value: POWERPNT.EXE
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
    - value: Microsoft PowerPoint
      role: macOS application executable observed in a product-specific crash report
      source: https://learn.microsoft.com/en-us/answers/questions/5211120/microsoft-powerpoint-quit-unexpectedly-error-messa
      source_party: third-party
    paths:
    - value: /Applications/Microsoft PowerPoint.app/Contents/MacOS/Microsoft PowerPoint
      role: macOS application executable path observed in a product-specific crash report
      source: https://learn.microsoft.com/en-us/answers/questions/5211120/microsoft-powerpoint-quit-unexpectedly-error-messa
      source_party: third-party
recent_research: []
---

# Microsoft PowerPoint

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:microsoft:powerpoint:*:*:*:*:*:*:*:*`, `cpe:2.3:a:microsoft:powerpoint_for_mac:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+PowerPoint). The reviewed NVD application family identifies Microsoft PowerPoint; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[Microsoft PowerPoint](https://www.microsoft.com/microsoft-365/powerpoint) is microsoft 365 presentation application for slide creation and collaboration. It opens embedded media and linked content and can synchronize presentations with Microsoft 365 storage. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `POWERPNT.EXE` on Windows. [Review the source](https://support.microsoft.com/en-au/office/lifecycle/command-line-switches-for-microsoft-office-products) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files\Microsoft Office\root\Office16\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

For macOS, a [product-specific crash report in Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5211120/microsoft-powerpoint-quit-unexpectedly-error-messa) (Third party, user-submitted evidence) records the `Microsoft PowerPoint` process at `/Applications/Microsoft PowerPoint.app/Contents/MacOS/Microsoft PowerPoint`. [Microsoft's deployment guide](https://learn.microsoft.com/en-us/microsoft-365-apps/mac/deploy-mac-app-store) (First party) confirms a Mac App Store distribution. The path is an observed installation example, not a guarantee for every package or version; validate the bundle identity and signature on the endpoint.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Microsoft** brand. The [official product site](https://www.microsoft.com/microsoft-365/powerpoint) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Presentations may expose business plans or include linked and embedded content requiring inspection. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Slides, notes, media, comments, and cloud sharing metadata. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 13.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-78513](https://nvd.nist.gov/vuln/detail/CVE-2026-78513) | 2026-09-08 | Out-of-bounds read in Microsoft Office PowerPoint allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-72977](https://nvd.nist.gov/vuln/detail/CVE-2026-72977) | 2026-09-08 | Out-of-bounds read in Microsoft Office PowerPoint allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-72975](https://nvd.nist.gov/vuln/detail/CVE-2026-72975) | 2026-09-08 | Out-of-bounds read in Microsoft Office PowerPoint allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-69797](https://nvd.nist.gov/vuln/detail/CVE-2026-69797) | 2026-09-08 | Use after free in Microsoft Office PowerPoint allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-69767](https://nvd.nist.gov/vuln/detail/CVE-2026-69767) | 2026-09-08 | Use after free in Microsoft Office PowerPoint allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-69678](https://nvd.nist.gov/vuln/detail/CVE-2026-69678) | 2026-09-08 | Use after free in Microsoft Office PowerPoint allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-68809](https://nvd.nist.gov/vuln/detail/CVE-2026-68809) | 2026-08-11 | Incomplete cleanup in Microsoft Office PowerPoint allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-55123](https://nvd.nist.gov/vuln/detail/CVE-2026-55123) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office PowerPoint allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55120](https://nvd.nist.gov/vuln/detail/CVE-2026-55120) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office PowerPoint allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-55043](https://nvd.nist.gov/vuln/detail/CVE-2026-55043) | 2026-07-14 | Heap-based buffer overflow in Microsoft Office PowerPoint allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-45649](https://nvd.nist.gov/vuln/detail/CVE-2026-45649) | 2026-06-09 | Improper access control in Office for Android allows an unauthorized attacker to perform spoofing locally. | 7.1 (v3.1, HIGH) |
| [CVE-2026-44812](https://nvd.nist.gov/vuln/detail/CVE-2026-44812) | 2026-06-09 | Integer overflow or wraparound in Windows Win32K - GRFX allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-44803](https://nvd.nist.gov/vuln/detail/CVE-2026-44803) | 2026-06-09 | Integer overflow or wraparound in Windows Win32K - GRFX allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
