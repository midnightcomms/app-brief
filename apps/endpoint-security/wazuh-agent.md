---
title: Wazuh Agent
slug: wazuh-agent
category: endpoint-security
summary: Host monitoring and security telemetry agent for the Wazuh manager.
vendor: Wazuh
website: https://wazuh.com/platform/
supported_os:
- name: Windows
  scope: Wazuh 4.x endpoint agent, installed as WazuhSvc.
  source: https://documentation.wazuh.com/current/installation-guide/wazuh-agent/wazuh-agent-package-windows.html
  source_party: first-party
- name: macOS
  scope: Wazuh 4.x endpoint agent; architecture-specific packages.
  source: https://documentation.wazuh.com/current/installation-guide/wazuh-agent/wazuh-agent-package-macos.html
  source_party: first-party
- name: Linux
  scope: Wazuh 4.x endpoint agent; packages and init service depend on distribution.
  source: https://documentation.wazuh.com/current/installation-guide/wazuh-agent/wazuh-agent-package-linux.html
  source_party: first-party
indicators:
  binaries:
  - value: wazuh-agent.exe
    role: Windows Wazuh agent service image
    source: https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/iron-tiger-sysupdate-adds-linux-targeting
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\ossec-agent\
    role: Default 64-bit Windows agent directory
    source: https://documentation.wazuh.com/current/installation-guide/wazuh-agent/wazuh-agent-package-windows.html
    source_party: first-party
  - value: C:\Program Files\ossec-agent\
    role: 32-bit Windows agent directory
    source: https://documentation.wazuh.com/current/user-manual/agent/agent-enrollment/enrollment-methods/via-agent-configuration/windows-endpoint.html
    source_party: first-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: wazuh-agentd
      role: Wazuh macOS agent communication daemon
      source: https://documentation.wazuh.com/current/user-manual/agent/agent-management/agent-connection.html
      source_party: first-party
    paths:
    - value: /Library/Ossec/
      role: Wazuh macOS install and state directory
      source: https://documentation.wazuh.com/current/user-manual/agent/agent-management/agent-connection.html
      source_party: first-party
      detect: false
    - value: /Library/Ossec/var/run/wazuh-agentd.state
      role: Agent connection state file, context only
      source: https://documentation.wazuh.com/current/user-manual/agent/agent-management/agent-connection.html
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: wazuh-agentd
      role: Linux agent communication daemon
      source: https://documentation.wazuh.com/current/user-manual/reference/ossec-conf/verifying-configuration.html
      source_party: first-party
    paths:
    - value: /var/ossec/bin/wazuh-agentd
      role: Agent executable path in Wazuh configuration verification
      source: https://documentation.wazuh.com/current/user-manual/reference/ossec-conf/verifying-configuration.html
      source_party: first-party
    - value: /var/ossec/etc/ossec.conf
      role: Agent configuration file, context only
      source: https://documentation.wazuh.com/current/user-manual/capabilities/log-data-collection/monitoring-log-files.html
      source_party: first-party
      detect: false
recent_research:
- title: Remote code execution as root on Wazuh agents via SCA command policies
  url: https://github.com/wazuh/wazuh/security/advisories/GHSA-qmhg-366r-jjfp
  published_utc: '2026-10-13'
  scope_note: Agent-side SCA trust-boundary flaw in Wazuh 4.x, fixed in 4.14.8; manager control is a prerequisite.
- title: Symlink following in wazuh-logcollector allows arbitrary file read and log-collection outage
  url: https://github.com/wazuh/wazuh/security/advisories/GHSA-qj85-fhjg-c6jw
  published_utc: '2026-12-09'
  scope_note: Agent and manager logcollector issue in 4.14.1 through pre-4.14.10 with writable wildcard-monitored
    paths.
updated: '2026-12-22'
updated_utc: '2026-12-22T22:31:53Z'
---

# Wazuh Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Wazuh%20Agent). The NVD wazuh:wazuh CPE spans agent and manager components and cannot provide an agent-only count. The listed product-specific CVEs explicitly affect the agent or agent components; manager-only and rogue-agent-to-manager issues are excluded.

## Application brief

[Wazuh Agent](https://documentation.wazuh.com/current/getting-started/components/wazuh-agent.html) is the endpoint component of Wazuh's XDR and SIEM stack. It collects host events, inventory, file-integrity and security-configuration signals according to local and manager-distributed configuration, then sends them to a Wazuh manager. This brief covers the supported 4.x endpoint agent, not the manager, dashboard, or separate 5.x beta codebase.

## Endpoint footprint

On Windows, the [Wazuh install guide](https://documentation.wazuh.com/current/installation-guide/wazuh-agent/wazuh-agent-package-windows.html) documents `WazuhSvc` and `C:\Program Files (x86)\ossec-agent` on 64-bit systems; the [enrollment guide](https://documentation.wazuh.com/current/user-manual/agent/agent-enrollment/enrollment-methods/via-agent-configuration/windows-endpoint.html) documents `C:\Program Files\ossec-agent` on 32-bit systems. The `wazuh-agent.exe` image name is corroborated by [TrendAI's analysis](https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/iron-tiger-sysupdate-adds-linux-targeting). That analysis also describes malicious sideloading of a legitimate signed Wazuh binary, so verify location, signer, hash, and loaded modules.

On Linux, [Wazuh's agent-only configuration check](https://documentation.wazuh.com/current/user-manual/reference/ossec-conf/verifying-configuration.html) identifies `/var/ossec/bin/wazuh-agentd`. On macOS, [Wazuh's connection guide](https://documentation.wazuh.com/current/user-manual/agent/agent-management/agent-connection.html) shows the `wazuh-agentd` process and `/Library/Ossec/var/run/wazuh-agentd.state`; the reviewed documentation does not state an exact macOS daemon image path, so `/Library/Ossec/` is context only. These files may also vary with source or custom installs.

## Network telemetry

The [agent connection guide](https://documentation.wazuh.com/current/user-manual/agent/agent-management/agent-connection.html) specifies agent-initiated communication to the configured Wazuh manager, typically TCP 1514, with enrollment traffic separately configured. No fixed public destination identifies an installation. Correlate the process with the configured manager address, enrollment state, agent key ownership, and local `ossec.conf`.

## Signing certificates

[TrendAI](https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/iron-tiger-sysupdate-adds-linux-targeting) observed `Wazuh` as the signer of a legitimate Windows `wazuh-agent.exe` abused for DLL sideloading in 2023. This is signer-name evidence for a historical sample, not a current certificate fingerprint or approval of every file with that name. No current Windows certificate chain or macOS signing team ID was established here.

## Company and iconography

[Wazuh's company page](https://wazuh.com/about-us/) dates the project/company inception to 2015. Its [cloud terms](https://wazuh.com/docs/legal-resources/Wazuh_Cloud_Terms_March_2025.pdf) identify Wazuh Inc. as a Delaware corporation with a California principal place of business. The [official site](https://wazuh.com/) is the reference for logo and color use; the agent can run without a visible desktop icon, so icon absence is not contrary evidence.

## Analyst notes

Separate the endpoint agent from the Wazuh manager when reviewing vulnerabilities. Record installed agent version and centrally pushed configuration; monitor unexpected DLLs alongside the signed Windows agent. Agent process presence does not establish a healthy manager connection.

## TPRM intake considerations

**Potential risk.** The agent collects sensitive host telemetry and may run with high privileges. Centrally distributed policies, active response, or agent upgrade controls can expand the manager's authority over endpoints.

**Questions and evidence to request.** Confirm whether the manager is self-hosted or Wazuh Cloud; map data categories, retention, region, admin roles and MFA, enrollment-key controls, update and vulnerability process, allowed remote actions, tenant separation, log export, and offboarding. Inspect the actual SCA and active-response policy before assuming a read-only telemetry deployment.

## CVEs published in the past six months

**Verified NVD product mentions: at least 10.** These CVEs were published from 2026-06-22 through 2026-12-22 UTC and mention this product explicitly; checked 2026-12-22T22:31:50Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-147501](https://nvd.nist.gov/vuln/detail/CVE-2026-147501) | 2026-12-09 | A manager-controlled merged.mg entry containing path traversal can cause agent UnmergeFiles() to create or truncate files outside its shared directory under the wazuh user. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-147497](https://nvd.nist.gov/vuln/detail/CVE-2026-147497) | 2026-12-09 | Agent and manager logcollector may follow a symlink in a writable wildcard-monitored path, exposing readable files or stopping log collection; fixed in 4.14.10. | 7.1 (v3.1, High) |
| [CVE-2026-147491](https://nvd.nist.gov/vuln/detail/CVE-2026-147491) | 2026-12-09 | A local attacker can create or rename a promiscuous network interface with shell metacharacters that Wazuh agent rootcheck later passes to a shell, allowing command execution as root. | 6.7 (v3.1, MEDIUM) |
| [CVE-2026-147489](https://nvd.nist.gov/vuln/detail/CVE-2026-147489) | 2026-12-09 | A local user can race a symlink in a Wazuh agent monitored path so wazuh-syscheckd includes otherwise unreadable file content in FIM change alerts. | 7.1 (v3.1, HIGH) |
| [CVE-2026-112335](https://nvd.nist.gov/vuln/detail/CVE-2026-112335) | 2026-11-06 | A crafted multi-line monitored snort-full log can overflow a stack buffer in Wazuh agent logcollector and crash the agent; 32-bit Windows agents may have a higher-impact memory-corruption path. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-112334](https://nvd.nist.gov/vuln/detail/CVE-2026-112334) | 2026-11-06 | Excess Active Response command entries in manager-controlled configuration can overflow wazuh-execd arrays on agents, corrupting memory and crashing Active Response. | 4.9 (v3.1, MEDIUM) |
| [CVE-2026-74036](https://nvd.nist.gov/vuln/detail/CVE-2026-74036) | 2026-10-13 | Manager-controlled SCA policy path can bypass the agent remote-command gate and execute command checks as root; fixed in 4.14.8. | 7.2 (v3.1, High) |
| [CVE-2026-74030](https://nvd.nist.gov/vuln/detail/CVE-2026-74030) | 2026-10-13 | A manager-controlled SCA policy can use nested YAML aliases to exhaust memory in agent wazuh-modulesd, interrupting monitoring across an agent group. | 4.9 (v3.1, MEDIUM) |
| [CVE-2026-54084](https://nvd.nist.gov/vuln/detail/CVE-2026-54084) | 2026-08-28 | A malformed enrollment key response from a rogue or intercepted Wazuh manager can dereference a null pointer and crash a Wazuh agent during enrollment. | 5.3 (v3.1, MEDIUM) |
| [CVE-2026-40106](https://nvd.nist.gov/vuln/detail/CVE-2026-40106) | 2026-07-17 | On Windows Wazuh agents 4.6.0 through 4.14.4, a long registry subkey under a wildcard-monitored path can overflow a heap buffer in syscheck, potentially stopping the agent or escalating local privileges. | 4.7 (v3.1, MEDIUM) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

- [Remote code execution as root on Wazuh agents via SCA command policies](https://github.com/wazuh/wazuh/security/advisories/GHSA-qmhg-366r-jjfp) — 2026-10-13 UTC. Agent-side SCA trust-boundary flaw in Wazuh 4.x, fixed in 4.14.8; manager control is a prerequisite.
- [Symlink following in wazuh-logcollector allows arbitrary file read and log-collection outage](https://github.com/wazuh/wazuh/security/advisories/GHSA-qj85-fhjg-c6jw) — 2026-12-09 UTC. Agent and manager logcollector issue in 4.14.1 through pre-4.14.10 with writable wildcard-monitored paths.
