---
title: GODSEYE MSP RMM
slug: godseye-rmm
vendor: GODSEYE open-source project
website: https://github.com/msapgroup/Godseye
summary: Self-hosted MSP operations platform with a consent-based Windows remote support agent.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:02:47Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GODSEYE%20MSP%20RMM
  scope_note: An exact product CPE mapping was not established during this review. The NVD API was inaccessible
    from this environment; this is not a claim that no product CVEs exist.
cve_snapshot:
  cves: []
  checked_utc: '2026-12-07T17:02:47Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
supported_os:
- name: Windows
  scope: Windows x64 endpoint agent for events, posture and consent-based remote support.
  source: https://github.com/msapgroup/Godseye/blob/main/docs/WINDOWS_AGENT.md
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: GODSEYE.Agent.exe
    role: Integrated Windows agent service/tray executable for release 2.4.5.
    source: https://github.com/msapgroup/Godseye/blob/main/docs/WINDOWS_AGENT.md
    source_party: first-party
  - value: GODSEYE-Windows-Agent-x64-Setup.exe
    role: Guided setup download; presence alone does not prove enrollment.
    source: https://github.com/msapgroup/Godseye/blob/main/docs/WINDOWS_AGENT.md
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\GODSEYE Agent\GODSEYE.Agent.exe
    role: Current documented Windows agent image location.
    source: https://github.com/msapgroup/Godseye/blob/main/docs/WINDOWS_AGENT.md
    source_party: first-party
  - value: C:\ProgramData\GODSEYE\Agent\
    role: Protected enrollment state, bookmarks and logs.
    source: https://github.com/msapgroup/Godseye/blob/main/docs/WINDOWS_AGENT.md
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
---

# GODSEYE MSP RMM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GODSEYE%20MSP%20RMM). An exact product CPE mapping was not established during this review. The NVD API was inaccessible from this environment; this is not a claim that no product CVEs exist.

## Application brief

GODSEYE is a self-hosted MSP platform that combines network discovery, monitoring, tickets, reports and Windows endpoint support. Its Windows Agent reports Defender posture and selected Event Log findings and can open a remote screen session only after the local user approves sharing; control requires a second approval. The agent does not expose an unrestricted remote shell in this release.

## Endpoint footprint

The first-party Windows agent guide identifies `GODSEYE.Agent.exe` in `C:\Program Files\GODSEYE Agent\`, service `GODSEYEWindowsAgent` and protected state under `C:\ProgramData\GODSEYE\Agent\`. The setup executable is only a download artifact. The project’s Linux/Raspberry Pi installation describes the server, not a Linux endpoint agent, and no macOS endpoint agent was established. Do not mark those server operating systems as client support.

## Operating system support

- **Windows:** Windows x64 endpoint agent for events, posture and consent-based remote support. ([source](https://github.com/msapgroup/Godseye/blob/main/docs/WINDOWS_AGENT.md), first party).

## Network telemetry

The Windows agent connects outbound by HTTPS to the customer-hosted GODSEYE server URL configured at enrollment. The URL, port and certificate trust mode vary by installation; there is no global vendor relay hostname. Correlate exact agent path with the approved server and a fresh heartbeat before asserting an active enrollment.

## Signing certificates

The project explicitly says the Windows Agent 2.4.5 Setup EXE and MSI are unsigned Authenticode, so Windows may display Unknown publisher. This is release-scoped; verify future releases rather than assuming they remain unsigned. No certificate identity is asserted.

## Company and iconography

GODSEYE is a public project under the `msapgroup` GitHub account. Its repository includes original GODSEYE branding and dashboard art, but a separate legal publisher, origin country and corporate founding date were not verified.

## Analyst notes

A service registration alone is not proof of live remote support. Require a fresh agent heartbeat and correlate user approval events, view/control transitions and operator audit. Distinguish the Windows endpoint agent from the Linux server and optional network scans.

## TPRM intake considerations

Review self-hosted server patching, MFA/RBAC, endpoint enrollment token issuance, unsigned installer distribution, TLS verification/self-signed exceptions, local-user consent, event/EDR data scope, retention, backup recovery and operator audit exports. Verify the exact agent/server version pair before roll-out.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:02:47Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research article published in the past six months was verified in this review. This does not establish absence of abuse.

## Sources and credits

- [Product or indicator evidence](https://github.com/msapgroup/Godseye) (first party)
- [Product or indicator evidence](https://github.com/msapgroup/Godseye/blob/main/README.md) (first party)
- [Product or indicator evidence](https://github.com/msapgroup/Godseye/blob/main/docs/WINDOWS_AGENT.md) (first party)
- [Product or indicator evidence](https://github.com/msapgroup/Godseye/releases/tag/v4.31.0-agent-2.4.5) (first party)
