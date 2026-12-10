---
title: PC Matic Pro
slug: pc-matic-pro
category: endpoint-security
summary: PC Matic Pro business allowlisting and SuperShield real-time endpoint protection with central management.
vendor: PC Matic
website: https://www.pcmatic.com/pro/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:14:14Z'
supported_os:
- name: Windows
  scope: PC Matic Pro SuperShield for Windows workstation and server.
  source: https://documentation.pcmatic.com/article/172-introduction-to-pc-matic-pro
  source_party: first-party
- name: macOS
  scope: PC Matic Pro Mac client; prevention components differ.
  source: https://documentation.pcmatic.com/article/172-introduction-to-pc-matic-pro
  source_party: first-party
- name: Linux
  scope: PC Matic Pro for supported Linux servers.
  source: https://documentation.pcmatic.com/article/172-introduction-to-pc-matic-pro
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: PCMaticRT.exe
    role: SuperShield real-time protection service executable.
    source: https://documentation.pcmatic.com/article/510-interactive-command-prompt-reference
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files (x86)\PCPitstop\SuperShield\PCMaticRT.exe
    role: First-party Pro diagnostic references exact Windows binary.
    source: https://documentation.pcmatic.com/article/510-interactive-command-prompt-reference
    source_party: first-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths: []
  Linux:
    processes: []
    paths: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PC%20Matic%20Pro
  scope_note: No Pro-edition CPE was verified; PC Matic consumer CPEs cannot establish Pro vulnerability count.
cve_snapshot:
  checked_utc: '2026-12-10T16:11:23Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# PC Matic Pro

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PC%20Matic%20Pro). No Pro-edition CPE was verified; PC Matic consumer CPEs cannot establish Pro vulnerability count.


## Application brief

PC Matic Pro is the business-managed edition using SuperShield allowlisting to block unknown execution until approved. The [publisher introduction](https://documentation.pcmatic.com/article/172-introduction-to-pc-matic-pro) lists Windows, macOS, and many Linux Server distributions; it describes the SuperShield tray state specifically for Windows.

## Endpoint footprint

The [PC Matic Pro command reference](https://documentation.pcmatic.com/article/510-interactive-command-prompt-reference) checks `C:\Program Files (x86)\PCPitstop\SuperShield\PCMaticRT.exe` and names the `PCPitstop Realtime` service. The same engine can appear in PC Matic consumer offerings, so the executable only establishes product-family presence; confirm Pro enrollment in the business portal. No exact current Mac or Linux resident binary was established. Reviewed 2026-12-10T16:11:23Z UTC.

## Operating system support

Windows: PC Matic Pro SuperShield for Windows workstation and server.; macOS: PC Matic Pro Mac client; prevention components differ.; Linux: PC Matic Pro for supported Linux servers.

## Network telemetry

The business console is hosted at `portal.pcmatic.com`, according to the [Pro introduction](https://documentation.pcmatic.com/article/172-introduction-to-pc-matic-pro). That is an administrator web endpoint, not a unique client beacon; confirm agent-initiated network flows before adding a network detector.

## Signing certificates

No current Pro package-specific signer or certificate fingerprint was established. Validate installed SuperShield and platform package signatures.

## Company and iconography

[PC Matic’s company history](https://www.pcmatic.com/news/password_report/Password_Report_Web.pdf#page=19) says PC Matic, Inc. was established in the United States in 1999 as PC Pitstop and developed its cybersecurity product in 2011. The current Pro line uses the green PC Matic shield/wordmark. Verify the exact legal entity in the enterprise agreement.

## Analyst notes

Allowlisting can block legitimate software until a policy decision. Windows engine names are shared with consumer PC Matic, so edition attribution requires portal inventory.

## TPRM intake considerations

**Potential risk.** Default-deny policy affects business continuity and privileged console actions can grant execution. Review emergency approval and rollback processes.

**Questions and evidence to request.** Request Pro tenant and SKU, builds by OS, allowlist workflow and emergency overrides, Mac/Linux package manifests, endpoint telemetry, tenant region, admin MFA/audit, update signing, and offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:11:23Z. This is not a claim of zero vulnerabilities.


## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped threat or vulnerability research story in the six-month window passed this review.
