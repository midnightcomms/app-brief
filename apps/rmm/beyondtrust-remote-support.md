---
title: BeyondTrust Remote Support
slug: beyondtrust-remote-support
summary: Remote Support (formerly Bomgar) with attended clients and persistent Jump Clients across desktop operating
  systems.
vendor: BeyondTrust Corporation
website: https://www.beyondtrust.com/products/remote-support
category: rmm
updated: '2026-12-15'
updated_utc: '2026-12-15T20:19:36Z'
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:beyondtrust:remote_support:25.2.3:*:*:*:*:*:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=BeyondTrust+Remote+Support
  scope_note: The mapped CPE is specifically Remote Support 25.2.3, not every current RS release and not the endpoint
    Jump Client alone. The five listed six-month CVEs affect the Remote Support appliance/server; confirm the deployed
    appliance version before using the count.
cve_snapshot:
  checked_utc: '2026-12-07T13:46:30Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves:
  - id: CVE-2026-40138
    published_utc: '2026-07-06'
    summary: Pre-authentication access-control bypass under a specific authentication configuration. Appliance/server-side
      scope; RS 25.3.2 and earlier.
    score: 9.2
    score_version: '4.0'
    severity: Critical
    evidence_url: https://www.beyondtrust.com/trust-center/security-advisories/bt26-03
    scope_note: Appliance/server-side Remote Support issue; not a Jump Client binary vulnerability.
  - id: CVE-2026-40139
    published_utc: '2026-07-06'
    summary: Remote Support pre-authentication access-control bypass under a specific configuration. Appliance/server-side
      scope; RS 25.3.2 and earlier.
    score: 9.2
    score_version: '4.0'
    severity: Critical
    evidence_url: https://www.beyondtrust.com/trust-center/security-advisories/bt26-03
    scope_note: Appliance/server-side Remote Support issue; not a Jump Client binary vulnerability.
  - id: CVE-2026-40140
    published_utc: '2026-07-06'
    summary: Pre-authentication network input flaw can disrupt appliance availability. Appliance/server-side scope;
      RS 25.3.2 and earlier.
    score: 8.7
    score_version: '4.0'
    severity: High
    evidence_url: https://www.beyondtrust.com/trust-center/security-advisories/bt26-03
    scope_note: Appliance/server-side Remote Support issue; not a Jump Client binary vulnerability.
  - id: CVE-2026-40141
    published_utc: '2026-07-06'
    summary: Authenticated web-component flaw can expose unintended resources under specific permissions. Appliance/server-side
      scope; RS 25.3.2 and earlier.
    score: 8.5
    score_version: '4.0'
    severity: High
    evidence_url: https://www.beyondtrust.com/trust-center/security-advisories/bt26-03
    scope_note: Appliance/server-side Remote Support issue; not a Jump Client binary vulnerability.
  - id: CVE-2026-102764
    published_utc: '2026-10-15'
    summary: Improper origin validation permits remote file operations on the Remote Support appliance; versions
      through 26.2.3.
    score: 9.3
    score_version: '4.0'
    severity: Critical
    evidence_url: https://www.beyondtrust.com/trust-center/security-advisories/bt26-05
    scope_note: Appliance/server-side Remote Support issue; not a Jump Client binary vulnerability.
  cve_basis: cpe
supported_os:
- name: Windows
  scope: Remote Support customer and persistent Jump Client; current executable `sra-scc.exe`.
  source: https://docs.beyondtrust.com/rs/docs/deploy-jump-clients
  source_party: first-party
- name: macOS
  scope: Remote Support Jump Client with privacy grants and legacy Bomgar bundle identifier.
  source: https://docs.beyondtrust.com/rs/docs/deploy-jump-clients
  source_party: first-party
- name: Linux
  scope: Remote Support Jump Client service, default under `/opt/beyondtrust/sra-pin-*`.
  source: https://docs.beyondtrust.com/rs/docs/jump-clients-rs-cloud
  source_party: first-party
recent_research:
- title: ARMORY CASTLE Exploits BeyondTrust
  url: https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-beyondtrust
  published_utc: '2026-10-15'
  scope_note: Google Threat Intelligence Group and Mandiant describe exploitation of the Remote Support appliance
    CVE-2026-102764, followed by appliance malware and lateral movement; this is not evidence that every Jump Client
    is malicious.
- title: 'ARMORY CASTLE and BT26-05: What Security Teams Need to Know'
  url: https://www.beyondtrust.com/blog/entry/bt26-05
  published_utc: '2026-10-15'
  scope_note: Publisher response and hardening advice for Remote Support appliance compromise.
indicators:
  binaries:
  - value: sra-scc.exe
    role: Current Remote Support customer/Jump Client executable.
    source: https://docs.beyondtrust.com/rs/docs/deploy-jump-clients
    source_party: first-party
  - value: bomgar-scc.exe
    role: Legacy Bomgar client name retained for older deployments; version must be checked.
    source: https://lolrmm.io/tools/beyondtrust-bomgar/
    source_party: third-party
    detect: false
  paths: []
  domains:
  - value: beyondtrust.com
    role: Publisher and documentation namespace; tenants use organization-specific Remote Support sites.
    source: https://docs.beyondtrust.com/rs/v26.1/docs/on-prem-network
    source_party: first-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: sdcust
      role: Installer-mounted customer client executable; not proof of persistent Jump Client.
      source: https://docs.beyondtrust.com/rs/docs/deploy-jump-clients
      source_party: first-party
      detect: false
    paths: []
  Linux:
    processes: []
    paths:
    - value: /opt/beyondtrust
      role: Default root for service-mode Jump Clients; product and tenant need corroboration.
      source: https://docs.beyondtrust.com/rs/docs/jump-clients-rs-cloud
      source_party: first-party
      detect: false
---

# BeyondTrust Remote Support

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:beyondtrust:remote_support:25.2.3:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=BeyondTrust+Remote+Support). The mapped CPE is specifically Remote Support 25.2.3, not every current RS release and not the endpoint Jump Client alone. The five listed six-month CVEs affect the Remote Support appliance/server; confirm the deployed appliance version before using the count.

## Application brief

BeyondTrust Remote Support, formerly Bomgar, uses short-lived attended customer clients and optional persistent Jump Clients for unattended help-desk access. The current Windows customer/Jump Client executable is `sra-scc.exe`; historical deployments used `bomgar-scc.exe`. Jump Clients register with a tenant-specific Remote Support appliance or cloud site and may be assigned to Jump Groups with session and access policies. The product also supports macOS and Linux endpoint clients, while the appliance and representative console are separate installation roles.

## Endpoint footprint

**Windows processes and executables**

- `sra-scc.exe` — Current Remote Support customer/Jump Client executable. ([first party](https://docs.beyondtrust.com/rs/docs/deploy-jump-clients)).
- `bomgar-scc.exe` — Legacy Bomgar client name retained for older deployments; version must be checked. ([third party](https://lolrmm.io/tools/beyondtrust-bomgar/)); context only.

**macOS process names**

- `sdcust` — Installer-mounted customer client executable; not proof of persistent Jump Client. ([first party](https://docs.beyondtrust.com/rs/docs/deploy-jump-clients)); context only.

**Linux executable paths and folders**

- `/opt/beyondtrust` — Default root for service-mode Jump Clients; product and tenant need corroboration. ([first party](https://docs.beyondtrust.com/rs/docs/jump-clients-rs-cloud)); context only.

The Windows process name is documented in current deployment guidance and is tenant-independent, but the installation directory is configurable. On macOS, the vendor documents bundle identifier `com.bomgar.bomgar-scc` and Apple Team ID `B65TM49E24`; the `sdcust` path shown in deployment documentation is a mounted installer client, not guaranteed persistent process. Linux service-mode Jump Clients default under `/opt/beyondtrust/sra-pin-*`; no stable Linux process basename was verified here.

## Operating system support

- **Windows:** Remote Support customer and persistent Jump Client; current executable `sra-scc.exe`. ([first party](https://docs.beyondtrust.com/rs/docs/deploy-jump-clients)).
- **macOS:** Remote Support Jump Client with privacy grants and legacy Bomgar bundle identifier. ([first party](https://docs.beyondtrust.com/rs/docs/deploy-jump-clients)).
- **Linux:** Remote Support Jump Client service, default under `/opt/beyondtrust/sra-pin-*`. ([first party](https://docs.beyondtrust.com/rs/docs/jump-clients-rs-cloud)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

A Jump Client connects to the tenant-specific public site, B Series Appliance or Jump Zone Proxy, typically over outbound TCP 443. The tenant hostname varies and is the meaningful network identifier. `beyondtrust.com` is a generic publisher lead only. Correlate a remote-support process, tenant TLS endpoint, Jump Group enrollment and actual session records.

**Reviewed hostname leads**

- `beyondtrust.com` — Publisher and documentation namespace; tenants use organization-specific Remote Support sites. ([first party](https://docs.beyondtrust.com/rs/v26.1/docs/on-prem-network)); context only.

## Signing certificates

Current macOS deployment guidance specifies code requirement identifier `com.bomgar.bomgar-scc` and Apple Developer Team ID **B65TM49E24**. The exact current Windows Remote Support signer and leaf certificate SHA-256 fingerprint were not established; generic BeyondTrust sample signing cannot be assigned to this product. Verify local signatures per release.

## Company and iconography

BeyondTrust Corporation markets Remote Support under its purple BeyondTrust brand; Bomgar remains visible in older executable and macOS bundle identities. Official docs and advisories distinguish Remote Support from Privileged Remote Access and Endpoint Privilege Management. A precise founding year for the current legal entity was not established in this review.

## Analyst notes

The five recent CVEs in this card are Remote Support appliance/server issues; endpoint process hits show client presence, not appliance vulnerability. For suspected exposure, identify the tenant appliance version and BT26-03/BT26-05 patch state, preserve off-box logs, inspect Jump Groups and credentials, and correlate any Jump Client sessions with approved technicians. Google/Mandiant documented active CVE-2026-102764 exploitation by ARMORY CASTLE.

## TPRM intake considerations

Document SaaS versus self-hosted appliance, tenant URL, patch responsibility and CVE-2026-102764 response. Require technician MFA, least-privilege Jump Groups, session approvals/recording, file transfer and shell policy, credential vault integration, log forwarding off appliance, relay region, endpoint client signing, emergency revocation and credential rotation after suspected appliance compromise.

## CVEs published in the past six months

**NVD count for mapped CPE: 5.** CVEs published from 2026-06-15 through 2026-12-15 UTC and associated with the mapped CPE family; checked 2026-12-15T20:09:59Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-102764](https://nvd.nist.gov/vuln/detail/CVE-2026-102764) | 2026-10-15 | The vulnerability exists within internal components of BeyondTrust’s Remote Support product. The components did not adequately validate the origin of the messages it received. Under the right conditions, this could allow an attacker to perform file operations on the appliance. | 9.3 (v4.0, CRITICAL) |
| [CVE-2026-40141](https://nvd.nist.gov/vuln/detail/CVE-2026-40141) | 2026-07-06 | A high-severity vulnerability exists in a web application component of BeyondTrust Remote Support and Privileged Remote Access related to the processing of certain input parameters. Insufficient validation of user-supplied input may allow an authenticated attacker with limited privileges to access unintended resources or data beyond their authorization… | 8.5 (v4.0, HIGH) |
| [CVE-2026-40140](https://nvd.nist.gov/vuln/detail/CVE-2026-40140) | 2026-07-06 | BeyondTrust Remote Support and Privileged Remote Access contain a high-severity pre-authentication vulnerability in the network communication subsystem. Insufficient validation of client-supplied input may allow an unauthenticated remote attacker to trigger a denial-of-service condition affecting appliance availability. | 8.7 (v4.0, HIGH) |
| [CVE-2026-40139](https://nvd.nist.gov/vuln/detail/CVE-2026-40139) | 2026-07-06 | A critical pre-authentication vulnerability exists in the authentication subsystem of BeyondTrust Remote Support. Improper processing of authentication requests may allow an unauthenticated remote attacker to bypass access controls and gain unauthorized access to the appliance, including accounts with elevated privileges. Exploitation requires a specific… | 9.2 (v4.0, CRITICAL) |
| [CVE-2026-40138](https://nvd.nist.gov/vuln/detail/CVE-2026-40138) | 2026-07-06 | A critical pre-authentication vulnerability exists in the authentication subsystem of BeyondTrust Remote Support and Privileged Remote Access. Improper validation of authentication data may allow a network-positioned attacker to bypass access controls and gain unauthorized access to the appliance, including accounts with elevated privileges. Exploitation… | 9.2 (v4.0, CRITICAL) |

## Threat intelligence and security research

- [ARMORY CASTLE Exploits BeyondTrust](https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-beyondtrust) — 2026-10-15 UTC. Google Threat Intelligence Group and Mandiant describe exploitation of the Remote Support appliance CVE-2026-102764, followed by appliance malware and lateral movement; this is not evidence that every Jump Client is malicious.
- [ARMORY CASTLE and BT26-05: What Security Teams Need to Know](https://www.beyondtrust.com/blog/entry/bt26-05) — 2026-10-15 UTC. Publisher response and hardening advice for Remote Support appliance compromise.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/beyondtrust-bomgar/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Remote Support Jump Client deployment and macOS code requirement](https://docs.beyondtrust.com/rs/docs/deploy-jump-clients) (first party)
- [Remote Support Jump Client behavior and Linux root](https://docs.beyondtrust.com/rs/docs/jump-clients-rs-cloud) (first party)
- [Remote Support network and executable guidance](https://docs.beyondtrust.com/rs/v26.1/docs/on-prem-network) (first party)
- [BeyondTrust July 2026 security advisory](https://www.beyondtrust.com/trust-center/security-advisories/bt26-03) (first party)
- [BeyondTrust October 2026 security advisory](https://www.beyondtrust.com/trust-center/security-advisories/bt26-05) (first party)
- [Google/Mandiant appliance exploitation research](https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-beyondtrust) (third party)
