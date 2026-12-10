---
title: Delinea Privilege Manager
slug: delinea-privilege-manager
category: endpoint-security
summary: Delinea least-privilege and application-control agents for Windows and macOS workstations.
vendor: Delinea
website: https://delinea.com/products/privilege-manager
supported_os:
- name: Windows
  scope: Privilege Manager Core and optional Application Control agents.
  source: https://docs.delinea.com/online-help/privilege-manager/agents/win/index.htm
  source_party: first-party
- name: macOS
  scope: Privilege Manager user agent, daemon, and system extension.
  source: https://docs.delinea.com/online-help/privilege-manager/agents/macos/index.htm
  source_party: first-party
indicators:
  binaries:
  - value: Arellia.Agent.Service.exe
    role: Windows Core agent service
    source: https://docs.delinea.com/online-help/privilege-manager/agents/win/index.htm
    source_party: first-party
  - value: ArelliaACSvc.exe
    role: Windows Application Control service when feature installed
    source: https://docs.delinea.com/online-help/privilege-manager/agents/win/index.htm
    source_party: first-party
  - value: DPEACSvc.exe
    role: Alternative Application Control service build; contextual
    source: https://docs.delinea.com/online-help/privilege-manager/install/considerations/antivirus-exclusions.htm
    source_party: first-party
    detect: false
  - value: TaskExecutor.exe
    role: Scheduled-task worker; optional
    source: https://docs.delinea.com/online-help/privilege-manager/agents/win/index.htm
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Delinea\Privilege Manager\Agents\Agent\Arellia.Agent.Service.exe
    role: Core Windows service image
    source: https://docs.delinea.com/online-help/privilege-manager/agents/win/index.htm
    source_party: first-party
  - value: C:\Program Files\Delinea\Privilege Manager\Agents\ApplicationControl\ArelliaACSvc.exe
    role: Application Control service image
    source: https://docs.delinea.com/online-help/privilege-manager/install/considerations/antivirus-exclusions.htm
    source_party: first-party
  - value: C:\Program Files\Delinea\Privilege Manager\Agents\ApplicationControl\DPEAC.Core\DPEACSvc.exe
    role: Alternate Application Control image; context only
    source: https://docs.delinea.com/online-help/privilege-manager/install/considerations/antivirus-exclusions.htm
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: Privilege Manager
      role: Mac user launch agent and menu-bar component
      source: https://docs.delinea.com/online-help/privilege-manager/agents/macos/index.htm
      source_party: first-party
    - value: com.delinea.acsd
      role: Mac system-extension process
      source: https://docs.delinea.com/online-help/privilege-manager/agents/macos/index.htm
      source_party: first-party
    - value: pmcored
      role: Primary Mac root launch daemon
      source: https://docs.delinea.com/online-help/privilege-manager/agents/macos/index.htm
      source_party: first-party
    - value: pmeventprocessord
      role: On-demand Mac event daemon
      source: https://docs.delinea.com/online-help/privilege-manager/agents/macos/index.htm
      source_party: first-party
      detect: false
    - value: pmeventuploaderd
      role: On-demand Mac event uploader
      source: https://docs.delinea.com/online-help/privilege-manager/agents/macos/index.htm
      source_party: first-party
      detect: false
    - value: pmfileinventoryd
      role: On-demand Mac file inventory daemon
      source: https://docs.delinea.com/online-help/privilege-manager/agents/macos/index.htm
      source_party: first-party
      detect: false
    - value: pmlocalsecurityd
      role: On-demand Mac local security daemon
      source: https://docs.delinea.com/online-help/privilege-manager/agents/macos/index.htm
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/Privilege Manager.app/
      role: Mac agent bundle; publisher says all listed images are in this bundle
      source: https://docs.delinea.com/online-help/privilege-manager/agents/macos/index.htm
      source_party: first-party
    - value: /Library/Application Support/Delinea/Agent
      role: Mac data directory for version 11.3.3.1+
      source: https://docs.delinea.com/online-help/privilege-manager/install/considerations/antivirus-exclusions.htm
      source_party: first-party
      detect: false
recent_research:
- title: Delinea Privilege Manager agent unauthenticated remote code execution vulnerability
  url: https://delinea.com/security-advisories
  published_utc: '2026-10-29'
  scope_note: Publisher advisory names the Windows agent version ranges and fixes; do not transfer to Mac.
updated: '2026-12-10'
updated_utc: '2026-12-10T15:55:48Z'
---

# Delinea Privilege Manager

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Delinea%20Privilege%20Manager). No verified current NVD CPE dictionary entry was resolved for the Windows and macOS endpoint agents. A publisher advisory identifies the Windows agent directly.

## Application brief

[Delinea Privilege Manager](https://delinea.com/products/privilege-manager) applies least-privilege and application-control policies to managed endpoints. It includes Windows Core and Application Control services and a separate macOS agent. The catalog card does not cover Delinea Secret Server, the server-side TMS service, or the separately marketed Privilege Control for Servers.

## Endpoint footprint

The [publisher's Windows process inventory](https://docs.delinea.com/online-help/privilege-manager/agents/win/index.htm) places `Arellia.Agent.Service.exe` in `C:\Program Files\Delinea\Privilege Manager\Agents\Agent\` and `ArelliaACSvc.exe` in the `ApplicationControl` subdirectory. The former is the Core service; the latter is installed for application control. The [antivirus guidance](https://docs.delinea.com/online-help/privilege-manager/install/considerations/antivirus-exclusions.htm) also names `DPEACSvc.exe` under `DPEAC.Core`, retained as version/feature context. Other utility and scheduled-task workers are not continuous presence evidence. On macOS, the [publisher lists](https://docs.delinea.com/online-help/privilege-manager/agents/macos/index.htm) `Privilege Manager`, `com.delinea.acsd`, and `pmcored` as core or startup processes within `/Applications/Privilege Manager.app/`; `pmeventprocessord`, `pmeventuploaderd`, `pmfileinventoryd`, and `pmlocalsecurityd` are on demand. The version 11.3.3.1+ data tree is `/Library/Application Support/Delinea/Agent`.

## Network telemetry

Agents fetch policy and upload events to a configured Delinea cloud or on-prem Privilege Manager server. The [Windows server-address documentation](https://docs.delinea.com/online-help/privilege-manager/agents/win/agent-set-server-address.htm) describes the configured destination. Identify the actual tenant URL, agent service, server certificate, policy refresh, and enrollment before network attribution. A shared Delinea domain is not a fixed endpoint-agent detector.

## Signing certificates

The [macOS MDM profile guidance](https://docs.delinea.com/online-help/privilege-manager/agents/macos/mdm-profiles.htm) gives Apple Team ID `UJDHBB2D6Q` and notes that the extension bundle ID remains `com.thycotic.acsd` even though the running process is `com.delinea.acsd`. No current Windows Authenticode fingerprint, Mac certificate serial, or issuer was established. Treat the Team ID as a signing clue and inspect the deployed binary before signer-only queries.

## Company and iconography

[Delinea states](https://delinea.com/news/thycoticcentrify-is-now-delinea) it was formed in April 2021 when Thycotic and Centrify merged; the current brand followed that combination, with US operations. The [product page](https://delinea.com/products/privilege-manager) shows current iconography, while older file and bundle names preserve the Arellia and Thycotic lineages. Do not interpret those legacy names as another installed product without corroboration.

## Analyst notes

The [version 13 release notes](https://docs.delinea.com/online-help/privilege-manager/release-notes/13.0.0.htm) deprecate the old Privilege Manager Unix/Linux agents, so Linux is not listed as current support here. Verify which Windows components are licensed and installed. CVE-2026-92744 is a Windows-agent advisory; Secret Server advisories do not apply to this card.

## TPRM intake considerations

**Potential risk.** Privilege Manager can change application elevation, local administrator access, and execution policy. The October 2026 Windows agent issue makes version tracking and rollout speed material for remote-code-execution risk.

**Questions and evidence to request.** Ask for cloud or on-prem architecture, agent and TMS version inventory, emergency access, policy approval and testing, endpoint event retention, macOS Full Disk Access and extension scope, signing and update chain, administrator MFA, access logs, support access, incident notice, and exit rollback.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 1.** The publisher's linked advisories assign these CVE IDs in the 2026-06-10 through 2026-12-10 UTC publication window; checked 2026-12-10T15:55:48Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-92744](https://delinea.com/security-advisories) | 2026-10-29 | Privilege Manager agent may permit remote unauthenticated execution as LocalSystem under stated preconditions. [Vendor confirmation](https://delinea.com/security-advisories) | 8.7 (v4.0, High) |

## Threat intelligence and security research

Product-specific research and security updates reviewed over the six-month window:

- [Delinea Privilege Manager agent unauthenticated remote code execution vulnerability](https://delinea.com/security-advisories) — 2026-10-29 UTC. Publisher advisory names the Windows agent version ranges and fixes; do not transfer to Mac.
