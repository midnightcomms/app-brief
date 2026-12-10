---
title: Proofpoint Endpoint DLP and ITM Agent
slug: proofpoint-endpoint-dlp-agent
category: endpoint-security
summary: Shared Proofpoint endpoint agent for DLP and Insider Threat Management on Windows, macOS, and Linux.
vendor: Proofpoint
website: https://www.proofpoint.com/us/products/information-protection/endpoint-data-loss-prevention
supported_os:
- name: Windows
  scope: ITM/Endpoint DLP Windows agent family.
  source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/itm_endpoint_dlp_exclude_processes_from_antivirus_software_windows.htm
  source_party: first-party
- name: macOS
  scope: ITM/Endpoint DLP Mac agent under /Library/PEA.
  source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/iitm_endpoint_dlp_exclude_processes_from_antivirus_software_mac.htm
  source_party: first-party
- name: Linux
  scope: ITM/Endpoint DLP Linux agent under /opt/PEA.
  source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/itm_endpoint_dlp_exclude_processes_from_antivirus_software_linux.htm
  source_party: first-party
indicators:
  binaries:
  - value: it-agent.exe
    role: Core Windows agent; product-scoped third-party exclusion
    source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
    source_party: third-party
  - value: it-servicecontroller.exe
    role: Windows service controller
    source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
    source_party: third-party
  - value: it-agent-delegator.exe
    role: Windows agent delegator
    source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\IT Client Utility\Client Utility\it-agent.exe
    role: Core Windows agent; product-scoped third-party exclusion
    source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
    source_party: third-party
  - value: C:\Program Files\IT Client Utility\Client Utility\it-servicecontroller.exe
    role: Windows service controller
    source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
    source_party: third-party
  - value: C:\Program Files\IT Client Utility\Client Utility\it-agent-delegator.exe
    role: Windows agent delegator
    source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
    source_party: third-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: service
      role: Core Mac service, generic filename guarded by path
      source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/iitm_endpoint_dlp_exclude_processes_from_antivirus_software_mac.htm
      source_party: first-party
      detect: false
    - value: it-nmhost
      role: Native messaging host from agent 4.2.0
      source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/iitm_endpoint_dlp_exclude_processes_from_antivirus_software_mac.htm
      source_party: first-party
      detect: false
    - value: it-csnative
      role: Native content scanner from 4.4.0
      source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/iitm_endpoint_dlp_exclude_processes_from_antivirus_software_mac.htm
      source_party: first-party
      detect: false
    paths:
    - value: /Library/PEA/agent/service
      role: Core Mac service, generic filename guarded by path
      source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/iitm_endpoint_dlp_exclude_processes_from_antivirus_software_mac.htm
      source_party: first-party
    - value: /Library/PEA/agent/it-nmhost
      role: Native messaging host from agent 4.2.0
      source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/iitm_endpoint_dlp_exclude_processes_from_antivirus_software_mac.htm
      source_party: first-party
      detect: false
    - value: /Library/PEA/agent/ContentScanning/it-csnative
      role: Native content scanner from 4.4.0
      source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/iitm_endpoint_dlp_exclude_processes_from_antivirus_software_mac.htm
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: agent
      role: Core Linux agent, generic filename guarded by path
      source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/itm_endpoint_dlp_exclude_processes_from_antivirus_software_linux.htm
      source_party: first-party
      detect: false
    - value: user-monitor
      role: Linux user monitor
      source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/itm_endpoint_dlp_exclude_processes_from_antivirus_software_linux.htm
      source_party: first-party
    - value: exec_from_shell_loader
      role: Linux eBPF helper
      source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/itm_endpoint_dlp_exclude_processes_from_antivirus_software_linux.htm
      source_party: first-party
      detect: false
    paths:
    - value: /opt/PEA/agent/bin/agent
      role: Core Linux agent, generic filename guarded by path
      source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/itm_endpoint_dlp_exclude_processes_from_antivirus_software_linux.htm
      source_party: first-party
    - value: /opt/PEA/agent/bin/user-monitor
      role: Linux user monitor
      source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/itm_endpoint_dlp_exclude_processes_from_antivirus_software_linux.htm
      source_party: first-party
    - value: /opt/PEA/ebpf/bin/exec_from_shell_loader
      role: Linux eBPF helper
      source: https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/itm_endpoint_dlp_exclude_processes_from_antivirus_software_linux.htm
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-10'
updated_utc: '2026-12-10T16:05:28Z'
---

# Proofpoint Endpoint DLP and ITM Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Proofpoint%20Endpoint%20DLP%20and%20ITM%20Agent). No exact NVD CPE was verified for the current shared Endpoint DLP/ITM SaaS agent. ObserveIT on-premises CPEs should not be substituted.

## Application brief

Proofpoint documents a shared endpoint agent for Insider Threat Management and Endpoint DLP. The agent observes user and file activity and can apply data-protection policy. This card covers that local PEA client family, not Proofpoint email gateway, browser extension alone, or older ObserveIT on-premises deployments.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files\IT Client Utility\Client Utility\it-agent.exe` | Core Windows agent; product-scoped third-party exclusion | [third party](https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902) |
| `C:\Program Files\IT Client Utility\Client Utility\it-servicecontroller.exe` | Windows service controller | [third party](https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902) |
| `C:\Program Files\IT Client Utility\Client Utility\it-agent-delegator.exe` | Windows agent delegator (context only) | [third party](https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902) |

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/Library/PEA/agent/service` | Core Mac service, generic filename guarded by path | [vendor](https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/iitm_endpoint_dlp_exclude_processes_from_antivirus_software_mac.htm) |
| `/Library/PEA/agent/it-nmhost` | Native messaging host from agent 4.2.0 (context only) | [vendor](https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/iitm_endpoint_dlp_exclude_processes_from_antivirus_software_mac.htm) |
| `/Library/PEA/agent/ContentScanning/it-csnative` | Native content scanner from 4.4.0 (context only) | [vendor](https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/iitm_endpoint_dlp_exclude_processes_from_antivirus_software_mac.htm) |

### Linux endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/opt/PEA/agent/bin/agent` | Core Linux agent, generic filename guarded by path | [vendor](https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/itm_endpoint_dlp_exclude_processes_from_antivirus_software_linux.htm) |
| `/opt/PEA/agent/bin/user-monitor` | Linux user monitor | [vendor](https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/itm_endpoint_dlp_exclude_processes_from_antivirus_software_linux.htm) |
| `/opt/PEA/ebpf/bin/exec_from_shell_loader` | Linux eBPF helper (context only) | [vendor](https://docs.public.analyze.proofpoint.com/itm_endpoint_dlp_configuration/itm_endpoint_dlp_exclude_processes_from_antivirus_software_linux.htm) |

## Network telemetry

The SaaS agent sends telemetry and DLP events to Proofpoint cloud over TLS; deployments may use a realm-specific service. Join process and image-path activity to tenant enrollment and event uploads. Do not treat all Proofpoint email or web traffic as evidence of the PEA endpoint agent.

## Signing certificates

No current Authenticode signer subject, Mac Developer ID fingerprint, or Linux package signing key was established in the public agent-process documents. The third-party Windows path is a product-specific exclusion, not signing evidence.

## Company and iconography

[Proofpoint says](https://www.proofpoint.com/us/company/about) Eric Hahn founded it in 2002; its [SEC filing](https://www.sec.gov/Archives/edgar/data/1212458/000156459019003699/pfpt-10k_20181231.htm) records Delaware incorporation and California headquarters. The company logo appears in the current product page, while the endpoint service may have no visible icon.

## Analyst notes

The `agent` and `service` filenames are generic; restrict them to `/opt/PEA/agent/bin/` and `/Library/PEA/agent/`. Fortinet independently lists the Windows IT Client Utility paths, and Proofpoint names those process files without a full Windows directory. Linux `cloud-linux-agent` and `user-monitor` are service units, not additional executable identities.

## TPRM intake considerations

**Potential risk.** The agent can collect sensitive user and file activity and enforce exfiltration controls. Overcollection, inappropriate administrator access, and false-positive blocking affect privacy and operations.

**Questions and evidence to request.** Request monitored data types, DLP and ITM module scope, consent and employee notice, cloud region, retention and export, tenant roles/MFA, browser integration, kernel/eBPF permissions, agent update signing, policy exception controls, incident response, and offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:05:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story was verified in the six-month review window. Recheck current advisories and incident research before treating this as exhaustive.
