---
title: ControlUp for Desktops (Edge DX)
slug: controlup-for-desktops
vendor: ControlUp Technologies Ltd.
website: https://www.controlup.com/
summary: Endpoint experience monitoring and remote remediation agent for Windows, macOS and Linux.
category: rmm
supported_os:
- name: Windows
  scope: ControlUp for Desktops SIP Agent and optional Agent Manager; a newer Agent ONE migration
    has a different binary.
  source: https://support.controlup.com/docs/edge-dx-agent-distribution-and-installation-for-windows
  source_party: first-party
- name: macOS
  scope: ControlUp for Desktops agent with CoreAgent process under the Edge DX agent tree.
  source: https://support.controlup.com/docs/edge-dx-agent-distribution-and-installation-for-macos
  source_party: first-party
- name: Linux
  scope: ControlUp for Desktops agent installed as a systemd daemon; generic Linux executable path
    not established.
  source: https://support.controlup.com/docs/edge-dx-agent-distribution-and-installation-for-linux
  source_party: first-party
indicators:
  binaries:
  - value: SIPAgent.exe
    role: Windows ControlUp for Desktops primary agent service executable.
    source: https://support.controlup.com/docs/prerequisites-for-controlup-for-desktops
    source_party: first-party
    detect: true
  - value: AgentManager.exe
    role: Optional Windows updater/installer management component, not proof that SIP Agent was deployed.
    source: https://support.controlup.com/docs/prerequisites-for-controlup-for-desktops
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Avacee\sip_agent\SIPAgent.exe
    role: Vendor-listed Windows SIP Agent image.
    source: https://support.controlup.com/docs/prerequisites-for-controlup-for-desktops
    source_party: first-party
    detect: true
  - value: C:\Program Files\ControlUp\AgentManager\AgentManager.exe
    role: Optional Agent Manager component image.
    source: https://support.controlup.com/docs/prerequisites-for-controlup-for-desktops
    source_party: first-party
    detect: false
  - value: C:\ProgramData\ControlUp\EdgeDx\UserSurveys
    role: Optional survey data directory; context only.
    source: https://support.controlup.com/docs/prerequisites-for-controlup-for-desktops
    source_party: first-party
    detect: false
  domains:
  - value: sip.controlup.com
    role: Tenant hostname suffix; match tenant-specific subdomain and SIPAgent process, not this
      domain alone.
    source: https://support.controlup.com/docs/edge-dx-agent-distribution-and-installation-for-windows
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ControlUp%20Edge%20DX
  scope_note: An exact NVD CPE dictionary search for ControlUp Edge DX returned zero entries during
    this review; ControlUp for VDI or unrelated products must not substitute for this endpoint agent.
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
    - value: CoreAgent
      role: ControlUp for Desktops macOS resident agent process.
      source: https://support.controlup.com/docs/edge-dx-agent-distribution-and-installation-for-macos
      source_party: first-party
      detect: true
    paths:
    - value: /usr/local/com.controlup.edgedx.agent
      role: Vendor-documented macOS agent installation tree.
      source: https://support.controlup.com/docs/edge-dx-agent-distribution-and-installation-for-macos
      source_party: first-party
      detect: true
    - value: /usr/local/com.controlup.edgedx.agent/Bin/AgentAssist
      role: Agent management helper, not the resident CoreAgent path.
      source: https://support.controlup.com/docs/edge-dx-agent-distribution-and-installation-for-macos
      source_party: first-party
      detect: false
windows_process_path_guard: true
---

# ControlUp for Desktops (Edge DX)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ControlUp%20Edge%20DX). An exact NVD CPE dictionary search for ControlUp Edge DX returned zero entries during this review; ControlUp for VDI or unrelated products must not substitute for this endpoint agent.

## Application brief

ControlUp for Desktops, previously marketed as Edge DX, collects device performance and user-experience telemetry from a local endpoint agent. It can run remote actions and scripts, inspect processes and perform remote control according to tenant policy. The Windows implementation has used the SIP Agent under an Avacee directory; macOS uses CoreAgent inside a ControlUp Edge DX tree. ControlUp for VDI and the newer Windows-only Agent ONE deployment substrate are separate component identities.

## Endpoint footprint

ControlUp lists `C:\Program Files\Avacee\sip_agent\SIPAgent.exe` as a Windows agent executable and `C:\Program Files\ControlUp\AgentManager\AgentManager.exe` as its optional updater. Its macOS installation guide checks `pgrep -a CoreAgent` and `/usr/local/com.controlup.edgedx.agent`; the same tree contains `Bin/AgentAssist`. Linux installation is documented as a systemd daemon, but a generic Linux image path was not established. A ThinPro-specific `/usr/local/avacee/sipagent` path must not be generalized to all Linux desktops.

## Operating system support

- **Windows:** ControlUp for Desktops SIP Agent and optional Agent Manager; a newer Agent ONE migration has a different binary. ([source](https://support.controlup.com/docs/edge-dx-agent-distribution-and-installation-for-windows); first-party).
- **macOS:** ControlUp for Desktops agent with CoreAgent process under the Edge DX agent tree. ([source](https://support.controlup.com/docs/edge-dx-agent-distribution-and-installation-for-macos); first-party).
- **Linux:** ControlUp for Desktops agent installed as a systemd daemon; generic Linux executable path not established. ([source](https://support.controlup.com/docs/edge-dx-agent-distribution-and-installation-for-linux); first-party).

## Network telemetry

The Windows installation guide uses a tenant host of the form `<tenant>.sip.controlup.com`. The [vendor FAQ](https://support.controlup.com/docs/edge-dx-faq) explains outbound HTTPS/WebSocket on TCP 443, falling back to polling when WebSockets cannot be established. Correlate the configured tenant with `SIPAgent.exe` or CoreAgent and registration state. Estimate telemetry volume and script/remote-control use separately during egress review.

## Signing certificates

A third-party software census labels an observed SIP Agent file with ControlUp publisher metadata, but no current product-scoped leaf certificate subject or fingerprint was established. Validate Authenticode on the installed Windows binary. ControlUp Agent ONE signing statements apply to that different component and should not be inherited by the SIP Agent.

## Company and iconography

[ControlUp’s recent company history](https://www.controlup.com/the-accidental-unicorn/) places the founding team and merger in Israel in 2008; an older company brochure says 2009, so the exact incorporation/founding label requires reconciliation. The [ControlUp SaaS agreement](https://www.controlup.com/saas-agreement/) identifies ControlUp Technologies Ltd. as an Israeli legal entity. The ControlUp wordmark and blue/green DEX graphics identify the publisher, not a process or package.

## Analyst notes

Guard Windows `SIPAgent.exe` by the `Avacee\sip_agent` path and distinguish it from the ControlUp VDI `cuAgent.exe`. For macOS pair CoreAgent with its installed tree. Linux support is real, but the standard distribution process/path remains a research gap; do not create a generic Linux process-name rule. New Agent ONE binaries should be tracked separately if that migration is in use.

## TPRM intake considerations

Ask about tenant geography and subtenancy, device registration-code lifetime, agent update channel, remote-control consent and session logs, script execution roles and approvals, tenant RBAC/MFA, collected activity and URLs, retention, outbound WebSockets/proxy handling, installer privileges, support access, incident notification, subcontractors and uninstall/offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:13:22Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No ControlUp for Desktops-specific malware or security research story published in the six-month review window was verified. General RMM abuse reporting is not evidence of abuse of this particular agent.

## Sources and credits

- [Windows agent installation and paths](https://support.controlup.com/docs/edge-dx-agent-distribution-and-installation-for-windows) (first-party)
- [macOS CoreAgent installation and process](https://support.controlup.com/docs/edge-dx-agent-distribution-and-installation-for-macos) (first-party)
- [Linux agent installation](https://support.controlup.com/docs/edge-dx-agent-distribution-and-installation-for-linux) (first-party)
- [Windows executable exclusion list](https://support.controlup.com/docs/prerequisites-for-controlup-for-desktops) (first-party)
- [Agent WebSocket and polling behavior](https://support.controlup.com/docs/edge-dx-faq) (first-party)
- [ControlUp founding history](https://www.controlup.com/the-accidental-unicorn/) (first-party)
- [ControlUp legal entity](https://www.controlup.com/saas-agreement/) (first-party)
