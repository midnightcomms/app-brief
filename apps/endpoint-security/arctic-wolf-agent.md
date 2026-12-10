---
title: Arctic Wolf Agent
slug: arctic-wolf-agent
category: endpoint-security
summary: Arctic Wolf telemetry and response agent for managed security operations on Windows, macOS, and Linux.
vendor: Arctic Wolf
website: https://arcticwolf.com/solutions/arctic-wolf-agent/
supported_os:
- name: Windows
  scope: Arctic Wolf Agent Manager and scout-client Windows process.
  source: https://docs.arcticwolf.com/en/arctic-wolf-agent/arctic-wolf-agent/verify-agent/agent-hash-values/hash-values-for-agent-files/agent-hash-values---windows
  source_party: first-party
- name: macOS
  scope: Arctic Wolf Agent scout-client Mac process.
  source: https://docs.arcticwolf.com/en/arctic-wolf-agent/arctic-wolf-agent/agent-operations/agent-processes/agent-processes---macos
  source_party: first-party
- name: Linux
  scope: Arctic Wolf Agent scout-client Linux process.
  source: https://docs.arcticwolf.com/de-de/arctic-wolf-agent/arctic-wolf-agent/agent-operations/agent-processes/agent-processes---linux
  source_party: first-party
indicators:
  binaries:
  - value: scout-client.exe
    role: Core Windows agent manager
    source: https://docs.arcticwolf.com/en/arctic-wolf-agent/arctic-wolf-agent/verify-agent/agent-hash-values/hash-values-for-agent-files/agent-hash-values---windows
    source_party: first-party
  - value: scout-desktop.exe
    role: Optional desktop helper
    source: https://docs.arcticwolf.com/en/arctic-wolf-agent/arctic-wolf-agent/verify-agent/agent-hash-values/hash-values-for-agent-files/agent-hash-values---windows
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\Arctic Wolf Networks\Agent\scout-client.exe
    role: Core Windows agent manager
    source: https://docs.arcticwolf.com/en/arctic-wolf-agent/arctic-wolf-agent/verify-agent/agent-hash-values/hash-values-for-agent-files/agent-hash-values---windows
    source_party: first-party
  - value: C:\Program Files (x86)\Arctic Wolf Networks\Agent\scout-desktop.exe
    role: Optional desktop helper
    source: https://docs.arcticwolf.com/en/arctic-wolf-agent/arctic-wolf-agent/verify-agent/agent-hash-values/hash-values-for-agent-files/agent-hash-values---windows
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: scout-client
      role: Core Mac agent manager
      source: https://docs.arcticwolf.com/en/arctic-wolf-agent/arctic-wolf-agent/agent-operations/agent-processes/agent-processes---macos
      source_party: first-party
    paths:
    - value: /Library/ArcticWolfNetworks/Agent/bin/scout-client
      role: Core Mac agent manager
      source: https://docs.arcticwolf.com/en/arctic-wolf-agent/arctic-wolf-agent/agent-operations/agent-processes/agent-processes---macos
      source_party: first-party
  Linux:
    processes:
    - value: scout-client
      role: Core Linux agent manager
      source: https://docs.arcticwolf.com/de-de/arctic-wolf-agent/arctic-wolf-agent/agent-operations/agent-processes/agent-processes---linux
      source_party: first-party
    paths:
    - value: /var/arcticwolfnetworks/agent/bin/scout-client
      role: Core Linux agent manager
      source: https://docs.arcticwolf.com/de-de/arctic-wolf-agent/arctic-wolf-agent/agent-operations/agent-processes/agent-processes---linux
      source_party: first-party
recent_research: []
updated: '2026-12-10'
updated_utc: '2026-12-10T16:05:28Z'
---

# Arctic Wolf Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Arctic%20Wolf%20Agent). No exact Arctic Wolf Agent CPE was verified; Cylance/Aurora endpoint CPEs are a separate product lineage.

## Application brief

The Arctic Wolf Agent supplies endpoint telemetry and management for Arctic Wolf security operations, including optional OSSEC and osquery modules. It is distinct from CylancePROTECT or Arctic Wolf Aurora Endpoint Security, which has a different product lineage and package. One Arctic Wolf Agent card covers the core scout-client across desktop OSes.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files (x86)\Arctic Wolf Networks\Agent\scout-client.exe` | Core Windows agent manager | [vendor](https://docs.arcticwolf.com/en/arctic-wolf-agent/arctic-wolf-agent/verify-agent/agent-hash-values/hash-values-for-agent-files/agent-hash-values---windows) |
| `C:\Program Files (x86)\Arctic Wolf Networks\Agent\scout-desktop.exe` | Optional desktop helper (context only) | [vendor](https://docs.arcticwolf.com/en/arctic-wolf-agent/arctic-wolf-agent/verify-agent/agent-hash-values/hash-values-for-agent-files/agent-hash-values---windows) |

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/Library/ArcticWolfNetworks/Agent/bin/scout-client` | Core Mac agent manager | [vendor](https://docs.arcticwolf.com/en/arctic-wolf-agent/arctic-wolf-agent/agent-operations/agent-processes/agent-processes---macos) |

### Linux endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/var/arcticwolfnetworks/agent/bin/scout-client` | Core Linux agent manager | [vendor](https://docs.arcticwolf.com/de-de/arctic-wolf-agent/arctic-wolf-agent/agent-operations/agent-processes/agent-processes---linux) |

## Network telemetry

The agent enrolls to organization-specific Arctic Wolf management infrastructure and sends events and heartbeat data; check the `customer.json` registration information and management DNS from the deployment. Match process image, expected installation tree, service status, and current enrollment before attributing outbound sessions.

## Signing certificates

Arctic Wolf publishes per-release hashes for agent files, but a hash is not a persistent signing certificate. The reviewed public inventory does not give a current Windows Authenticode subject, Mac Developer ID fingerprint, or Linux package-signing key.

## Company and iconography

A [third-party company profile](https://research.contrary.com/company/arctic-wolf) dates Arctic Wolf to 2012 in the United States; [Arctic Wolf leadership](https://arcticwolf.com/company/companyleadership/) provides publisher lineage. The current product site supplies logo and iconography; core agent may have no user-facing icon.

## Analyst notes

The Windows x86 path is normal for 64-bit Windows; 32-bit builds can use `C:\Program Files`. Optional osquery and OSSEC modules are shared technology and must not be treated as Arctic Wolf evidence without the enclosing Agent path. `client.keys` indicates registration but is sensitive; do not collect its contents for inventory.

## TPRM intake considerations

**Potential risk.** The agent operates with elevated visibility and may support response actions. Optional modules change data collection and performance, while management outage or tampering can reduce monitoring.

**Questions and evidence to request.** Request subscribed MDR/VM modules, data collection scope, server region, agent enrollment and key protection, response authority and approval, operator roles/MFA, log retention, update signing, uninstall protection, subprocessors, and incident notification.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:05:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story was verified in the six-month review window. Recheck current advisories and incident research before treating this as exhaustive.
