---
title: Zabbix Agent
slug: zabbix-agent
category: rmm
summary: Cross-platform monitoring agent with optional, explicitly enabled remote-command execution.
vendor: Zabbix SIA
website: https://www.zabbix.com/
supported_os:
- name: Windows
  scope: Classic Agent Windows service from vendor MSI; excludes Agent 2.
  source: https://www.zabbix.com/documentation/current/en/manual/concepts/agent
  source_party: first-party
- name: macOS
  scope: Classic Agent macOS daemon from vendor PKG; excludes Agent 2.
  source: https://www.zabbix.com/documentation/current/en/manual/concepts/agent
  source_party: first-party
- name: Linux
  scope: Classic Agent Linux daemon from vendor package or binary archive; excludes Agent 2.
  source: https://www.zabbix.com/documentation/current/en/manual/concepts/agent
  source_party: first-party
indicators:
  binaries:
  - value: zabbix_agentd.exe
    role: Classic Zabbix Agent Windows service executable.
    source: https://www.zabbix.com/documentation/current/en/manual/installation/install/win_msi
    source_party: first-party
  paths:
  - value: C:\Program Files\Zabbix Agent\zabbix_agentd.exe
    role: Default Windows MSI service image from vendor package layout.
    source: https://www.zabbix.com/documentation/current/en/manual/installation/install/win_msi
    source_party: first-party
  - value: C:\Program Files\Zabbix Agent\zabbix_agentd.conf
    role: Default Windows agent configuration; context only.
    source: https://www.zabbix.com/documentation/current/en/manual/concepts/agent
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research:
- title: Zabbix Agent Windows custom installation directory permissions and DLL sideloading (CVE-2026-59781)
  url: https://support.zabbix.com/browse/ZBX-28077
  published_utc: '2026-08-18'
  scope_note: Vendor advisory concerns Windows Agent installer releases installed into custom writable directories; it does not apply to every default-path agent.
updated: '2026-12-07'
updated_utc: '2026-12-07T13:04:18Z'
platform_indicators:
  macOS:
    processes:
    - value: zabbix_agentd
      role: Classic macOS agent daemon.
      source: https://www.zabbix.com/documentation/current/en/manual/installation/install/mac_pkg
      source_party: first-party
    paths:
    - value: /usr/local/etc/zabbix/zabbix_agentd.conf
      role: macOS PKG configuration path; context only.
      source: https://www.zabbix.com/documentation/current/en/manual/installation/install/mac_pkg
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: zabbix_agentd
      role: Classic Linux agent daemon.
      source: https://www.zabbix.com/documentation/current/en/manual/concepts/agent
      source_party: first-party
    paths:
    - value: /etc/zabbix/zabbix_agentd.conf
      role: Default package configuration; context only.
      source: https://www.zabbix.com/documentation/current/en/manual/concepts/agent
      source_party: first-party
      detect: false
---

# Zabbix Agent

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:zabbix:zabbix-agent:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Zabbix%20Agent). Classic Zabbix Agent family as used in NVD affected-configuration records; excludes Zabbix Agent 2, server, proxy and frontend. The listed 2026 installer CVE applies only to Windows custom-directory deployments in affected versions.

## Application brief

Zabbix Agent is the endpoint component of the Zabbix monitoring platform. It gathers system and application metrics for a configured Zabbix server or proxy. Remote shell execution is disabled by default and requires narrowly scoped AllowKey rules; when enabled, this capability explains inclusion in LOLRMM. The classic Agent is distinct from Zabbix Agent 2, which has a separate executable, plugin set and vulnerability scope. [Zabbix SIA](https://www.zabbix.com/) publishes the product; [LOLRMM](https://lolrmm.io/tools/zabbix-agent/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `zabbix_agentd.exe` — Classic Zabbix Agent Windows service executable. ([first party](https://www.zabbix.com/documentation/current/en/manual/installation/install/win_msi))

**Windows folders and paths**

- `C:\Program Files\Zabbix Agent\zabbix_agentd.exe` — Default Windows MSI service image from vendor package layout. ([first party](https://www.zabbix.com/documentation/current/en/manual/installation/install/win_msi))
- `C:\Program Files\Zabbix Agent\zabbix_agentd.conf` — Default Windows agent configuration; context only. ([first party](https://www.zabbix.com/documentation/current/en/manual/concepts/agent))

**macOS evidence**

- `zabbix_agentd` — Classic macOS agent daemon. ([first party](https://www.zabbix.com/documentation/current/en/manual/installation/install/mac_pkg))
- `/usr/local/etc/zabbix/zabbix_agentd.conf` — macOS PKG configuration path; context only. ([first party](https://www.zabbix.com/documentation/current/en/manual/installation/install/mac_pkg))

**Linux evidence**

- `zabbix_agentd` — Classic Linux agent daemon. ([first party](https://www.zabbix.com/documentation/current/en/manual/concepts/agent))
- `/etc/zabbix/zabbix_agentd.conf` — Default package configuration; context only. ([first party](https://www.zabbix.com/documentation/current/en/manual/concepts/agent))

## Operating system support

**Windows**, **macOS**, **Linux** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

The agent normally communicates with customer-configured Zabbix server or proxy hosts, not one global vendor domain. Passive checks reach agent TCP 10050 from the server/proxy; active agents connect to server/proxy TCP 10051. Inspect Server and ServerActive in zabbix_agentd.conf, TLS/PSK settings and whether remote-command keys have been explicitly allowed.

## Signing certificates

No product-specific signer name or complete leaf certificate was established. Confirm Authenticode or platform code-signing metadata on the installed build before creating signer-based rules.

## Company and iconography

Zabbix SIA is based in Riga, Latvia. The vendor dates the company to 2005 under founder Alexei Vladishev. The official site supplies its red Zabbix wordmark and agent imagery; branded monitoring deployments may use different host names and server ownership.

## Analyst notes

Check whether the classic agent is genuinely registered with the approved monitoring server. Remote commands are disabled by default, so merely finding zabbix_agentd.exe does not prove RMM-style command access. If AllowKey permits system.run, inspect command scope, server/proxy authentication, local execution account and LogRemoteCommands settings. Agent 2 is a separate product scope and should not be inferred from this process.

## TPRM intake considerations

Request the monitoring data inventory and retention, server/proxy operator and hosting, TLS/PSK or certificate authentication, allowed server IPs, exact remote-command AllowKey entries, OS account permissions, alerting on configuration changes, role/MFA controls, network segmentation, patch cadence and agent removal. For CVE-2026-59781, inspect custom Windows install-directory ACLs and affected MSI version.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-07 through 2026-12-07 UTC and mention this product explicitly; checked 2026-12-07T13:04:18Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-59781](https://nvd.nist.gov/vuln/detail/CVE-2026-59781) | 2026-08-18 | Affected Windows Agent installers did not warn when a custom install directory had unsafe write permissions, allowing local DLL sideloading if an attacker could modify that directory. | 5.4 (v4.0, MEDIUM) |

## Threat intelligence and security research

- [Zabbix Agent Windows custom installation directory permissions and DLL sideloading (CVE-2026-59781)](https://support.zabbix.com/browse/ZBX-28077) (2026-08-18 UTC) — Vendor advisory concerns Windows Agent installer releases installed into custom writable directories; it does not apply to every default-path agent.

## Credits and sources

- [LOLRMM Zabbix Agent record](https://lolrmm.io/tools/zabbix-agent/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Zabbix agent concepts and OS behavior](https://www.zabbix.com/documentation/current/en/manual/concepts/agent) (first party)
- [Windows MSI installation](https://www.zabbix.com/documentation/current/en/manual/installation/install/win_msi) (first party)
- [macOS PKG installation](https://www.zabbix.com/documentation/current/en/manual/installation/install/mac_pkg) (first party)
- [Remote-command policy](https://www.zabbix.com/documentation/current/en/manual/config/notifications/action/operation/remote_command) (first party)
- [Agent and server ports](https://www.zabbix.com/documentation/current/en/manual/installation/requirements) (first party)
- [Zabbix company history](https://www.zabbix.com/about) (first party)
