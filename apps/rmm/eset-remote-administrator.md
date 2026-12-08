---
title: ESET Management Agent (Remote Administrator)
slug: eset-remote-administrator
vendor: ESET, spol. s r.o.
website: https://www.eset.com/
summary: Cross-platform ESET PROTECT management agent, retaining RemoteAdministrator installation
  paths.
category: rmm
supported_os:
- name: Windows
  scope: ESET PROTECT Management Agent at the default RemoteAdministrator Agent installation path.
  source: https://support.eset.com/en/kb7846-deploy-eset-management-agent-using-microsoft-intune-microsoft-endpoint-manager
  source_party: first-party
- name: macOS
  scope: ESET PROTECT Management Agent with ERAAgent process and application-support logs.
  source: https://help.eset.com/protect_cloud/en-US/local_deployment_agent_macos.html
  source_party: first-party
- name: Linux
  scope: ESET PROTECT Management Agent as the eraagent service with ERAAgent executable.
  source: https://support.eset.com/es/kb7907-instalar-eset-protect-8x-en-debian-10
  source_party: first-party
indicators:
  binaries:
  - value: ERAAgent.exe
    role: Installed Windows ESET PROTECT Management Agent executable.
    source: https://support.eset.com/en/kb7846-deploy-eset-management-agent-using-microsoft-intune-microsoft-endpoint-manager
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\ESET\RemoteAdministrator\Agent\ERAAgent.exe
    role: Default Windows agent executable path.
    source: https://support.eset.com/en/kb7846-deploy-eset-management-agent-using-microsoft-intune-microsoft-endpoint-manager
    source_party: first-party
    detect: true
  - value: C:\ProgramData\ESET\RemoteAdministrator\Agent\EraAgentApplicationData\Logs
    role: Windows management-agent logs; context, not execution.
    source: https://help.eset.com/protect_cloud/en-US/fs_agent_connection_troubleshooting.html
    source_party: first-party
    detect: false
  domains:
  - value: eset.com
    role: Publisher domain; management server may be on-premises or tenant-specific.
    source: https://support.eset.com/en/kb7846-deploy-eset-management-agent-using-microsoft-intune-microsoft-endpoint-manager
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:eset:management_agent:*:*:*:*:*:*:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=management%20agent
  scope_note: NVD lists the versioned ESET Management Agent CPE; its CVE virtual-match query returns
    one February 2026 advisory, outside this six-month window. This identity excludes ESET PROTECT
    Server and antivirus.
cve_snapshot:
  checked_utc: '2026-12-08T22:02:19Z'
  window_start_utc: '2026-06-08'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:24Z'
platform_indicators:
  macOS:
    processes:
    - value: ERAAgent
      role: Management Agent process shown in Activity Monitor.
      source: https://help.eset.com/protect_cloud/en-US/local_deployment_agent_macos.html
      source_party: first-party
      detect: true
    paths:
    - value: /Library/Application Support/com.eset.remoteadministrator.agent/Logs/
      role: Management Agent log directory.
      source: https://help.eset.com/protect_cloud/en-US/local_deployment_agent_macos.html
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: ERAAgent
      role: Management Agent executable launched by eraagent systemd service.
      source: https://support.eset.com/es/kb7907-instalar-eset-protect-8x-en-debian-10
      source_party: first-party
      detect: true
    paths:
    - value: /opt/eset/RemoteAdministrator/Agent/ERAAgent
      role: Linux service executable path in ESET deployment example.
      source: https://support.eset.com/es/kb7907-instalar-eset-protect-8x-en-debian-10
      source_party: first-party
      detect: true
    - value: /var/log/eset/RemoteAdministrator/Agent/
      role: Management Agent logs.
      source: https://help.eset.com/protect_cloud/en-US/fs_agent_connection_troubleshooting.html
      source_party: first-party
      detect: false
windows_process_path_guard: true
---

# ESET Management Agent (Remote Administrator)

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:eset:management_agent:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=management%20agent). NVD lists the versioned ESET Management Agent CPE; its CVE virtual-match query returns one February 2026 advisory, outside this six-month window. This identity excludes ESET PROTECT Server and antivirus.

## Application brief

ESET PROTECT uses a local Management Agent to enroll endpoints, receive policy and administration tasks, send inventory and communicate with its PROTECT server or cloud service. The current agent continues to use `RemoteAdministrator` paths from the earlier ESET Remote Administrator name. This card covers the agent component, not all ESET endpoint security engines or the PROTECT server.

## Endpoint footprint

First-party Windows Intune instructions use `C:\Program Files\ESET\RemoteAdministrator\Agent\ERAAgent.exe` as the installation detection file. ESET’s macOS guide directs an administrator to verify `ERAAgent` in Activity Monitor and places logs under `/Library/Application Support/com.eset.remoteadministrator.agent/Logs/`. Its Linux example shows systemd `eraagent` running `/opt/eset/RemoteAdministrator/Agent/ERAAgent --daemon`; Linux logs are under `/var/log/eset/RemoteAdministrator/Agent/`. These component paths should be distinguished from ESET endpoint antivirus paths.

## Operating system support

- **Windows:** ESET PROTECT Management Agent at the default RemoteAdministrator Agent installation path. ([source](https://support.eset.com/en/kb7846-deploy-eset-management-agent-using-microsoft-intune-microsoft-endpoint-manager); first-party).
- **macOS:** ESET PROTECT Management Agent with ERAAgent process and application-support logs. ([source](https://help.eset.com/protect_cloud/en-US/local_deployment_agent_macos.html); first-party).
- **Linux:** ESET PROTECT Management Agent as the eraagent service with ERAAgent executable. ([source](https://support.eset.com/es/kb7907-instalar-eset-protect-8x-en-debian-10); first-party).

## Network telemetry

The [agent connection guide](https://help.eset.com/protect_cloud/en-US/fs_agent_connection_troubleshooting.html) states a default 10-minute synchronization interval and gives OS-specific logs. Connection destination is the configured ESET PROTECT server or cloud tenant; use local agent status and logs to establish the actual endpoint rather than treating every `eset.com` connection as management-agent evidence. Agent certificates and server CA material govern management transport and differ from code signing.

## Signing certificates

No current leaf Authenticode certificate and subject for `ERAAgent.exe` was independently verified. Check the installed binary signature locally before creating a signer-only rule; ESET management transport certificates are separate trust material.

## Company and iconography

[ESET’s company page](https://www.eset.com/afr/about/) identifies its origins in Slovakia and 1992 founding. The publisher uses the ESET wordmark and brand blue in its product interface. This publisher identity should not be conflated with a particular ESET PROTECT deployment tenant.

## Analyst notes

The `ERA` prefix reflects product history, not an unrelated remote-control tool. Match the Windows process with the full product path, and validate Linux service command line or macOS application-support log tree. A system with ESET antivirus alone does not necessarily have the Management Agent.

## TPRM intake considerations

Ask for cloud versus on-premises topology, agent enrollment method, administrative roles and MFA, agent certificate issuance and renewal, server trust, remote task approval, executable/script deployment rights, audit logging, endpoint data sent to the service, residency, support access, patch channels, subprocessors and deprovisioning.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-08 through 2026-12-08 UTC and associated with the mapped CPE family; checked 2026-12-08T22:02:19Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No Management Agent-specific security or malware research story published within the reviewed six-month window was verified. The [February 2026 ESET advisory](https://support.eset.com/en/ca8913-eset-customer-advisory-local-privilege-escalation-via-insecure-temporary-batch-file-execution-in-eset-management-agent-for-windows-fixed) concerns CVE-2025-13818 and falls outside this window; it remains relevant for older Windows agent versions.

## Sources and credits

- [Windows Management Agent install path](https://support.eset.com/en/kb7846-deploy-eset-management-agent-using-microsoft-intune-microsoft-endpoint-manager) (first-party)
- [macOS Management Agent deployment](https://help.eset.com/protect_cloud/en-US/local_deployment_agent_macos.html) (first-party)
- [Linux service example](https://support.eset.com/es/kb7907-instalar-eset-protect-8x-en-debian-10) (first-party)
- [OS-specific agent log locations](https://help.eset.com/protect_cloud/en-US/fs_agent_connection_troubleshooting.html) (first-party)
- [ESET company profile](https://www.eset.com/afr/about/) (first-party)
- [Management Agent advisory](https://support.eset.com/en/ca8913-eset-customer-advisory-local-privilege-escalation-via-insecure-temporary-batch-file-execution-in-eset-management-agent-for-windows-fixed) (first-party)
- [LOLRMM ESET Remote Administrator](https://lolrmm.io/tools/eset-remote-administrator/) (third-party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (third-party)
