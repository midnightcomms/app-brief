---
title: NTRsupport Pro
slug: ntrsupport-pro
vendor: NTRglobal
website: https://www.ntrsupport.jp/
summary: Historical portable Windows technician widget for attended NTRglobal remote support, with optional connected-computer access.
category: rmm
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Historical self-contained NTRsupport Pro technician executable; a supported current release was not established.
  source: https://www.prnewswire.com/news-releases/ntrsupport-pro-remote-support-for-individual-it-pros-and-small-business-earns-product-of-the-year-award-91581879.html
  source_party: first-party
indicators:
  binaries:
  - value: NTRsupportPro_EN.exe
    role: Historical portable Windows NTRsupport Pro executable/download filename; product and language variant matter.
    source: https://ntrsupport.en.softonic.com/
    source_party: third-party
  paths: []
  domains:
  - value: ntrsupport.com
    role: Historical support-session domain family; not independently tied to every portable executable build.
    source: https://misp-galaxy.org/rmm-tool/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NTRsupport%20Pro
  scope_note: No exact NTRsupport Pro portable-client CPE was verified; NTR Cloud and Installable RC are separate variants.
cve_snapshot:
  checked_utc: '2026-12-10T13:09:02Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# NTRsupport Pro

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NTRsupport%20Pro). No exact NTRsupport Pro portable-client CPE verified; other NTRglobal products are separate.

## Application brief

NTRsupport Pro was NTRglobal's lightweight remote-support product for individual technicians and small businesses. A [company-issued 2010 product release](https://www.prnewswire.com/news-releases/ntrsupport-pro-remote-support-for-individual-it-pros-and-small-business-earns-product-of-the-year-award-91581879.html) says the technician executable could run from removable media without installation. It supported attended sessions initiated by invitation or access code and optional access to computers registered for Stay Connected. [Independent contemporary reporting](https://www.eweek.com/small-business/ntrglobal-announces-remote-support-solution/) corroborates the self-contained Windows widget. The LOLRMM record calls the entry “NTR Remote” and lists the Pro executable; this brief uses the actual product name rather than the generic source label.

## Endpoint footprint

The portable Windows download has been observed as `NTRsupportPro_EN.exe` with a [sample hash and filename recorded by Softonic](https://ntrsupport.en.softonic.com/). Because the product was designed to run without installing, no universal `Program Files` directory or persistent service should be inferred for this Pro executable. The separate `installablerc.exe` service under `NTRsupport Installable RC` belongs to a different component, [observed independently](https://www.shouldiremoveit.com/ntrsupport-installable-rc-129457-program.aspx), and is excluded from this card's detections. No product-scoped native macOS or Linux Pro executable was verified.

## Operating system support

- **Windows:** Historical portable technician widget ([NTRglobal-issued product release](https://www.prnewswire.com/news-releases/ntrsupport-pro-remote-support-for-individual-it-pros-and-small-business-earns-product-of-the-year-award-91581879.html); first party).

## Network telemetry

The historical product used an internet-mediated support session, but a stable endpoint hostname, region, or transport mapping for `NTRsupportPro_EN.exe` was not verified. A source catalog lists `*.ntrsupport.com`; treat that as context because tenant region and product variant are unresolved. Correlate any DNS or proxy activity with the executable's hash, process tree, support ticket, and technician identity.

## Signing certificates

A historical customer guide shows **NET TRANSMIT & RECEIVE, S.L.** as the publisher in a Windows security prompt for an `NTRSupport_42477.exe` session launcher. That is [evidence for that separate launcher](https://www.cstnet.co.jp/archi/support/data/dsa_manual.pdf#page=8), not a verified signer of `NTRsupportPro_EN.exe`. The Pro executable's certificate and signer remain **not established**.

## Company and iconography

An [NTRglobal corporate press release](https://www.ntrsupport.jp/docs/Press_Release_Billing_Capabilities_en.pdf#page=2) says the company was founded in **2000** and headquartered in **Barcelona, Spain**. Its historic logo used three interlocking colored shapes next to the NTRglobal wordmark on that document. ASG [acquired NTRglobal in 2012](https://www.newswiretoday.com/news/109458/ASG-Software-Solutions-Acquires-Cloud-Based-Remote-Support-Software-Firm-NTRglobal/); that corporate transaction does not imply the old Pro executable is supported today.

## Analyst notes

The portable binary may run from a user folder, download directory, or USB device. A fixed installation path would be misleading. Verify hash, version, signature, process lineage, user, support ticket, destination, and whether the observed file is the technician widget or a customer session launcher. Do not merge NTRsupport Pro with NTR Cloud or Installable RC indicators.

## TPRM intake considerations

No current NTRsupport Pro support lifecycle was established. A new vendor intake should require a current vendor/legal entity, supported release, update and signature chain, technician MFA, session consent, unattended-access policy, audit export, data-transfer rules, and deletion commitments. A historical finding should be checked for retained technician credentials and portable copies that bypass normal software inventory.

**Intake evidence requests**

- Provide the exact portable executable hash, version, Authenticode chain, and source of download.
- Document technician account controls, attended consent, Stay Connected enrollment, and session logs.
- Identify connection endpoints, encryption, regional hosting, and file-transfer handling.
- Show offboarding of portable copies, access accounts, and any separate Installable RC agent.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:09:02Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No NTRsupport Pro-specific malware or security-research article published in the preceding six months was independently verified. Product-generic NTRglobal coverage is not assigned to this binary.

## Sources and credits

- [NTRglobal-issued Pro product release](https://www.prnewswire.com/news-releases/ntrsupport-pro-remote-support-for-individual-it-pros-and-small-business-earns-product-of-the-year-award-91581879.html) (First party)
- [Independent Pro widget description](https://www.eweek.com/small-business/ntrglobal-announces-remote-support-solution/) (Third party)
- [Pro executable filename and sample hash](https://ntrsupport.en.softonic.com/) (Third party)
- [NTRglobal company history and logo](https://www.ntrsupport.jp/docs/Press_Release_Billing_Capabilities_en.pdf#page=2) (First party)
- [LOLRMM NTR Remote source lead](https://lolrmm.io/tools/ntr-remote/) (Third party; alias context)
