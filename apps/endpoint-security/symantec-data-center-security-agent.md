---
title: Symantec Data Center Security Agent
slug: symantec-data-center-security-agent
category: endpoint-security
summary: Server workload IDS, IPS, monitoring, and integrity agent for Windows and Linux.
vendor: Symantec
website: https://www.broadcom.com/products/cybersecurity/endpoint/data-center-security
supported_os:
- name: Windows
  scope: Data Center Security Server Agent 6.7 or later.
  source: https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html
  source_party: first-party
- name: Linux
  scope: Data Center Security Server Agent 6.7 or later.
  source: https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html
  source_party: first-party
indicators:
  binaries:
  - value: SISIPSService.exe
    role: Windows IPS service; full image path not established
    source: https://knowledge.broadcom.com/external/article/151839
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\Symantec\Data Center Security Server\Agent\IPS\tools\sdcss_agent_mgmt.bat
    role: Service management script; context only
    source: https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: false
platform_indicators:
  Linux:
    processes:
    - value: sisamddaemon
      role: Shared Symantec management daemon; contextual only
      source: https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html
      source_party: first-party
      detect: false
    - value: sisidsdaemon
      role: Intrusion detection daemon
      source: https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html
      source_party: first-party
    - value: sisipsdaemon
      role: Intrusion prevention daemon
      source: https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html
      source_party: first-party
    - value: sisipsutildaemon
      role: IPS utility daemon
      source: https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html
      source_party: first-party
      detect: false
    paths:
    - value: /opt/Symantec/sdcssagent/AMD/bin/sisamddaemon
      role: Shared Symantec management daemon; contextual only
      source: https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html
      source_party: first-party
      detect: false
    - value: /opt/Symantec/sdcssagent/IDS/bin/sisidsdaemon
      role: Intrusion detection daemon
      source: https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html
      source_party: first-party
    - value: /opt/Symantec/sdcssagent/IPS/bin/sisipsdaemon
      role: Intrusion prevention daemon
      source: https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html
      source_party: first-party
    - value: /opt/Symantec/sdcssagent/IPS/bin/sisipsutildaemon
      role: IPS utility daemon
      source: https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-10'
updated_utc: '2026-12-10T16:17:15Z'
---

# Symantec Data Center Security Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Symantec%20Data%20Center%20Security%20Agent). No exact current agent-only CPE was verified; broad Symantec DCS server records are not evidence of endpoint-agent vulnerability.

## Application brief

Data Center Security Agent is a server workload protection stack with host monitoring, intrusion detection, prevention, and policy enforcement. Broadcom documentation covers 6.7+ agents and shows separate Linux AMD, IDS, and IPS components. It is distinct from Symantec Endpoint Security client software.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files (x86)\Symantec\Data Center Security Server\Agent\IPS\tools\sdcss_agent_mgmt.bat` | Service management script; context only (context only) | [vendor](https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html) |

The [publisher port matrix](https://knowledge.broadcom.com/external/article/151839) names `SISIPSService.exe` as the Windows IPS service; its exact full image path was not printed.

### Linux endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/opt/Symantec/sdcssagent/AMD/bin/sisamddaemon` | Shared Symantec management daemon (context only) | [vendor](https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html) |
| `/opt/Symantec/sdcssagent/IDS/bin/sisidsdaemon` | Intrusion detection daemon | [vendor](https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html) |
| `/opt/Symantec/sdcssagent/IPS/bin/sisipsdaemon` | Intrusion prevention daemon | [vendor](https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html) |
| `/opt/Symantec/sdcssagent/IPS/bin/sisipsutildaemon` | IPS utility daemon (context only) | [vendor](https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html) |

## Network telemetry

The Broadcom port matrix identifies outbound agent-to-manager TCP 443 and inbound manager-to-agent TCP 2222 for this product family. Join the agent service and exact installation tree with the configured Data Center Security manager; these ports alone are not unique.

## Signing certificates

No current Windows Authenticode subject or Linux package signing key was provided by the reviewed support articles. Symantec branding and the installation directory are not certificate proof.

## Company and iconography

[Broadcom product information](https://www.broadcom.com/products/cybersecurity/endpoint/data-center-security) identifies current distribution of the Symantec product. Symantec began in 1982 in the United States; the headless server agent generally has no user-facing icon.

## Analyst notes

Broadcom calls the Windows IPS service `SISIPSService.exe`, but its public page does not print a full Windows image path; the management script is contextual and not a process detector. The Linux daemons are exact from a product-specific process listing. The `sisamddaemon` image overlaps another Symantec Linux agent family, so it is context only; use the DCS-specific `sdcssagent` installation tree with `sisidsdaemon` or `sisipsdaemon`. Confirm edition and module installation before expecting every IDS/IPS process.

## TPRM intake considerations

**Potential risk.** Host prevention can block workload actions and communication. Privileged agent policy and manager availability create change and recovery dependencies.

**Questions and evidence to request.** Request server and agent edition/version, IDS/IPS policy mode, protected workload inventory, manager placement, event retention, administrator MFA, exception approvals, agent tamper controls, signing validation, impact testing, and rollback process.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:17:15Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story was verified in the six-month review window. Recheck current advisories and incident research before treating this as exhaustive.
