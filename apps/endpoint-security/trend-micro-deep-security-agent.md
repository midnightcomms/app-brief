---
title: Trend Micro Deep Security Agent
slug: trend-micro-deep-security-agent
category: endpoint-security
summary: Trend Micro Deep Security workload protection agent for Windows and Linux hosts, separate from Apex One.
vendor: Trend Micro
website: https://www.trendmicro.com/en_us/business/products/hybrid-cloud/deep-security.html
updated: '2026-12-10'
updated_utc: '2026-12-10T16:14:14Z'
supported_os:
- name: Windows
  scope: Deep Security Agent 20 for Windows hosts.
  source: https://help.deepsecurity.trendmicro.com/20_0/on-premise/system-requirements.html
  source_party: first-party
- name: Linux
  scope: Deep Security Agent 20 for Linux hosts.
  source: https://help.deepsecurity.trendmicro.com/20_0/on-premise/system-requirements.html
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: ds_agent.exe
    role: Windows Deep Security Agent process.
    source: https://help.deepsecurity.trendmicro.com/11_1/azure/KB/Troubleshooting/troubleshooting-high-cpu.html
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\Trend Micro\Deep Security Agent\
    role: Default Windows Deep Security Agent directory.
    source: https://help.deepsecurity.trendmicro.com/20_0/on-premise/agent-activate.html
    source_party: first-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: ds_agent
      role: Linux Deep Security Agent process/service.
      source: https://help.deepsecurity.trendmicro.com/20_0/on-premise/agent-offline.html
      source_party: first-party
      detect: true
    paths:
    - value: /opt/ds_agent/
      role: Linux Deep Security Agent installation root.
      source: https://help.deepsecurity.trendmicro.com/20_0/on-premise/agent-activate.html
      source_party: first-party
      detect: true
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trend%20Micro%20Deep%20Security%20Agent
  scope_note: No exact current Deep Security Agent 20 CPE-to-build mapping was verified; manager and agent vulnerabilities
    are separate.
cve_snapshot:
  checked_utc: '2026-12-10T16:11:23Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# Trend Micro Deep Security Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trend%20Micro%20Deep%20Security%20Agent). No exact current Deep Security Agent 20 CPE-to-build mapping was verified; manager and agent vulnerabilities are separate.


## Application brief

Deep Security Agent protects servers and cloud workloads with policy-selected anti-malware, intrusion prevention, integrity monitoring, and other modules. Its [version 20 system requirements](https://help.deepsecurity.trendmicro.com/20_0/on-premise/system-requirements.html) list Windows and Linux agents, plus other Unix platforms outside this catalog; macOS is not listed as a supported agent OS.

## Endpoint footprint

Trend Micro [troubleshooting](https://help.deepsecurity.trendmicro.com/11_1/azure/KB/Troubleshooting/troubleshooting-high-cpu.html) names the Windows `ds_agent.exe` process. The [activation guide](https://help.deepsecurity.trendmicro.com/20_0/on-premise/agent-activate.html) gives `C:\Program Files\Trend Micro\Deep Security Agent\` and `/opt/ds_agent/`; Linux service/process `ds_agent` is described in the [agent guide](https://help.deepsecurity.trendmicro.com/20_0/on-premise/agent-offline.html). The command utility `dsa_control` is an on-demand administration tool, not a resident sensor detector. Reviewed 2026-12-10T16:11:23Z UTC.

## Operating system support

Windows: Deep Security Agent 20 for Windows hosts.; Linux: Deep Security Agent 20 for Linux hosts.

## Network telemetry

The agent connects to the organization's Deep Security Manager or Cloud One/Trend Vision One workload tenant and may use update relays. Validate configured manager URL and TLS peer; no universal product-specific public hostname was established.

## Signing certificates

No current leaf signer or Linux package key was verified. Validate package integrity and service image ownership.

## Company and iconography

[Trend Micro’s fact sheet](https://www.trendmicro.com/content/dam/trendmicro/global/en/global/docs/misc/ds-corporate-company-fact-sheet.pdf#page=2) states it was founded in the United States in 1988 and is now headquartered in Tokyo, Japan. Deep Security uses the Trend Micro red corporate mark; Cloud One and Vision One may appear in management without changing the `ds_agent` lineage.

## Analyst notes

Separate this `ds_agent` lineage from Apex One`s `NTRtScan.exe` endpoint client. Linux or Windows `dsa_control` invocation alone does not prove a running protection module.

## TPRM intake considerations

**Potential risk.** The privileged agent can enforce network and file controls on servers. Manager permissions and policy mistakes can disrupt workloads.

**Questions and evidence to request.** Request manager mode and version, agent builds/OS, active modules and exclusions, relay topology, update signing, telemetry and retention, admin MFA/audit, change control, and offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:11:23Z. This is not a claim of zero vulnerabilities.


## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped threat or vulnerability research story in the six-month window passed this review.
