---
title: BeyondTrust Privileged Remote Access
slug: beyondtrust-privileged-remote-access
vendor: BeyondTrust Corporation
website: https://www.beyondtrust.com/privileged-remote-access
summary: Privileged vendor and administrator remote access broker with tenant-bound Jump Clients.
category: rmm
supported_os:
- name: Windows
  scope: Persistent or on-demand PRA Jump Client, including Windows Server Core.
  source: https://docs.beyondtrust.com/pra/docs/deploy
  source_party: first-party
- name: macOS
  scope: Tenant-generated PRA Jump Client DMG for Mac endpoints.
  source: https://docs.beyondtrust.com/pra/v25.3/docs/deploy
  source_party: first-party
- name: Linux
  scope: Tenant-generated PRA Jump Client installer with operator-selected install directory.
  source: https://docs.beyondtrust.com/pra/docs/jump-clients-1
  source_party: first-party
indicators:
  binaries:
  - value: sra-scc.exe
    role: PRA Windows Jump Client process named in vendor deployment checks; shared with Remote Support
      product family.
    source: https://docs.beyondtrust.com/pra/docs/deploy
    source_party: first-party
  paths:
  - value: C:\ProgramData\sra-scc-
    role: Prefix of tenant/UID-specific PRA Jump Client settings directories; do not treat as an exact
      installation folder.
    source: https://docs.beyondtrust.com/pra/docs/jump-clients-1
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research:
- title: 'BT26-03: Remote Support and Privileged Remote Access vulnerabilities'
  url: https://www.beyondtrust.com/trust-center/security-advisories/bt26-03
  published_utc: '2026-07-06'
  scope_note: 'Publisher advisory: PRA appliance/server CVEs 40138, 40140 and 40141; CVE-40139 is Remote
    Support only.'
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:beyondtrust:privileged_remote_access:23.2.1:*:*:*:*:*:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=BeyondTrust%20Privileged%20Remote%20Access
  scope_note: The NVD identifier names PRA version 23.2.1 and is not a universal current-version mapping.
    The CVEs below are separately confirmed by the publisher for PRA through 25.3.2 and concern appliance/server
    components, not the Jump Client.
cve_snapshot:
  checked_utc: '2026-12-07T17:00:34Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves:
  - id: CVE-2026-40138
    published_utc: '2026-07-06'
    summary: Pre-authentication authentication-validation flaw may bypass appliance access controls under
      a specific configuration; PRA 25.3.2 and earlier.
    score: 9.2
    score_version: '4.0'
    severity: Critical
    evidence_url: https://www.beyondtrust.com/trust-center/security-advisories/bt26-03
    scope_note: PRA appliance/server, not Jump Client.
  - id: CVE-2026-40140
    published_utc: '2026-07-06'
    summary: Unauthenticated network input can cause PRA appliance denial of service; PRA 25.3.2 and earlier.
    score: 8.7
    score_version: '4.0'
    severity: High
    evidence_url: https://www.beyondtrust.com/trust-center/security-advisories/bt26-03
    scope_note: PRA appliance/server, not Jump Client.
  - id: CVE-2026-40141
    published_utc: '2026-07-06'
    summary: Authenticated web-component input handling may expose unintended data or resources under
      specific permissions; PRA 25.3.2 and earlier.
    score: 8.5
    score_version: '4.0'
    severity: High
    evidence_url: https://www.beyondtrust.com/trust-center/security-advisories/bt26-03
    scope_note: PRA appliance/server, not Jump Client.
  cve_basis: vendor-advisory
updated: '2026-12-07'
updated_utc: '2026-12-07T17:00:34Z'
---

# BeyondTrust Privileged Remote Access

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:beyondtrust:privileged_remote_access:23.2.1:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=BeyondTrust%20Privileged%20Remote%20Access). The NVD identifier names PRA version 23.2.1 and is not a universal current-version mapping. The CVEs below are separately confirmed by the publisher for PRA through 25.3.2 and concern appliance/server components, not the Jump Client.

## Application brief

BeyondTrust Privileged Remote Access (PRA) brokers privileged administrator and third-party vendor sessions through a tenant-specific B Series appliance or cloud service. Persistent Jump Clients enroll endpoints for unattended access and are governed by Jump Groups, permissions and session policy. PRA is a distinct licensed product from BeyondTrust Remote Support, even though both can use the `sra-scc.exe` client family.

## Endpoint footprint

The PRA deployment guide explicitly checks for `sra-scc.exe` on Windows and an uninstall display name containing “Privileged Remote Access Jump Client” plus the appliance hostname. A `C:\ProgramData\sra-scc-...` settings directory includes a unique ID and is context only, not a fixed executable path. Linux installers accept `--install-dir`, so no universal Linux agent path is asserted. The macOS DMG is tenant-generated; its installed process basename and bundle path were not verified, leaving a Mac detection gap.

## Operating system support

- **Windows:** Persistent or on-demand PRA Jump Client, including Windows Server Core. ([first-party](https://docs.beyondtrust.com/pra/docs/deploy)).
- **macOS:** Tenant-generated PRA Jump Client DMG for Mac endpoints. ([first-party](https://docs.beyondtrust.com/pra/v25.3/docs/deploy)).
- **Linux:** Tenant-generated PRA Jump Client installer with operator-selected install directory. ([first-party](https://docs.beyondtrust.com/pra/docs/jump-clients-1)).

## Network telemetry

Each Jump Client connects to its configured PRA B Series appliance or cloud tenant, typically over TLS on 443; the exact hostname is organization-specific. A shared `beyondtrust.com` hostname is not reliable endpoint-session evidence. Correlate the Windows process with the PRA uninstall display name, appliance FQDN, Jump Group and session audit trail.

## Signing certificates

No product-specific current Windows signer subject, Mac Team ID or leaf certificate fingerprint was independently established for PRA Jump Clients. Because Remote Support shares an executable family, signer or basename alone cannot attribute the licensed product.

## Company and iconography

BeyondTrust Corporation is a U.S. identity-security publisher. Its PRA materials use the purple BeyondTrust brand and product-specific Privileged Remote Access name; older Bomgar naming may still appear in client internals. A precise legal-entity founding year was not established in this review.

## Analyst notes

PRA and Remote Support require separate licensing and appliance version attribution. A `sra-scc.exe` hit is a presence lead only; use the installed display name and tenant host to distinguish PRA. The July 2026 advisory concerns the appliance/server surface, not a demonstrated Jump Client binary flaw.

## TPRM intake considerations

Request the vendor and contractor access inventory, appliance/cloud tenancy, SSO/MFA, identity federation, approval/JIT access, Jump Group permissions, session recording and export, file transfer/clipboard, secrets handling, appliance patch SLA, data residency, logging retention, support access, third-party subcontractors and breach-notification commitments.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 3.** The publisher's linked advisories assign these CVE IDs in the 2026-06-07 through 2026-12-07 UTC publication window; checked 2026-12-07T17:00:34Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-40141](https://www.beyondtrust.com/trust-center/security-advisories/bt26-03) | 2026-07-06 | Authenticated web-component input handling may expose unintended data or resources under specific permissions; PRA 25.3.2 and earlier. [Vendor confirmation](https://www.beyondtrust.com/trust-center/security-advisories/bt26-03) | 8.5 (v4.0, High) |
| [CVE-2026-40140](https://www.beyondtrust.com/trust-center/security-advisories/bt26-03) | 2026-07-06 | Unauthenticated network input can cause PRA appliance denial of service; PRA 25.3.2 and earlier. [Vendor confirmation](https://www.beyondtrust.com/trust-center/security-advisories/bt26-03) | 8.7 (v4.0, High) |
| [CVE-2026-40138](https://www.beyondtrust.com/trust-center/security-advisories/bt26-03) | 2026-07-06 | Pre-authentication authentication-validation flaw may bypass appliance access controls under a specific configuration; PRA 25.3.2 and earlier. [Vendor confirmation](https://www.beyondtrust.com/trust-center/security-advisories/bt26-03) | 9.2 (v4.0, Critical) |

## Threat intelligence and security research

The publisher’s [BT26-03 advisory](https://www.beyondtrust.com/trust-center/security-advisories/bt26-03), issued 2026-07-06, identifies PRA appliance/server authentication, availability and web-component flaws. The advisory says the findings were internal and remediated before known exploitation. The Remote Support-only CVE-2026-40139 is excluded from this PRA table.

## Sources and credits

- [PRA Jump Client deployment and process check](https://docs.beyondtrust.com/pra/docs/deploy) (first-party)
- [PRA Jump Client settings and Linux install options](https://docs.beyondtrust.com/pra/docs/jump-clients-1) (first-party)
- [PRA Mac DMG deployment](https://docs.beyondtrust.com/pra/v25.3/docs/deploy) (first-party)
- [BeyondTrust BT26-03 advisory](https://www.beyondtrust.com/trust-center/security-advisories/bt26-03) (first-party)
- [BeyondTrust legal entity terms](https://www.beyondtrust.com/eula) (first-party)
