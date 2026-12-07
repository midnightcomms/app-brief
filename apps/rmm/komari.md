---
title: Komari
slug: komari
category: rmm
summary: Self-hosted server-status console with installed telemetry agents and configurable remote
  operations.
vendor: Komari Monitor project
website: https://github.com/komari-monitor/komari
supported_os:
- name: Windows
  scope: PowerShell installer creates a Windows komari-agent service.
  source: https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.ps1
  source_party: first-party
- name: Linux
  scope: Shell installer supports systemd or user service modes.
  source: https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.sh
  source_party: first-party
- name: macOS
  scope: Shell installer supports Darwin and launchd; location may vary by privilege.
  source: https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.sh
  source_party: first-party
indicators:
  binaries:
  - value: komari-agent.exe
    role: Installed Windows agent executable.
    source: https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.ps1
    source_party: first-party
  paths:
  - value: C:\Program Files\Komari\komari-agent.exe
    role: Default 64-bit PowerShell install path; --install-dir can override it.
    source: https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.ps1
    source_party: first-party
  - value: C:\Program Files\Komari\nssm.exe
    role: Optional NSSM service wrapper downloaded by installer; shared utility, context only.
    source: https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.ps1
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  Linux:
    processes:
    - value: agent
      role: Generic executable name; use full path for hunting.
      source: https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.sh
      source_party: first-party
      detect: false
    paths:
    - value: /opt/komari/agent
      role: Default root-install agent path.
      source: https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.sh
      source_party: first-party
  macOS:
    processes:
    - value: agent
      role: Generic executable name; use full path for hunting.
      source: https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.sh
      source_party: first-party
      detect: false
    paths:
    - value: /usr/local/komari/agent
      role: Default writable system install path; unprivileged mode can use a user directory.
      source: https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.sh
      source_party: first-party
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:00:26Z'
---

# Komari

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Komari). No exact Komari endpoint-agent CPE was identified in the NVD Dictionary keyword review.

## Application brief

[Komari](https://github.com/komari-monitor/komari) is a self-hosted monitoring console whose separate [agent](https://github.com/komari-monitor/komari-agent) reports host status. The agent installation scripts create persistent services and accept server-specific arguments. Capabilities and permissions depend on the deployed version and server settings; treat it as a remote management surface when enabled. [LOLRMM](https://lolrmm.io/tools/komari/) tracks its dual-use identity.

## Endpoint footprint

The [Windows installer](https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.ps1) defaults to `C:\Program Files\Komari\komari-agent.exe`, uses an NSSM wrapper when needed, and creates service `komari-agent`; both install directory and service name are overrideable. The [Unix installer](https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.sh) uses `/opt/komari/agent` for a privileged Linux install and `/usr/local/komari/agent` for a writable macOS system install. The Unix image basename `agent` is generic, so the generated hunts rely on exact paths. Linux user installs may use `~/.local/share/komari`; macOS unprivileged installs can use `~/.komari`, and neither home path is a global literal detection.

## Operating system support

**Windows**, **Linux**, **macOS**. Deployment type and installer options may change paths.

## Network telemetry

The [installer scripts](https://github.com/komari-monitor/komari-agent) accept server arguments and install from GitHub releases. No universal Komari dashboard hostname was established; GitHub is a download source, not an enrolled agent endpoint. Relate agent egress to its command line and the approved self-hosted server.

## Signing certificates

No stable publisher leaf certificate or signer was verified for Komari agent releases. NSSM is a separate wrapper with its own provenance; its signer must not be attributed to Komari.

## Company and iconography

Komari Monitor is an open-source project whose [repository](https://github.com/komari-monitor/komari) supplies its branding and interface assets. The repository was created in 2025, but that is not a legal company founding date; country of incorporation was not established.

## Analyst notes

Look for `komari-agent` service additions, changes to the install directory or server argument, and the process/path pair. A standalone `agent` process or NSSM execution is not enough to identify this product. Verify local owner, server tenant, deployment method, and update history.

## TPRM intake considerations

Ask for dashboard hosting and data residency, agent update provenance, service privileges, remote-task controls, MFA and operator authorization, retention of host metrics, audit logs, endpoint offboarding, and the effect of a compromised dashboard on the managed fleet.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:00:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or malware-research story dated within the six-month window was verified in this review. Historical reporting and the LOLRMM classification remain useful context but are not listed as current findings.

## Credits and sources

- [https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.ps1](https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.ps1) (First party; Windows installer)
- [https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.sh](https://raw.githubusercontent.com/komari-monitor/komari-agent/main/install.sh) (First party; Unix installer)
- [https://github.com/komari-monitor/komari-agent](https://github.com/komari-monitor/komari-agent) (First party; project and agent source)
- [https://lolrmm.io/tools/komari/](https://lolrmm.io/tools/komari/) (Third party; independent product identity)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party; LOLRMM project credit)
