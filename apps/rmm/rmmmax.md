---
title: RMMmax
slug: rmmmax
vendor: RMMmax
website: https://rmmmax.com/
summary: RMM platform with Windows, macOS and Linux agents for monitoring, commands and software management.
category: rmm
supported_os:
- name: Windows
  scope: Windows Agent Service in vendor installer.
  source: https://rmmmax.com/docs/rmmmax-agent-service/installation/download-agent-service/
  source_party: first-party
- name: macOS
  scope: Mac agent service installation.
  source: https://rmmmax.com/docs/rmmmax-agent-service/installation/mac-osx-downlload-installation/
  source_party: first-party
- name: Linux
  scope: Python-based agent service and systemd unit.
  source: https://rmmmax.com/docs/rmmmax-agent-service/installation/linux-download-installation/
  source_party: first-party
indicators:
  binaries:
  - value: RMMmaxAgentService.exe
    role: Windows resident agent service.
    source: https://lolrmm.io/tools/rmmmax/
    source_party: third-party
  paths:
  - value: C:\ProgramData\rmmmax\AgentService\RMMmaxAgentService.exe
    role: Windows Agent Service path in package analysis.
    source: https://lolrmm.io/tools/rmmmax/
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: rmmmax-agent
      role: Python wrapper for macOS background agent.
      source: https://lolrmm.io/tools/rmmmax/
      source_party: third-party
    paths:
    - value: /Applications/RMMmax Agent.app/Contents/MacOS/RMMmax Agent
      role: Mac registration UI bundle; context only.
      source: https://lolrmm.io/tools/rmmmax/
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: rmmmax-agent
      role: Linux agent command and systemd service.
      source: https://rmmmax.com/docs/rmmmax-agent-service/installation/linux-download-installation/
      source_party: first-party
    paths:
    - value: /usr/local/bin/rmmmax-agent
      role: Linux agent launcher path.
      source: https://rmmmax.com/docs/rmmmax-agent-service/installation/linux-download-installation/
      source_party: first-party
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# RMMmax

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=rmmmax). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

RMMmax is a cloud RMM operating layer for MSPs and internal IT, with monitoring, remote scripts and commands, patch and software operations, and client/location inventory across desktop operating systems. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

LOLRMM package analysis identifies `RMMmaxAgentService.exe` at `C:\ProgramData\rmmmax\AgentService\` on Windows. Vendor Linux documentation installs `/usr/local/bin/rmmmax-agent` and data under `/var/rmmmax/agentservice/`. The Mac vendor guide describes a Python daemon and an app-bundle registration UI; LOLRMM identifies a wrapper named `rmmmax-agent`, but the exact launch path should be checked against the installed build.

## Operating system support

Windows: Windows Agent Service in vendor installer.; macOS: Mac agent service installation.; Linux: Python-based agent service and systemd unit.

## Network telemetry

Agents authenticate to the RMMmax account/backend; `app.rmmmax.com` hosts a console and installer download, not necessarily the only runtime endpoint. Attribute observed traffic to the contracted tenant rather than treating the site domain as a universal agent IOC.

## Signing certificates

LOLRMM observes `Plugins4 LLC` as signer on a sampled `RMMmaxAgentService.exe`, with a Sectigo chain. The catalog records only the signer name because its sample does not establish a reusable leaf certificate for all versions.

## Company and iconography

RMMmax markets itself to MSPs and internal IT with a blue dashboard and wordmark on its official site. Its company profile lists a 2022 start and Rockledge, Florida headquarters; these are third-party company claims, distinct from the Plugins4 signer on a sampled agent.

## Analyst notes

Agent check-ins and command execution can be legitimate fleet maintenance. Verify client/location registration, service install source, account MFA, job history and whether remote execution was approved.

## TPRM intake considerations

Request tenant ownership, technician MFA/RBAC, script approvals, device grouping, logging/retention, regional processing, agent update and certificate policy, incident notice, backup and endpoint offboarding.

**Intake evidence requests**

- Which client/location scopes can each RMMmax technician administer?
- Show MFA, command/script approvals and agent registration evidence.
- Provide check-in, job-result and remote-action logs with retention and data region.
- How are Windows, macOS and Linux agent tokens revoked and services removed?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Credits and sources

- [RMMmax Windows installation](https://rmmmax.com/docs/rmmmax-agent-service/installation/download-agent-service/) (First Party)
- [RMMmax Linux installation](https://rmmmax.com/docs/rmmmax-agent-service/installation/linux-download-installation/) (First Party)
- [RMMmax company profile](https://www.linkedin.com/company/rmmmax) (Third Party)
- [LOLRMM RMMmax record](https://lolrmm.io/tools/rmmmax/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
