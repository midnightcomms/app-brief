---
title: Todyl SGN Connect Agent
slug: todyl-sgn-connect-agent
category: endpoint-security
summary: Single Todyl endpoint agent carrying EDR/NGAV and optional secure network access modules on Windows and
  macOS.
vendor: Todyl
website: https://www.todyl.com/platform/endpoint-security
supported_os:
- name: Windows
  scope: SGN Connect 5.7.31 Windows package and its product-specific executables.
  source: https://www.advanceduninstaller.com/SGN-Connect-1e3d2ed267e78fd21b7ed533cf29c793-application.htm
  source_party: third-party
- name: macOS
  scope: SGN Connect Mac deployment verified June 2026; image name still to confirm.
  source: https://content.provaltech.com/docs/01e0e3c8-adc5-4035-84d5-9266e5af0760/
  source_party: third-party
indicators:
  binaries:
  - value: sgnconnect.exe
    role: SGN Connect main image
    source: https://www.advanceduninstaller.com/SGN-Connect-1e3d2ed267e78fd21b7ed533cf29c793-application.htm
    source_party: third-party
  - value: sgncore.exe
    role: SGN Connect core component
    source: https://www.advanceduninstaller.com/SGN-Connect-1e3d2ed267e78fd21b7ed533cf29c793-application.htm
    source_party: third-party
  - value: sgnwatchdog.exe
    role: SGN Connect watchdog
    source: https://www.advanceduninstaller.com/SGN-Connect-1e3d2ed267e78fd21b7ed533cf29c793-application.htm
    source_party: third-party
  - value: sgn_agent.exe
    role: Optional SGN agent component
    source: https://www.advanceduninstaller.com/SGN-Connect-1e3d2ed267e78fd21b7ed533cf29c793-application.htm
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\SGN Connect
    role: SGN Connect installation root; image subfolders vary
    source: https://www.advanceduninstaller.com/SGN-Connect-1e3d2ed267e78fd21b7ed533cf29c793-application.htm
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes: []
    paths: []
recent_research:
- title: 'WIPO decision: Todyl Inc. v. sanjie liu, case D2026-2783'
  url: https://www.wipo.int/amc/en/domains/decisions/pdf/2026/d2026-2783.pdf
  published_utc: '2026-08-27'
  scope_note: Independent panel found imitation Todyl domains and correspondence used for impersonation. These domains
    are threat context, not legitimate agent network indicators.
updated: '2026-12-10'
updated_utc: '2026-12-10T16:19:08Z'
---

# Todyl SGN Connect Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Todyl%20SGN%20Connect%20Agent). No exact Todyl SGN Connect endpoint CPE was verified; Elastic component vulnerabilities must be scoped to included versions, not inferred from bundle names.

## Application brief

Todyl packages endpoint detection and response, next-generation malware prevention, and secure network access in its SGN Connect agent. The management console enables modules by policy. A `sgnconnect.exe` hit alone identifies the installed family, not proof that EDR, NGAV, or SASE is licensed and active.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files\SGN Connect` | SGN Connect installation root; image subfolders vary | [third party](https://www.advanceduninstaller.com/SGN-Connect-1e3d2ed267e78fd21b7ed533cf29c793-application.htm) |

The [version 5.7.31 package inventory](https://www.advanceduninstaller.com/SGN-Connect-1e3d2ed267e78fd21b7ed533cf29c793-application.htm) lists `sgnconnect.exe`, `sgncore.exe`, `sgnwatchdog.exe`, and `sgn_agent.exe`; exact subdirectories under the installation root were not published. The first three are active process clues, while `sgn_agent.exe` is contextual.

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |

The [June 2026 MSP deployment guide](https://content.provaltech.com/docs/01e0e3c8-adc5-4035-84d5-9266e5af0760/) verifies SGN Connect installation on macOS. A current exact Mac binary, bundle path, and service label remain unverified, so no Mac detector is generated.

## Network telemetry

The agent reports to an organization-specific Todyl tenant and may establish an SGN tunnel when SASE is enabled. Join product-specific process names and the SGN Connect installation root to tenant enrollment, module state, and process-to-network records. Elastic Agent and osquery files can be bundled, but those generic components cannot establish Todyl presence by themselves.

## Signing certificates

The reviewed package inventory and publisher page do not establish an exact Windows Authenticode subject or Mac Developer ID/Team ID. Verify installed package signatures and code-signing chain before relying on a signer hunt.

## Company and iconography

[Todyl company profile](https://www.bbb.org/us/ny/new-york/profile/network-security/todyl-inc-0121-169310) dates its U.S. start to 2015; [the publisher endpoint page](https://www.todyl.com/platform/endpoint-security) describes current EDR/NGAV capability. The SGN Connect UI may have a branded tray icon; the service can operate without a visible UI.

## Analyst notes

A third-party 5.7.31 inventory lists `sgnconnect.exe`, `sgncore.exe`, `sgnwatchdog.exe`, and `sgn_agent.exe` under the SGN Connect package. The exact per-binary subfolder is not published, so detectors use process names with the documented installation root. The same inventory includes generic Elastic and osquery components, which are excluded. A June 2026 MSP deployment guide verifies macOS deployment, but no exact Mac executable or bundle path was found; Mac generated process detection is withheld.

## TPRM intake considerations

**Potential risk.** The agent can observe endpoint activity, block malicious behavior, and route traffic through SASE. Module permissions, telemetry retention, and tenant outages affect privacy and continuity.

**Questions and evidence to request.** Request enabled EDR/NGAV/SASE modules by OS, exact Mac bundle manifest, tenant and region, process and file telemetry fields, event retention, response authority, tamper policy, admin MFA, update signing, network failover, and incident notice.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:19:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Product-specific security updates reviewed in the six-month window:

- [WIPO decision: Todyl Inc. v. sanjie liu, case D2026-2783](https://www.wipo.int/amc/en/domains/decisions/pdf/2026/d2026-2783.pdf) — 2026-08-27 UTC. Independent panel found imitation Todyl domains and correspondence used for impersonation. These domains are threat context, not legitimate agent network indicators.
