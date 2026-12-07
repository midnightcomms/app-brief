---
title: Nezha
slug: nezha
category: rmm
summary: Self-hosted server-monitoring dashboard with persistent agents and remote terminal and task
  capabilities.
vendor: Nezha project
website: https://nezha.wiki/
supported_os:
- name: Windows
  scope: Official PowerShell installer deploys a Windows agent service.
  source: https://github.com/nezhahq/scripts/blob/main/agent/install.ps1
  source_party: first-party
- name: Linux
  scope: Official shell installer deploys an agent under /opt/nezha.
  source: https://github.com/nezhahq/scripts/blob/main/agent/install.sh
  source_party: first-party
- name: macOS
  scope: Agent guide describes macOS installation; exact installed agent path is not established
    in this review.
  source: https://nezha.wiki/en_US/guide/agent
  source_party: first-party
indicators:
  binaries:
  - value: nezha-agent.exe
    role: Official Windows agent service executable.
    source: https://github.com/nezhahq/scripts/blob/main/agent/install.ps1
    source_party: first-party
  paths:
  - value: C:\nezha\nezha-agent.exe
    role: Official PowerShell installer destination and service image.
    source: https://github.com/nezhahq/scripts/blob/main/agent/install.ps1
    source_party: first-party
  - value: C:\nezha\config.yml
    role: Agent configuration file observed in product research; verify before relying on it.
    source: https://lolrmm.io/tools/nezha/
    source_party: third-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  Linux:
    processes:
    - value: nezha-agent
      role: Installed Linux monitoring agent.
      source: https://github.com/nezhahq/scripts/blob/main/agent/install.sh
      source_party: first-party
    paths:
    - value: /opt/nezha/agent/nezha-agent
      role: Official Linux installer destination.
      source: https://github.com/nezhahq/scripts/blob/main/agent/install.sh
      source_party: first-party
    - value: /etc/systemd/system/nezha-agent.service
      role: Agent service unit named in installer.
      source: https://github.com/nezhahq/scripts/blob/main/agent/install.sh
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:00:26Z'
---

# Nezha

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Nezha). NVD keyword review did not establish an exact Nezha endpoint-agent CPE; absence of a CPE is not proof of no vulnerabilities.

## Application brief

[Nezha](https://nezha.wiki/) pairs a self-hosted dashboard with enrolled host agents. The agent sends system metrics and can support remote terminal, file, and scheduled task functions, so an installation represents privileged management access. The [project agent guide](https://nezha.wiki/en_US/guide/agent) establishes the deployment model; [LOLRMM](https://lolrmm.io/tools/nezha/) independently lists the software as dual-use RMM.

## Endpoint footprint

The [first-party Windows installer](https://github.com/nezhahq/scripts/blob/main/agent/install.ps1) downloads `nezha-agent.exe`, moves it to `C:\nezha\nezha-agent.exe`, and invokes `service install`. Its Linux [installer](https://github.com/nezhahq/scripts/blob/main/agent/install.sh) uses `/opt/nezha/agent/nezha-agent` and a `nezha-agent` service. These exact paths qualify the process hunts; the dashboard binary is a separate server role. macOS installation is documented, but this review did not verify a stable macOS process path or launch item, so no macOS path hunt is generated.

## Operating system support

**Windows**, **Linux**, **macOS**. Deployment type and installer options may change paths.

## Network telemetry

The [agent guide](https://nezha.wiki/en_US/guide/agent) instructs an operator to supply a dashboard endpoint and enrollment secret. That destination varies by installation; project sites, GitHub download hosts, and campaign-specific addresses are not universal Nezha agent endpoints. Join long-lived outbound sessions to the local agent process and inspect the approved dashboard identity and enrollment record.

## Signing certificates

No reusable first-party Windows signing certificate or stable signer was established for the agent. Check the local file signature and hash against the deployment package; a legitimate build may be unsigned or locally repackaged.

## Company and iconography

Nezha is an open-source project. The [project repository](https://github.com/nezhahq/nezha) is the appropriate source for its current name and iconography; repository creation in 2019 is a project-history marker, not a company incorporation date. A legal publisher founding year and country were not established.

## Analyst notes

Separate approved server-monitoring rollouts from unauthorized remote administration. Review service creation time, parent installer, dashboard URL and certificate, agent enrollment token handling, remote-task history, and operator accounts. Historical Huntress reporting on Nezha abuse predates this six-month research window and should not be converted into a universal campaign domain rule.

## TPRM intake considerations

Ask who operates the dashboard and stores host metrics, where it is hosted, whether operator roles have MFA, how terminal and file tasks are approved and logged, how secrets are rotated, and how agents are updated or removed. Map each agent to a business owner and require change records for new dashboard connections.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:00:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or malware-research story dated within the six-month window was verified in this review. Historical reporting and the LOLRMM classification remain useful context but are not listed as current findings.

## Credits and sources

- [https://github.com/nezhahq/scripts/blob/main/agent/install.ps1](https://github.com/nezhahq/scripts/blob/main/agent/install.ps1) (First party; Windows install path and process)
- [https://github.com/nezhahq/scripts/blob/main/agent/install.sh](https://github.com/nezhahq/scripts/blob/main/agent/install.sh) (First party; Linux install path)
- [https://nezha.wiki/en_US/guide/agent](https://nezha.wiki/en_US/guide/agent) (First party; agent capabilities and OS)
- [https://lolrmm.io/tools/nezha/](https://lolrmm.io/tools/nezha/) (Third party; independent RMM identity)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party; LOLRMM project credit)
