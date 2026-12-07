---
title: Borealis
slug: borealis
category: rmm
summary: Self-hosted remote-management platform with a persistent Windows or Linux endpoint agent.
vendor: bunny-lab-io project
website: https://github.com/bunny-lab-io/Borealis
supported_os:
- name: Windows
  scope: Windows service installer copies the agent to a fixed path.
  source: https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_windows.go
  source_party: first-party
- name: Linux
  scope: Unix service installer copies an agent under /opt/Borealis.
  source: https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_unix.go
  source_party: first-party
indicators:
  binaries:
  - value: Agent.exe
    role: Generic Windows agent image name; require full default path.
    source: https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_windows.go
    source_party: first-party
  paths:
  - value: C:\Borealis\Agent.exe
    role: Windows service image copied by project installer.
    source: https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_windows.go
    source_party: first-party
  - value: C:\Borealis\agent.json
    role: Enrollment configuration in project source; context only.
    source: https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_windows.go
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  Linux:
    processes:
    - value: Agent
      role: Generic image name; full path required.
      source: https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_unix.go
      source_party: first-party
      detect: false
    paths:
    - value: /opt/Borealis/Agent/Agent
      role: Linux agent binary copied by service installer.
      source: https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_unix.go
      source_party: first-party
    - value: /etc/systemd/system/borealis-agent.service
      role: Linux persistence unit; context only.
      source: https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_unix.go
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:00:26Z'
---

# Borealis

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Borealis+RMM). No exact Borealis RMM agent CPE was established from the NVD Dictionary keyword review.

## Application brief

[Borealis](https://github.com/bunny-lab-io/Borealis) is a self-hosted management platform with an enrolled endpoint agent. The reviewed [Windows service code](https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_windows.go) and [Unix service code](https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_unix.go) install persistent agents and update/watchdog components. The project README describes management functions; presence identifies an installed control channel, not authorization for a specific operator.

## Endpoint footprint

The [Windows installer](https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_windows.go) names service `BorealisAgent` and copies its image to `C:\Borealis\Agent.exe`. [Linux source](https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_unix.go) installs `/opt/Borealis/Agent/Agent` and a `borealis-agent.service` unit. `Agent.exe` and `Agent` are generic basenames; detection is bound to product-specific paths. No macOS agent installation was established in the reviewed source.

## Operating system support

**Windows**, **Linux**. Deployment type and installer options may change paths.

## Network telemetry

The [project source](https://github.com/bunny-lab-io/Borealis) is self-hosted and uses operator-provided enrollment/server settings. No fixed vendor connection domain was established; do not hunt GitHub or project branding hostnames as agent egress. Pair local agent paths with the configured server and investigate unexpected remote-management sessions.

## Signing certificates

No stable code-signing publisher or reusable leaf certificate was established for self-built Borealis agents. Verify the deployed binary against the organization-approved build and its local signature, if present.

## Company and iconography

Borealis is an open-source repository under bunny-lab-io. The [repository](https://github.com/bunny-lab-io/Borealis) contains its current visual identity; its 2025 creation date is a repository-history marker, not a company founding date. No legal company domicile was established.

## Analyst notes

Review `BorealisAgent` service creation and updater/watchdog jobs together with the exact executable path. A generic Agent.exe filename alone is not product-specific. Validate the server owner, deployment record, agent build hash, and remote activity.

## TPRM intake considerations

Ask who administers the self-hosted server, where enrollment secrets reside, whether operators use MFA and role separation, how sessions and script actions are logged, how self-built agents are signed and updated, and how offboarding removes the service, agent, and credentials.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:00:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or malware-research story dated within the six-month window was verified in this review. Historical reporting and the LOLRMM classification remain useful context but are not listed as current findings.

## Credits and sources

- [https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_windows.go](https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_windows.go) (First party; Windows service source)
- [https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_unix.go](https://github.com/bunny-lab-io/Borealis/blob/19288159199132f29d276e4dbbbfa694807987ff/Data/Agent/internal/runtime/service_unix.go) (First party; Linux service source)
- [https://github.com/bunny-lab-io/Borealis](https://github.com/bunny-lab-io/Borealis) (First party; product source and branding)
- [https://lolrmm.io/tools/borealis/](https://lolrmm.io/tools/borealis/) (Third party; independent RMM classification)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party; LOLRMM project credit)
