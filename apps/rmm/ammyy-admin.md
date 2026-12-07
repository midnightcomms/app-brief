---
title: Ammyy Admin
slug: ammyy-admin
vendor: Ammyy Inc.
website: https://www.ammyy.com/
summary: Portable Windows remote desktop and support client with optional unattended service mode.
category: rmm
supported_os:
- name: Windows
  scope: Attended remote desktop client and optional unattended Windows service.
  source: https://www.ammyy.com/en/admin_unattended.html
  source_party: first-party
indicators:
  binaries:
  - value: AMMYY_Admin.exe
    role: Portable Windows remote desktop executable named by the publisher in its removal guidance.
    source: https://www.ammyy.com/en/admin_faq.html
    source_party: first-party
  - value: AA_v3.exe
    role: Historical version-three download filename; do not assume the current build retains it.
    source: https://lolrmm.io/tools/ammyy-admin/
    source_party: third-party
    detect: false
  paths: []
  domains:
  - value: ammyy.com
    role: Publisher website and download domain, not proof of an active remote session.
    source: https://www.ammyy.com/en/downloads.html
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ammyy%20Admin
  scope_note: A precise current Ammyy Admin application CPE was not established; the NVD API was rate
    limited during this batch.
cve_snapshot:
  checked_utc: '2026-12-07T16:57:29Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T16:57:29Z'
---

# Ammyy Admin

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ammyy%20Admin). A precise current Ammyy Admin application CPE was not established; the NVD API was rate limited during this batch.

## Application brief

Ammyy Admin connects a support operator to a Windows desktop by ID or direct TCP. It can be run as a portable executable for attended support or installed as a Windows service for access before sign-in. The vendor also offers an Ammyy Router that can be operated separately; router installation and the desktop executable are different roles.

## Endpoint footprint

The publisher explicitly names `AMMYY_Admin.exe` in its uninstall FAQ and documents adding or removing a service for unattended administration. The `AA_v3.exe` filename is a historical LOLRMM lead. Because the client is portable, its execution directory is user-chosen; no default install folder is asserted. Linux and macOS desktop clients were not verified; the vendor’s separate Linux router is not a Linux endpoint client.

## Operating system support

- **Windows:** Attended remote desktop client and optional unattended Windows service. ([first-party](https://www.ammyy.com/en/admin_unattended.html)).

## Network telemetry

The product supports direct TCP and Ammyy Router mediated connections. The destination can be a customer-operated router or a peer, so `ammyy.com` is only a publisher/download context lead. Correlate `AMMYY_Admin.exe` with service configuration, remote peer address, session start, and user approval rather than treating a vendor-domain request as a remote-control session.

## Signing certificates

A current product-specific Authenticode signer or leaf certificate was not established. Inspect the exact downloaded build and record signer, timestamp and certificate chain locally; portable or customized copies may vary.

## Company and iconography

The publisher identifies itself as Ammyy Inc. on its security-abuse guidance. Its desktop branding uses the Ammyy Admin name and red/orange iconography visible on the official site. A defensible incorporation year and country of origin for this exact entity were not established in this pass.

## Analyst notes

The same executable can be operator-side or host-side. Distinguish a one-time attended support session from a persistent service, and inspect service creation, access passwords and remote IDs. Historical scam use does not make all installations malicious.

## TPRM intake considerations

Request operator identity and MFA controls, unattended-access policy, service inventory, consent records, session logging, file-transfer policy, router hosting and data residency, encryption design, patch cadence, software distribution and incident-response contacts. Assess portable execution and customized router deployment separately.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T16:57:29Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security story published in the six-month window was verified. The vendor warns about impersonation and remote-support scams in a standing abuse notice, which is context rather than a newly published finding ([vendor notice](https://www.ammyy.com/en/admin_mu.html)).

## Sources and credits

- [Vendor Windows service instructions](https://www.ammyy.com/en/admin_unattended.html) (first-party)
- [Vendor FAQ and executable name](https://www.ammyy.com/en/admin_faq.html) (first-party)
- [Vendor abuse guidance](https://www.ammyy.com/en/admin_mu.html) (first-party)
- [LOLRMM Ammyy Admin record](https://lolrmm.io/tools/ammyy-admin/) (third-party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (third-party)
