---
title: ISL Online
slug: isl-online
summary: Cross-platform remote support suite with unattended ISL AlwaysOn endpoint agent.
vendor: ISL Remote d.o.o.
website: https://www.islonline.com/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:38:49Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ISL%20Online
  scope_note: An exact product CPE mapping was not established during this review. The public API was rate limited;
    this is not a claim that no CPE or CVEs exist.
cve_snapshot:
  checked_utc: '2026-12-07T13:38:49Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
supported_os:
- name: Windows
  scope: ISL AlwaysOn unattended host plus optional ISL Light session client.
  source: https://help.islonline.com/165928
  source_party: first-party
- name: macOS
  scope: ISL AlwaysOn unattended host on managed Macs.
  source: https://help.islonline.com/165928
  source_party: first-party
- name: Linux
  scope: ISL AlwaysOn unattended host on supported Linux desktops.
  source: https://help.islonline.com/165928
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: ISLAlwaysOnService.exe
    role: Windows watchdog service for unattended host.
    source: https://help.islonline.com/165928
    source_party: first-party
  - value: ISLAlwaysOn.exe
    role: Windows main unattended host process.
    source: https://help.islonline.com/165928
    source_party: first-party
  - value: ISLLightService.exe
    role: Connection-time streaming helper.
    source: https://help.islonline.com/165928
    source_party: first-party
    detect: false
  - value: ISLLightFast.exe
    role: Connection-time client UI.
    source: https://help.islonline.com/165928
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\ISL Online\ISL AlwaysOn
    role: Default installed unattended host directory.
    source: https://help.islonline.com/23023/188898
    source_party: first-party
  domains:
  - value: islonline.com
    role: Publisher domain, not a verified fixed agent-only relay.
    source: https://lolrmm.io/tools/isl-online/
    source_party: third-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: ISLAlwaysOn
      role: macOS main unattended host process.
      source: https://help.islonline.com/165928
      source_party: first-party
    paths: []
  Linux:
    processes:
    - value: ISLAlwaysOn
      role: Linux unattended host service agent.
      source: https://help.islonline.com/165928
      source_party: first-party
    paths: []
windows_process_path_guard: true
---

# ISL Online

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ISL%20Online). An exact product CPE mapping was not established during this review. The public API was rate limited; this is not a claim that no CPE or CVEs exist.

## Application brief

ISL Online combines attended ISL Light sessions with ISL AlwaysOn, the installed unattended endpoint component. The vendor’s process inventory differentiates the AlwaysOn watchdog, main agent and connection-time Light/streaming helpers on Windows, macOS and Linux. The LOLRMM records for ISL Online and ISL Light describe one product family rather than separate catalog cards for each OS or module.

## Endpoint footprint

**Windows processes and executables**

- `ISLAlwaysOnService.exe` — Windows watchdog service for unattended host. ([first party](https://help.islonline.com/165928)).
- `ISLAlwaysOn.exe` — Windows main unattended host process. ([first party](https://help.islonline.com/165928)).
- `ISLLightService.exe` — Connection-time streaming helper. ([first party](https://help.islonline.com/165928)); context only.
- `ISLLightFast.exe` — Connection-time client UI. ([first party](https://help.islonline.com/165928)); context only.

**Windows folders and paths**

- `C:\Program Files (x86)\ISL Online\ISL AlwaysOn` — Default installed unattended host directory. ([first party](https://help.islonline.com/23023/188898)).

**macOS process names**

- `ISLAlwaysOn` — macOS main unattended host process. ([first party](https://help.islonline.com/165928)).

**Linux process names**

- `ISLAlwaysOn` — Linux unattended host service agent. ([first party](https://help.islonline.com/165928)).

The path guard detects the documented default Windows AlwaysOn installation. Mac and Linux process names come from the vendor’s platform-specific inventory; the reviewed sources do not establish one immutable Unix path across releases. Connection-time Light processes are context only to prevent mistaking an attended session for persistent unattended enrollment.

## Operating system support

- **Windows:** ISL AlwaysOn unattended host plus optional ISL Light session client. ([first party](https://help.islonline.com/165928)).
- **macOS:** ISL AlwaysOn unattended host on managed Macs. ([first party](https://help.islonline.com/165928)).
- **Linux:** ISL AlwaysOn unattended host on supported Linux desktops. ([first party](https://help.islonline.com/165928)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

ISL sessions can use hosted ISL Online Network or licensed self-hosted infrastructure. The publisher domain and generic wildcard patterns in LOLRMM are insufficient to identify agent check-in. Use the approved tenant’s relay FQDN, session IDs and AlwaysOn process attribution for network hunts.

**Reviewed hostname leads**

- `islonline.com` — Publisher domain, not a verified fixed agent-only relay. ([third party](https://lolrmm.io/tools/isl-online/)); context only.

## Signing certificates

LOLRMM reports **ISL Online Ltd.** as signer on sampled ISL files. A separate sample in the source feed shows PDQ.com Corporation and is not treated as an ISL publisher signature. No full leaf chain, SHA-256 fingerprint or expiry was verified for all current modules.

## Company and iconography

ISL Remote d.o.o. develops and provides the ISL Online software from Slovenia under the ISL Online brand; ISL Online Ltd. is a UK selling entity for UK customers under the current [terms of service](https://www.islonline.com/legal/terms-of-service). Official help pages show current module logos and platform-specific installers. The cited company history dates the brand to 2001; this is not a verified incorporation date for the current legal entity. Self-hosted licensing means the product name does not by itself identify who operates the relay.

## Analyst notes

Distinguish AlwaysOn installation from attended Light client execution. Check service creation, authorized computer list, tenant relay, remote session start, file-transfer events and operator identity. `ISLAlwaysOn` can spawn Light components during a connection; those children are expected only in a documented support window.

## TPRM intake considerations

Confirm which endpoints permit unattended access, operator MFA/SSO and RBAC, customer consent prompts, file transfer and clipboard controls, and session recording retention. Determine hosted versus self-hosted relay, encryption keys, update provenance, support access, tenant separation and the process for revoking AlwaysOn enrollment and removing agents.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:38:49Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research story published in the past six months was verified in this review. This is a research gap, not evidence of no abuse or vulnerabilities.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/isl-online/) (third party; research lead and contributor credit)
- [LOLRMM product record](https://lolrmm.io/tools/isl-online--islonline/) (third party; research lead and contributor credit)
- [LOLRMM product record](https://lolrmm.io/tools/isl-light/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [ISL executable and process inventory](https://help.islonline.com/165928) (first party)
- [ISL AlwaysOn Windows log and install directory](https://help.islonline.com/23023/188898) (first party)
- [ISL cross-platform release record](https://help.islonline.com/20067/502551147) (first party)
