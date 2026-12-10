---
title: Cisco Secure Workload Agent
slug: cisco-secure-workload-agent
category: endpoint-security
summary: Tetration lineage host visibility and segmentation enforcement agent for Windows and Linux workloads.
vendor: Cisco
website: https://www.cisco.com/c/en/us/products/security/secure-workload/index.html
supported_os:
- name: Windows
  scope: Secure Workload on-premises 3.10 software agent.
  source: https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html
  source_party: first-party
- name: Linux
  scope: Secure Workload on-premises 3.10 software agent.
  source: https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html
  source_party: first-party
indicators:
  binaries:
  - value: CswEngine.exe
    role: Core software sensor; documented default directory plus process
    source: https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html
    source_party: first-party
  - value: TetEnfC.exe
    role: Optional policy enforcer; default directory plus process
    source: https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Cisco Tetration\CswEngine.exe
    role: Core software sensor; documented default directory plus process
    source: https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html
    source_party: first-party
  - value: C:\Program Files\Cisco Tetration\TetEnfC.exe
    role: Optional policy enforcer; default directory plus process
    source: https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html
    source_party: first-party
    detect: false
  - value: C:\ProgramData\Cisco Tetration
    role: Agent data directory
    source: https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  Linux:
    processes:
    - value: csw-agent
      role: Linux Secure Workload parent agent
      source: https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html
      source_party: first-party
    - value: tet-sensor
      role: Linux workload sensor
      source: https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html
      source_party: first-party
    - value: tet-enforcer
      role: Optional Linux policy enforcer
      source: https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html
      source_party: first-party
      detect: false
    - value: tet-main
      role: Linux workload agent coordinator
      source: https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html
      source_party: first-party
    paths:
    - value: /usr/local/tet/
      role: Linux default installation tree on most distributions
      source: https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html
      source_party: first-party
      detect: false
    - value: /opt/cisco/tetration/
      role: Ubuntu alternate installation tree
      source: https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html
      source_party: first-party
      detect: false
    - value: /var/opt/cisco/secure-workload/
      role: Agent data tree
      source: https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-10'
updated_utc: '2026-12-10T16:17:15Z'
---

# Cisco Secure Workload Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Cisco%20Secure%20Workload%20Agent). No exact agent-only CPE was verified; a Secure Workload appliance/server CPE cannot be mapped to these host agents.

## Application brief

Secure Workload agents collect workload process and network-flow context and enforce segmentation rules from a customer-controlled Secure Workload cluster. The package retains Tetration directory and process names. Sensor-only and enforcement deployments differ; do not infer enforcement from sensor presence.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files\Cisco Tetration\CswEngine.exe` | Core software sensor; documented default directory plus process | [vendor](https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html) |
| `C:\Program Files\Cisco Tetration\TetEnfC.exe` | Optional policy enforcer; default directory plus process (context only) | [vendor](https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html) |
| `C:\ProgramData\Cisco Tetration` | Agent data directory (context only) | [vendor](https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html) |

### Linux endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/usr/local/tet/` | Linux default installation tree on most distributions (context only) | [vendor](https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html) |
| `/opt/cisco/tetration/` | Ubuntu alternate installation tree (context only) | [vendor](https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html) |
| `/var/opt/cisco/secure-workload/` | Agent data tree (context only) | [vendor](https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html) |

The [publisher process table](https://www.cisco.com/c/en/us/td/docs/security/workload_security/secure_workload/user-guide/3_10/cisco-secure-workload-user-guide-on-prem-v310/post-installation-tasks-and-details-for-software-agents.html) names `csw-agent`, `tet-sensor`, `tet-enforcer`, `tet-main`, and `enforcer` for Linux. The last is too generic for a standalone detector; no single full image path is asserted.

## Network telemetry

Agents connect to the organization Secure Workload management cluster and may register to host firewall events or netlink. Validate the configured cluster FQDN and certificate, agent role, policy generation, and flow records. Generic Cisco traffic is too broad to indicate this package.

## Signing certificates

The reviewed 3.10 process exclusion table does not identify current Windows signing certificate subjects or Linux repository signing keys. Confirm on-host signed package state before signer-only detections.

## Company and iconography

[Cisco company information](https://www.cisco.com/c/en/us/about/corporate-info.html) identifies the U.S. publisher, established in 1984. Current UI branding says Secure Workload; local directories retain Tetration. The workload agent is generally headless.

## Analyst notes

The vendor lists Windows default directories separately from process names; combined full paths in this card are default-path inferences for 3.10 and should be checked against local installation. On Linux, the vendor gives exact `csw-agent`, `tet-sensor`, `tet-enforcer`, `tet-main`, and `enforcer` process names but multiple possible installation trees. Those names are product-scoped process clues; no single Linux full image path is asserted.

## TPRM intake considerations

**Potential risk.** Host telemetry and firewall enforcement can expose application topology and disrupt service when policy is wrong. Software agents run with elevated workload privileges.

**Questions and evidence to request.** Request cluster location, versions, sensor/enforcer mapping, process and flow collection, retention, segmentation change approval, admin MFA, certificate rotation, policy outage behavior, agent update signatures, and rollback procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:17:15Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story was verified in the six-month review window. Recheck current advisories and incident research before treating this as exhaustive.
