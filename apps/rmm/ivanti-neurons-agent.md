---
title: Ivanti Neurons Agent
slug: ivanti-neurons-agent
vendor: Ivanti, Inc.
website: https://www.ivanti.com/products/ivanti-neurons
summary: Cloud-managed endpoint agent for Ivanti Neurons policy, inventory, patching and remote actions.
category: rmm
supported_os:
- name: Windows
  scope: Installed Ivanti Cloud Agent with STAgent service process and optional user interface.
  source: https://help.ivanti.com/ht/help/en_us/cloud/vnow/agent-deployment.htm
  source_party: first-party
- name: macOS
  scope: Ivanti Neurons Agent package and stagentctl management utility; persistent process name
    unverified.
  source: https://help.ivanti.com/ht/help/en_us/cloud/vnow/agent-deployment.htm
  source_party: first-party
- name: Linux
  scope: Ivanti Cloud Agent package with ivanticloudagent.service and stagentd startup program.
  source: https://help.ivanti.com/ht/help/en_us/cloud/vnow/agent-deployment.htm
  source_party: first-party
indicators:
  binaries:
  - value: STAgent.exe
    role: Windows Neurons Agent process; also used by predecessor products, so require the Ivanti
      Cloud Agent path.
    source: https://www.advanceduninstaller.com/Ivanti-Neurons-Agent-46f8f2fbee1e86c1273eadc99e2d7da2-application.htm
    source_party: third-party
    detect: true
  - value: STAgentManagement.exe
    role: Windows management and uninstaller utility; installation context only.
    source: https://help.ivanti.com/ht/help/en_us/cloud/vnow/agent-management.htm
    source_party: first-party
    detect: false
  - value: STUILauncher.exe
    role: Optional Windows end-user UI launcher, not the core service.
    source: https://docs.ivanti.com/neurons/help/en_us/1076
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Ivanti\Ivanti Cloud Agent\STAgent.exe
    role: Observed Neurons Agent image path, version 3.3.489.0.
    source: https://www.advanceduninstaller.com/Ivanti-Neurons-Agent-46f8f2fbee1e86c1273eadc99e2d7da2-application.htm
    source_party: third-party
    detect: true
  - value: C:\Program Files\Ivanti\Ivanti Cloud Agent\STAgentManagement.exe
    role: Vendor-documented Windows management utility.
    source: https://help.ivanti.com/ht/help/en_us/cloud/vnow/agent-management.htm
    source_party: first-party
    detect: false
  - value: C:\Program Files\Ivanti\Ivanti Cloud Agent\STUILauncher.exe
    role: Vendor-documented optional Windows UI.
    source: https://docs.ivanti.com/neurons/help/en_us/1076
    source_party: first-party
    detect: false
  domains:
  - value: agentreg.ivanticloud.com
    role: Agent registration service; require agent-process or installation corroboration.
    source: https://help.ivanti.com/ht/help/en_us/cloud/vnow/platform-allowlist.htm
    source_party: first-party
    detect: false
  - value: agentsync.ivanticloud.com
    role: Agent synchronization service; shared platform destination.
    source: https://help.ivanti.com/ht/help/en_us/cloud/vnow/platform-allowlist.htm
    source_party: first-party
    detect: false
  - value: download.ivanticloud.com
    role: Agent content/update endpoint; shared platform destination.
    source: https://help.ivanti.com/ht/help/en_us/cloud/vnow/platform-allowlist.htm
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ivanti%20Neurons%20Agent
  scope_note: An exact NVD CPE dictionary search for Ivanti Neurons Agent returned zero entries on
    this review date; Ivanti Endpoint Manager and Neurons ITSM CPEs are different products.
cve_snapshot:
  checked_utc: '2026-12-08T22:13:22Z'
  window_start_utc: '2026-06-08'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:24Z'
platform_indicators:
  macOS:
    processes:
    - value: stagentctl
      role: Administrative CLI only; not a resident process detection.
      source: https://help.ivanti.com/ht/help/en_us/cloud/vnow/agent-management.htm
      source_party: first-party
      detect: false
    paths:
    - value: /usr/local/com.ivanti.cloud.agent/IvantiAgent/bin/stagentctl
      role: Vendor-documented management utility.
      source: https://help.ivanti.com/ht/help/en_us/cloud/vnow/agent-management.htm
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: stagentd
      role: Startup program for ivanticloudagent.service.
      source: https://help.ivanti.com/ht/help/en_us/cloud/vnow/agent-deployment.htm
      source_party: first-party
      detect: true
    paths:
    - value: /opt/ivanti/cloudagent/run/agent
      role: Agent service working directory, not a verified executable path.
      source: https://help.ivanti.com/ht/help/en_us/cloud/vnow/agent-deployment.htm
      source_party: first-party
      detect: false
    - value: /opt/ivanti/cloudagent/bin/
      role: Vendor-documented stagentctl CLI directory.
      source: https://docs.ivanti.com/neurons/help/en_us/1076
      source_party: first-party
      detect: false
windows_process_path_guard: true
---

# Ivanti Neurons Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ivanti%20Neurons%20Agent). An exact NVD CPE dictionary search for Ivanti Neurons Agent returned zero entries on this review date; Ivanti Endpoint Manager and Neurons ITSM CPEs are different products.

## Application brief

Ivanti Neurons is a cloud endpoint-management platform. Its Neurons Agent registers a device to a tenant, retrieves policy and capability modules, reports health and inventory, and can execute patch or administrative work. The Neurons agent is distinct from the legacy Ivanti Endpoint Manager LDClient agent already cataloged separately. Optional capabilities change the child processes and local permissions.

## Endpoint footprint

A third-party version 3.3.489.0 installation census lists `C:\Program Files\Ivanti\Ivanti Cloud Agent\STAgent.exe`, while Ivanti documents the same installation root for `STAgentManagement.exe` and optional `STUILauncher.exe`. On macOS Ivanti documents `/usr/local/com.ivanti.cloud.agent/IvantiAgent/bin/stagentctl` for agent management; this is a command utility, not proof of a resident process. On Linux Ivanti documents `ivanticloudagent.service`, startup program `stagentd`, and `/opt/ivanti/cloudagent/run/agent` work directory. No macOS resident process was verified.

## Operating system support

- **Windows:** Installed Ivanti Cloud Agent with STAgent service process and optional user interface. ([source](https://help.ivanti.com/ht/help/en_us/cloud/vnow/agent-deployment.htm); first-party).
- **macOS:** Ivanti Neurons Agent package and stagentctl management utility; persistent process name unverified. ([source](https://help.ivanti.com/ht/help/en_us/cloud/vnow/agent-deployment.htm); first-party).
- **Linux:** Ivanti Cloud Agent package with ivanticloudagent.service and stagentd startup program. ([source](https://help.ivanti.com/ht/help/en_us/cloud/vnow/agent-deployment.htm); first-party).

## Network telemetry

The [Ivanti allowlist](https://help.ivanti.com/ht/help/en_us/cloud/vnow/platform-allowlist.htm) names `agentreg.ivanticloud.com`, `agentsync.ivanticloud.com`, and `download.ivanticloud.com`; platform MQTT traffic generally uses TCP 8883 or 443. Landscape-specific tenant endpoints vary. Correlate these destinations with installed agent inventory, process identity, policy/enrollment records, and proxy configuration; the destinations alone do not prove this product is installed.

## Signing certificates

No product-scoped current Authenticode leaf certificate or verified signer subject was established for the Neurons Agent image. The Ivanti company name on a third-party program inventory is publisher metadata and must not be treated as a certificate observation.

## Company and iconography

[Ivanti’s LANDESK history](https://www.ivanti.com/company/history/landesk) says LANDESK and HEAT Software combined to form Ivanti in 2017; the resulting publisher is US-based. Ivanti’s orange wordmark and Neurons product branding identify the vendor and management platform, not a unique endpoint artifact.

## Analyst notes

`STAgent.exe` also appears in earlier Shavlik, VMware and LANDESK products. Match it under `Ivanti Cloud Agent` and, where possible, corroborate installed program identity and service. A macOS `stagentctl` invocation is an administration event; do not generate a persistent macOS process rule from it. Linux `stagentd` is a generic-looking name and needs its service/work-directory context.

## TPRM intake considerations

Request platform tenant geography, enrollment-key expiry and revocation, agent policy and remote-action RBAC, MFA, script execution permissions, patch source approval, asset and user telemetry, MQTT/proxy access, endpoint privilege model, audit trail, update signing and rollback, incident notification, subprocessors, data retention and agent removal.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:13:22Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No Neurons Agent-specific security or malware research story published during the reviewed six-month window was verified. Ivanti vulnerability coverage for unrelated server and appliance products should not be assigned to this agent.

## Sources and credits

- [Agent deployment and OS coverage](https://help.ivanti.com/ht/help/en_us/cloud/vnow/agent-deployment.htm) (first-party)
- [Agent management and OS paths](https://help.ivanti.com/ht/help/en_us/cloud/vnow/agent-management.htm) (first-party)
- [Agent UI and stagentctl paths](https://docs.ivanti.com/neurons/help/en_us/1076) (first-party)
- [Agent network allowlist](https://help.ivanti.com/ht/help/en_us/cloud/vnow/platform-allowlist.htm) (first-party)
- [Observed Neurons installation file census](https://www.advanceduninstaller.com/Ivanti-Neurons-Agent-46f8f2fbee1e86c1273eadc99e2d7da2-application.htm) (third-party)
- [Ivanti company formation history](https://www.ivanti.com/company/history/landesk) (first-party)
