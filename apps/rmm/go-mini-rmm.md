---
title: Go Mini RMM
slug: go-mini-rmm
summary: Self-hosted Go remote management server and persistent Windows/Linux agent for heartbeats, command execution,
  file transfer, and process actions.
vendor: cevrimxe (Go Mini RMM project)
website: https://github.com/cevrimxe/go-mini-rmm
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T03:53:25Z'
supported_os:
- name: Windows
  scope: Repository PowerShell installer deploys a SYSTEM scheduled-task agent.
  source: https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/web/templates/install.ps1
  source_party: first-party
- name: Linux
  scope: Repository shell installer deploys a root-owned systemd agent.
  source: https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/web/templates/install.sh
  source_party: first-party
indicators:
  binaries:
  - value: agent.exe
    role: Generic Windows agent image; detect only with C:\rmm\ installation guard
    source: https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/web/templates/install.ps1
    source_party: first-party
  paths:
  - value: C:\rmm\agent.exe
    role: Windows executable downloaded by the installer and run as scheduled task RMM-Agent
    source: https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/web/templates/install.ps1
    source_party: first-party
  - value: C:\rmm\config.json
    role: Agent configuration containing deployment-specific controller URL and key; context only
    source: https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/web/templates/install.ps1
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research:
- title: 'Go Mini RMM: Security Risks, IOCs & Detection'
  url: https://lolrmm.io/tools/go-mini-rmm/
  published_utc: '2026-09-28'
  scope_note: LOLRMM static source analysis and artifact catalog; does not report malicious deployment.
platform_indicators:
  Linux:
    processes:
    - value: agent
      role: Generic Linux agent basename; require exact /opt/rmm/agent command marker
      source: https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/web/templates/install.sh
      source_party: first-party
      command_line_marker: /opt/rmm/agent
      require_marker: true
    paths:
    - value: /opt/rmm/agent
      role: Executable installed by shell installer; guard process by image/command path
      source: https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/web/templates/install.sh
      source_party: first-party
      detect: false
    - value: /etc/systemd/system/rmm-agent.service
      role: Systemd service unit; contextual installation evidence
      source: https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/web/templates/install.sh
      source_party: first-party
      detect: false
windows_process_path_guard: true
---

# Go Mini RMM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Go%20Mini%20RMM%20cevrimxe). No exact CPE was verified for the cevrimxe Go Mini RMM project. Generic RMM or unrelated Mini RMM CPEs are not an identity match.

## Application brief

[Go Mini RMM](https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/README.md) is a self-hosted Go/SQLite management system with a web dashboard and endpoint agents. The agent reports CPU, memory, and disk metrics, holds a WebSocket to the controller, receives remote commands, transfers files, and lists or kills processes. The [source executor](https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/internal/agent/executor/executor.go) runs PowerShell on Windows. The project is distinct from other products named Mini RMM; the reviewed repository and installer are the product scope.

## Operating system support

**Windows and Linux** are evidenced by separate [PowerShell](https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/web/templates/install.ps1) and [shell](https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/web/templates/install.sh) installers. No macOS installer or macOS endpoint process was confirmed in this review. The repository source is reviewed at commit `9b24b174`; installed releases and operator modifications can differ.

## Endpoint footprint

The [Windows installer](https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/web/templates/install.ps1) writes `C:\rmm\agent.exe` and `C:\rmm\config.json`, then creates startup scheduled task `RMM-Agent` as `SYSTEM`. The filename `agent.exe` is common, so detections require the `C:\rmm\` path and should also check task action and parent context. The [Linux installer](https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/web/templates/install.sh) places `agent` in `/opt/rmm/agent` and creates `/etc/systemd/system/rmm-agent.service` with that `ExecStart` as root. Its basename is also common; Linux process searches require the full path marker. Configuration values can contain enrollment secrets and are not published here.

## Network telemetry

The [router](https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/internal/server/api/router.go) defines `POST /api/v1/heartbeat`, WebSocket `GET /ws/agent`, update check/download, and agent file-transfer endpoints. The controller hostname and port are set per deployment by the operator. There is no verified shared vendor-operated runtime domain, so domain-only searches would misattribute unrelated traffic. Hunt for the exact installed image contacting an approved or unknown controller and correlate URI paths when proxy telemetry retains them.

## Signing certificates

No product-specific Windows Authenticode or macOS signing certificate, signer name, serial, or fingerprint was established. The public source and installer do not prove the identity of a downloaded agent binary. Hash the installed image, inspect its signature if present, and compare it with the operator-approved build and repository revision.

## Company and iconography

The [GitHub repository](https://github.com/cevrimxe/go-mini-rmm) identifies `cevrimxe` as project owner and was created in **2026** according to [GitHub repository metadata](https://api.github.com/repos/cevrimxe/go-mini-rmm) (Third party platform metadata). No incorporated publisher, country of origin, or distinctive official product icon was verified. The repository has no LICENSE file at the reviewed location, so redistribution and service rights should be confirmed with the maintainer; public source availability alone does not grant a license.

## Analyst notes

[LOLRMM credits Michael Haag](https://lolrmm.io/tools/go-mini-rmm/) for its 2026 static artifact analysis and expressly does not establish a malicious campaign. An `agent.exe` event alone is weak evidence; use installer path plus `RMM-Agent` task, command line, and the expected controller. The agent can perform privileged remote actions, so any deployment outside approved management hosts merits immediate account and task review.

## TPRM intake considerations

**Potential risk.** Agents execute remote commands as SYSTEM/root, move files, and can terminate processes. A self-hosted controller concentrates fleet-wide authority, and installer-driven downloads from a controller make controller integrity critical.

**Questions and evidence to request.** Identify legal maintainer and license, controller owner and hosting region, TLS and certificate validation, enrollment key lifecycle, MFA/RBAC, audit-log retention and tamper protection, agent binary provenance, update integrity, task/service permissions, access approval, file-transfer controls, incident response, and uninstall/offboarding proof. Verify any claim of independent security testing before relying on it.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Go Mini RMM: Security Risks, IOCs & Detection](https://lolrmm.io/tools/go-mini-rmm/) — LOLRMM, Michael Haag, 2026-09-28. Static repository review with Windows and Linux artifacts; no observed malicious use is asserted. No other product-specific threat report in the six-month window was verified.

## Sources

- [LOLRMM Go Mini RMM research](https://lolrmm.io/tools/go-mini-rmm/) (Third party; credited to Michael Haag)
- [Project README](https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/README.md) (First party)
- [Windows installer](https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/web/templates/install.ps1) (First party)
- [Linux installer](https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/web/templates/install.sh) (First party)
- [Agent executor](https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/internal/agent/executor/executor.go) (First party)
- [Server router](https://github.com/cevrimxe/go-mini-rmm/blob/9b24b1749b5dac0a14bee4ce026181cec0843a08/internal/server/api/router.go) (First party)
- [Repository metadata](https://api.github.com/repos/cevrimxe/go-mini-rmm) (Third party platform metadata)
