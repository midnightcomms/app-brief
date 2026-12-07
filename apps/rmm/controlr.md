---
title: ControlR
slug: controlr
vendor: Bitbound
website: https://controlr.app/
summary: Self-hostable remote-control platform with enrolled agent, desktop client and per-tenant server.
category: rmm
supported_os:
- name: Windows
  scope: Installed ControlR agent service and desktop client.
  source: https://docs.controlr.app/docs/installation/
  source_party: first-party
- name: macOS
  scope: Installed ControlR agent plus GUI session client.
  source: https://docs.controlr.app/docs/installation/
  source_party: first-party
- name: Linux
  scope: Installed ControlR agent and user desktop client; x64 package.
  source: https://docs.controlr.app/docs/installation/
  source_party: first-party
indicators:
  binaries:
  - value: ControlR.Agent.exe
    role: Windows agent service image in released bundle.
    source: https://lolrmm.io/tools/controlr/
    source_party: third-party
  paths:
  - value: C:\Program Files\ControlR\
    role: Installer-created Windows instance directory; instance ID is variable.
    source: https://docs.controlr.app/docs/installation/
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: ControlR.Agent
      role: macOS agent binary name in product-specific package research.
      source: https://lolrmm.io/tools/controlr/
      source_party: third-party
    paths:
    - value: /Library/Application Support/ControlR/
      role: Agent instance root; instance ID follows.
      source: https://docs.controlr.app/docs/installation/
      source_party: first-party
      detect: false
    - value: /Applications/ControlR.app
      role: Default desktop client bundle.
      source: https://docs.controlr.app/docs/installation/
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: ControlR.Agent
      role: Linux agent binary name in product-specific package research.
      source: https://lolrmm.io/tools/controlr/
      source_party: third-party
    paths:
    - value: /usr/local/bin/ControlR/
      role: Agent instance root; default instance is default.
      source: https://docs.controlr.app/docs/installation/
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# ControlR

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=controlr). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

ControlR is an open-source, self-hostable remote-control system. Its server distributes platform-specific bundles, while agents offer desktop control, terminal, file operations and inventory to authorized tenant users. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

Windows installer writes `C:\Program Files\ControlR\<instance-id>` and starts service `ControlR.Agent`; the released agent image is `ControlR.Agent.exe` in LOLRMM static package research. The instance ID makes a single exact Windows image path unsafe. macOS uses `/Library/Application Support/ControlR/<instance-id>` and `/Applications/ControlR.app` with launchd jobs; Linux uses `/usr/local/bin/ControlR/<instance-id>` and `controlr.agent.service`. Both Unix agent packages use `ControlR.Agent`. Tenant branding can change paths and publisher labels.

## Operating system support

Windows: Installed ControlR agent service and desktop client.; macOS: Installed ControlR agent plus GUI session client.; Linux: Installed ControlR agent and user desktop client; x64 package.

## Network telemetry

Agents call the tenant-configured server over SignalR, REST and WebSockets; the installer itself is downloaded from that server. `controlr.app` is a project site, not a universal agent destination. The control-plane hostname should be resolved from local enrollment settings.

## Signing certificates

LOLRMM describes a Bitbound-signed Windows package, but self-hosted and custom-branded bundles can carry different publisher identities. Treat `Bitbound` as an observed signer for the reviewed package and inspect each installed bundle before allowlisting.

## Company and iconography

Bitbound maintains the ControlR project. The GitHub repository began in 2023, a project date rather than a corporation incorporation year. The website and GitHub project show current ControlR wordmark and product visuals; tenant rebranding is supported.

## Analyst notes

A detected agent process proves software presence, not sanctioned access. Verify tenant GUID, installer key provenance, agent service install time and remote-session logs. A server compromise can grant broad remote control.

## TPRM intake considerations

Ask for hosting and server ownership, TLS and update distribution, MFA, RBAC and device tags, installer-key expiry, session consent, file-transfer policy, audit retention, incident notification and agent removal. The first admin receives all roles by default, so review role assignment after setup.

**Intake evidence requests**

- Who operates the ControlR server and controls the installer bundle and brand key?
- Show tenant/device-tag roles, first-admin permissions and installer-key expiry settings.
- Provide remote desktop, terminal and file-operation logs with retention terms.
- How are instance-specific Windows services and Unix launch jobs revoked and removed?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Credits and sources

- [ControlR installation](https://docs.controlr.app/docs/installation/) (First Party)
- [ControlR architecture](https://docs.controlr.app/docs/architecture/) (First Party)
- [LOLRMM ControlR record](https://lolrmm.io/tools/controlr/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
