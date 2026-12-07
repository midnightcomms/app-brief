---
title: Obliance
slug: obliance
summary: Self-hosted, multi-tenant remote monitoring platform with privileged endpoint agents, remote access, patching,
  scripting, and compliance workflows.
vendor: obli-tools
website: https://ance.obli.tools/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T03:53:25Z'
supported_os:
- name: Windows
  scope: Current WiX MSI installs an OblianceAgent LocalSystem service, tray process, and watchdog task.
  source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/product.wxs
  source_party: first-party
- name: Linux
  scope: Project installer deploys a root systemd service; x86_64 and aarch64 binary variants are named.
  source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/install.sh
  source_party: first-party
- name: macOS
  scope: Project service source installs a LaunchDaemon and optional tray LaunchAgent.
  source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/service_darwin.go
  source_party: first-party
indicators:
  binaries:
  - value: obliance-agent.exe
    role: Windows LocalSystem service executable installed by WiX MSI
    source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/product.wxs
    source_party: first-party
  - value: obliance-tray.exe
    role: User-session tray executable installed by WiX MSI
    source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/product.wxs
    source_party: first-party
  - value: obliance-watchdog.exe
    role: Scheduled watchdog helper installed by WiX MSI
    source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/product.wxs
    source_party: first-party
  paths:
  - value: C:\Program Files\OblianceAgent\obliance-agent.exe
    role: Windows MSI agent image destination
    source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/product.wxs
    source_party: first-party
  - value: C:\Program Files\OblianceAgent\obliance-tray.exe
    role: Windows MSI tray image destination
    source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/product.wxs
    source_party: first-party
  - value: C:\Program Files\OblianceAgent\obliance-watchdog.exe
    role: Windows MSI watchdog image destination
    source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/product.wxs
    source_party: first-party
  - value: C:\ProgramData\OblianceAgent\config.json
    role: Agent configuration may contain deployment credentials; context only
    source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/service_windows.go
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research:
- title: Obliance — LOLRMM
  url: https://lolrmm.io/tools/obliance/
  published_utc: '2026-09-28'
  scope_note: LOLRMM static source artifact analysis at the former repository path; no malicious deployment claimed.
    Current vendor repository was independently checked.
platform_indicators:
  Linux:
    processes:
    - value: obliance-agent
      role: Linux systemd agent image from project installer
      source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/install.sh
      source_party: first-party
    paths:
    - value: /opt/obliance-agent/obliance-agent
      role: Linux agent binary installed by project shell script
      source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/install.sh
      source_party: first-party
    - value: /etc/systemd/system/obliance-agent.service
      role: Linux systemd unit created by installer; context only
      source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/install.sh
      source_party: first-party
      detect: false
  macOS:
    processes:
    - value: obliance-agent
      role: macOS LaunchDaemon agent image from project service source
      source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/service_darwin.go
      source_party: first-party
    - value: obliance-tray
      role: Optional macOS menu-bar tray image downloaded by agent
      source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/service_darwin.go
      source_party: first-party
      detect: false
    paths:
    - value: /usr/local/bin/obliance-agent
      role: macOS agent installed and launched by service source
      source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/service_darwin.go
      source_party: first-party
    - value: /Library/LaunchDaemons/com.obliance.agent.plist
      role: macOS system LaunchDaemon plist; context only
      source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/service_darwin.go
      source_party: first-party
      detect: false
    - value: /usr/local/bin/obliance-tray
      role: Optional macOS tray binary; context only
      source: https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/service_darwin.go
      source_party: first-party
      detect: false
windows_process_path_guard: true
---

# Obliance

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Obliance%20RMM%20obli-tools). No exact Obliance product CPE was verified. Do not transfer CVEs from Obliview, Oblireach, or unrelated Obli-branded tools.

## Application brief

[Obliance](https://ance.obli.tools/) is a self-hosted, multi-tenant RMM with a Node/React/PostgreSQL server and Go agents. The [current publisher repository](https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/README.md) describes inventory, patch deployment, remote shell and screen access, file/process management, scripts, compliance checks, approvals, and audit. Endpoint agents connect out to an operator-hosted server; the server can administer many customer fleets. The [LOLRMM research](https://lolrmm.io/tools/obliance/) cataloged an earlier repository location; this brief verifies artifacts against the publisher’s current `obli-tools/Obliance` source.

## Operating system support

The [publisher](https://ance.obli.tools/) lists Windows, macOS, Linux, and FreeBSD endpoints. This brief supplies reviewed process and path indicators for **Windows, Linux, and macOS**. FreeBSD support is product information only because FreeBSD is outside this catalog’s Windows/macOS/Linux endpoint scope. Windows has modern and legacy MSI variants; validate exact architecture and build before assessing coverage.

## Endpoint footprint

The [WiX MSI definition](https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/product.wxs) installs `obliance-agent.exe`, `obliance-tray.exe`, and `obliance-watchdog.exe` under `C:\Program Files\OblianceAgent\`; it creates `OblianceAgent` as a LocalSystem service, an `OblianceTray` Run value, and a SYSTEM watchdog task. The [Linux installer](https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/install.sh) writes `/opt/obliance-agent/obliance-agent` and `obliance-agent.service`, with an optional watchdog timer. The [macOS service source](https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/service_darwin.go) installs `/usr/local/bin/obliance-agent` and `/Library/LaunchDaemons/com.obliance.agent.plist`; an optional tray binary runs from `/usr/local/bin/obliance-tray`. Combine image, service/LaunchDaemon, package provenance, and approved controller before concluding deployment.

## Network telemetry

The [publisher site](https://ance.obli.tools/) says remote sessions use outbound agent-to-server connections, so runtime destinations depend on each customer’s self-hosted controller. The [Linux installer](https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/install.sh) receives `SERVER_URL` and `API_KEY` and downloads agent and watchdog binaries from that server. These are deployment secrets, not generic IOCs. No shared vendor-operated endpoint domain was verified for agent presence; inspect process-bound outbound HTTPS/WebSocket telemetry and compare destination with the approved controller list.

## Signing certificates

The [publisher](https://ance.obli.tools/) claims signed agents, but this review found no product-scoped leaf certificate subject, serial, or fingerprint for Windows, Linux, or macOS builds. The MSI `Manufacturer` string in [WiX source](https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/product.wxs) is `Obliance`, but that text is not an Authenticode signer. Verify the installed MSI and executable signatures, update channel, and code-signing identity on a managed sample before making signer-based detections.

## Company and iconography

[obli.tools](https://obli.tools/) names Mathis Juigné and Alexandre Allard-Jacquin as the builders of the Obli suite (First party). [GitHub repository metadata](https://api.github.com/repos/obli-tools/Obliance) dates the current public repository to **2026**; this is a repository date, not company founding. A registered legal entity, founding year, and country of origin were not independently established. The vendor site uses the Obliance wordmark and suite iconography; verify package signatures rather than visual branding. The [current license](https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/LICENSE) is Elastic License 2.0, with hosted-service restrictions relevant to MSP intake.

## Analyst notes

[LOLRMM credits Michael Haag](https://lolrmm.io/tools/obliance/) and explicitly characterizes its findings as static source review, not evidence of malicious deployment. Its links use the now-unavailable `MeeJay/Obliance` location; the [publisher’s current site](https://ance.obli.tools/) links `obli-tools/Obliance`, where the corresponding MSI and service sources were checked. The agent can persist through service recovery and Safe Mode with Networking; an unapproved instance is a high-impact remote-access finding.

## TPRM intake considerations

**Potential risk.** A privileged RMM agent can run scripts, transfer files, manage patches, open shells, view screens, and access inventory across tenants. The self-hosted controller and optional identity suite become central control-plane dependencies; a compromised administrator or update channel can affect an entire fleet.

**Questions and evidence to request.** Identify the legal licensor and MSP rights under ELv2; document tenant boundaries, controller hosting/data residency, identity provider and MFA, least-privilege RBAC, approvals and immutable audit, TLS and agent enrollment, signing keys and update verification, remote-session consent, customer data retention, backup/recovery, incident response, vulnerability disclosure, subprocessors, and deprovisioning of agents and keys.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Obliance — LOLRMM](https://lolrmm.io/tools/obliance/) — Michael Haag, 2026-09-28. Static artifact analysis; no malicious delivery claim. The cited repository moved, and this card uses the [current publisher source](https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/README.md) for independent artifact confirmation. No other product-specific abuse or malware story in the six-month window was verified.

## Sources

- [LOLRMM Obliance research](https://lolrmm.io/tools/obliance/) (Third party; credited to Michael Haag)
- [Current Obliance publisher repository](https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/README.md) (First party)
- [Current Windows MSI definition](https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/product.wxs) (First party)
- [Current Linux installer](https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/installer/install.sh) (First party)
- [Current macOS service source](https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/agent/service_darwin.go) (First party)
- [Obliance product site](https://ance.obli.tools/) (First party)
- [obli.tools team](https://obli.tools/) (First party)
- [Elastic License 2.0](https://github.com/obli-tools/Obliance/blob/50219eec453fa8da8c9b851fa8594a85fa23102b/LICENSE) (First party)
