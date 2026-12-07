---
title: Roster
slug: roster
summary: Self-hosted Go RMM for endpoint inventory, monitoring, patching, remote terminal and desktop, file operations,
  and fleet automation.
vendor: Thomas Peterson (Roster project)
website: https://roster-rmm.dev/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T03:53:25Z'
supported_os:
- name: Windows
  scope: Repository deployment script installs agent.exe as the roster-agent Windows service.
  source: https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/windows/install-agent.ps1
  source_party: first-party
- name: Linux
  scope: Project systemd unit runs roster-agent from /usr/local/bin.
  source: https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/linux/pc-inventory-agent.service
  source_party: first-party
- name: macOS
  scope: Project LaunchDaemon plist runs roster-agent from /usr/local/bin.
  source: https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/macos/com.pc-inventory.agent.plist
  source_party: first-party
indicators:
  binaries:
  - value: agent.exe
    role: Generic Windows installed agent image; requires C:\Program Files\Roster path guard
    source: https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/windows/install-agent.ps1
    source_party: first-party
  - value: agent-windows-amd64.exe
    role: Distribution filename in Windows install script; not the installed service image
    source: https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/windows/install-agent.ps1
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Roster\agent.exe
    role: Installed Windows service executable from deployment script
    source: https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/windows/install-agent.ps1
    source_party: first-party
  - value: C:\ProgramData\Roster\agent.yaml
    role: Agent server URL and enrollment token configuration; context only
    source: https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/windows/install-agent.ps1
    source_party: first-party
    detect: false
  - value: C:\ProgramData\Roster\agent-state.json
    role: Agent state path set by deployment script; context only
    source: https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/windows/install-agent.ps1
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research:
- title: Roster – RMM Abuse, Detection & IOCs
  url: https://lolrmm.io/tools/roster/
  published_utc: '2026-09-28'
  scope_note: LOLRMM source artifact inventory only; no malicious deployment established. Its AGPL license label
    conflicts with current MIT repository license.
platform_indicators:
  Linux:
    processes:
    - value: roster-agent
      role: Linux agent process from repository systemd unit
      source: https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/linux/pc-inventory-agent.service
      source_party: first-party
    paths:
    - value: /usr/local/bin/roster-agent
      role: Linux ExecStart binary from supplied systemd unit
      source: https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/linux/pc-inventory-agent.service
      source_party: first-party
    - value: /etc/systemd/system/roster-agent.service
      role: Service unit destination in project installation notes; context only
      source: https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/linux/pc-inventory-agent.service
      source_party: first-party
      detect: false
  macOS:
    processes:
    - value: roster-agent
      role: macOS agent process from LaunchDaemon ProgramArguments
      source: https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/macos/com.pc-inventory.agent.plist
      source_party: first-party
    paths:
    - value: /usr/local/bin/roster-agent
      role: macOS LaunchDaemon executable from project plist
      source: https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/macos/com.pc-inventory.agent.plist
      source_party: first-party
    - value: /Library/LaunchDaemons/com.roster.agent.plist
      role: LaunchDaemon destination from project install instructions; context only
      source: https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/macos/com.pc-inventory.agent.plist
      source_party: first-party
      detect: false
windows_process_path_guard: true
---

# Roster

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Roster%20RMM%20boonkerz). No exact NVD CPE was verified for boonkerz/roster; unrelated products named Roster must not be mapped to this agent.

## Application brief

[Roster](https://roster-rmm.dev/) is a self-hosted Go server with an embedded web interface and cross-platform agents. The [current project README](https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/README.md) describes inventory, checks, patches, scheduled tasks, remote shell, file transfer, and Windows/Linux remote desktop. Agents connect outbound to an operator-hosted controller. The product also exposes a native viewer and tray utility, but this card’s detections target the persistent endpoint agent rather than optional administrator tools.

## Operating system support

The [publisher site](https://roster-rmm.dev/) and [repository](https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/README.md) support **Windows, Linux, and macOS** agent deployment; FreeBSD is also described but is outside this catalog’s endpoint scope. The Windows, Linux, and macOS paths below are from current project deployment files at commit `6eeb8602`. Verify installed package version and operator customizations.

## Endpoint footprint

The [Windows deployment script](https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/windows/install-agent.ps1) copies `agent-windows-amd64.exe` to `C:\Program Files\Roster\agent.exe`, writes `C:\ProgramData\Roster\agent.yaml`, and invokes the binary to install the `roster-agent` service. Since `agent.exe` is generic, require the Roster install path and corroborate service configuration. The [Linux systemd unit](https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/linux/pc-inventory-agent.service) launches `/usr/local/bin/roster-agent -config /etc/roster/agent.yaml run`; the [macOS LaunchDaemon](https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/macos/com.pc-inventory.agent.plist) uses the same binary and config path with label `com.roster.agent`. Optional `roster-viewer` and `roster-tray` are separate user tools described in the README; their installation paths were not asserted.

## Network telemetry

The [project architecture](https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/README.md) uses outbound HTTPS/TLS agent check-ins with bearer tokens; on-demand remote terminal uses a WebSocket/long-poll path such as `/agent/wait`. Controller hostnames are organization configured in `agent.yaml`, so no shared destination domain is a reliable presence indicator. Correlate the guarded agent process with approved server URLs, certificate trust, enrollment timing, and remote-operation events. Avoid publishing enrollment tokens or server-specific customer domains as global IOCs.

## Signing certificates

No Windows Authenticode or macOS signing certificate subject, serial, or fingerprint was verified for a current Roster release. A public GitHub release or repository build does not establish installed binary provenance. Verify the release hash, signature if present, service image path, and internal distribution channel on managed hosts.

## Company and iconography

The [current MIT license](https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/LICENSE) credits **Thomas Peterson** and dates the work to **2026** (First party); [GitHub metadata](https://api.github.com/repos/boonkerz/roster) dates repository creation to 2026 (Third party platform metadata). No incorporated company, country of origin, or product-specific code-signing identity was established. The [publisher documentation](https://roster-rmm.dev/) uses the Roster name and dashboard imagery; this is marketing/visual context, not a binary identity. [LOLRMM](https://lolrmm.io/tools/roster/) describes an older AGPL-3.0 snapshot, so the applicable license must be confirmed against the deployed release.

## Analyst notes

[LOLRMM credits Michael Haag](https://lolrmm.io/tools/roster/) for source-based Roster artifacts and does not allege a malicious campaign. Its record reflects a September 2026 snapshot; the current [project license](https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/LICENSE) is MIT and features have expanded. For hunting, `agent.exe` is not unique; the install path plus `roster-agent` service and operator controller establish stronger attribution. A self-hosted RMM agent outside approved inventory should be investigated as privileged remote access.

## TPRM intake considerations

**Potential risk.** The controller can manage patches, run shell commands, transfer files, view screens, and collect software, hardware, and security data across a fleet. Agent credentials and controller compromise create broad endpoint impact; optional threat feeds and package data introduce additional dependencies.

**Questions and evidence to request.** Establish product maintainer/legal support and exact release license, deployment provenance, controller hosting and data residency, TLS and enrollment token rotation, MFA and RBAC, remote-session consent, privileged action approval, immutable audit retention, update integrity, vulnerability disclosure, backup/restore, customer isolation, subprocessors, and agent removal procedures.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Roster – RMM Abuse, Detection & IOCs](https://lolrmm.io/tools/roster/) — LOLRMM, Michael Haag, 2026-09-28. Static source review of endpoint artifacts; no observed malicious deployment is claimed. The current repository differs in license and feature set. No other product-specific threat report in the six-month window was verified.

## Sources

- [LOLRMM Roster research](https://lolrmm.io/tools/roster/) (Third party; credited to Michael Haag)
- [Roster project README](https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/README.md) (First party)
- [Current Windows installer](https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/windows/install-agent.ps1) (First party)
- [Linux systemd unit](https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/linux/pc-inventory-agent.service) (First party)
- [macOS LaunchDaemon](https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/deploy/macos/com.pc-inventory.agent.plist) (First party)
- [MIT license](https://github.com/boonkerz/roster/blob/6eeb8602cdb077f1e350ef77853ee5427cdf22cb/LICENSE) (First party)
- [Roster product documentation](https://roster-rmm.dev/) (First party)
- [Repository metadata](https://api.github.com/repos/boonkerz/roster) (Third party platform metadata)
