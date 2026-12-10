---
title: Tenable Nessus Agent
slug: tenable-nessus-agent
category: endpoint-security
summary: Credentialed local vulnerability assessment agent linked to Tenable Vulnerability Management or Nessus
  Manager.
vendor: Tenable
website: https://www.tenable.com/products/nessus/nessus-agents
supported_os:
- name: Windows
  scope: Nessus Agent 10.9.x Windows package and service.
  source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
  source_party: first-party
- name: macOS
  scope: Nessus Agent 10.9.x macOS package and service.
  source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
  source_party: first-party
- name: Linux
  scope: Nessus Agent 10.9.x Linux package and service.
  source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
  source_party: first-party
indicators:
  binaries:
  - value: nessusd.exe
    role: Agent scanning daemon; scoped to Agent path
    source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
    source_party: first-party
  - value: nessus-service.exe
    role: Agent service
    source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
    source_party: first-party
  - value: nessus-agent-module.exe
    role: Optional agent module
    source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
    source_party: first-party
    detect: false
  - value: nessuscli.exe
    role: Administrative CLI
    source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
    source_party: first-party
    detect: false
  - value: nasl.exe
    role: NASL scanner during scans
    source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Tenable\Nessus Agent\nessusd.exe
    role: Agent scanning daemon; scoped to Agent path
    source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
    source_party: first-party
  - value: C:\Program Files\Tenable\Nessus Agent\nessus-service.exe
    role: Agent service
    source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
    source_party: first-party
  - value: C:\Program Files\Tenable\Nessus Agent\nessus-agent-module.exe
    role: Optional agent module
    source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
    source_party: first-party
    detect: false
  - value: C:\Program Files\Tenable\Nessus Agent\nessuscli.exe
    role: Administrative CLI
    source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
    source_party: first-party
    detect: false
  - value: C:\Program Files\Tenable\Nessus Agent\nasl.exe
    role: NASL scanner during scans
    source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: nessusd
      role: Agent scanning daemon
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
    - value: nessus-service
      role: Agent service
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
    - value: nessus-agent-module
      role: Optional agent module
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
      detect: false
    - value: nessuscli
      role: Administrative CLI
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
      detect: false
    - value: nasl
      role: NASL scanner during scans
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
      detect: false
    paths:
    - value: /Library/NessusAgent/run/sbin/nessusd
      role: Agent scanning daemon
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
    - value: /Library/NessusAgent/run/sbin/nessus-service
      role: Agent service
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
    - value: /Library/NessusAgent/run/sbin/nessus-agent-module
      role: Optional agent module
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
      detect: false
    - value: /Library/NessusAgent/run/sbin/nessuscli
      role: Administrative CLI
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
      detect: false
    - value: /Library/NessusAgent/run/bin/nasl
      role: NASL scanner during scans
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: nessusd
      role: Agent scanning daemon
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
    - value: nessus-service
      role: Agent service
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
    - value: nessus-agent-module
      role: Optional agent module
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
      detect: false
    - value: nessuscli
      role: Administrative CLI
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
      detect: false
    - value: nasl
      role: NASL scanner during scans
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
      detect: false
    paths:
    - value: /opt/nessus_agent/sbin/nessusd
      role: Agent scanning daemon
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
    - value: /opt/nessus_agent/sbin/nessus-service
      role: Agent service
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
    - value: /opt/nessus_agent/sbin/nessus-agent-module
      role: Optional agent module
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
      detect: false
    - value: /opt/nessus_agent/sbin/nessuscli
      role: Administrative CLI
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
      detect: false
    - value: /opt/nessus_agent/bin/nasl
      role: NASL scanner during scans
      source: https://docs.tenable.com/agent/10_9/Content/Allowlist.htm
      source_party: first-party
      detect: false
recent_research:
- title: Tenable Agent versions 11.2.1 and 11.1.4 fix a path traversal vulnerability
  url: https://www.tenable.com/security/tns-2026-18
  published_utc: '2026-07-14'
  scope_note: Publisher advisory for CVE-2026-15265; elevated risk depends on Agent version and plugin directory
    handling.
updated: '2026-12-10'
updated_utc: '2026-12-10T16:17:15Z'
---

# Tenable Nessus Agent

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:tenable:nessus_agent:10.8.3:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Tenable%20Nessus%20Agent). This verified NVD example is version-specific. Map the installed Nessus Agent version and OS; do not transfer scanner/server CPEs to the endpoint Agent.

## Application brief

Nessus Agent executes local assessment plugins with elevated privileges and reports vulnerability, configuration, and software inventory to its linked manager. The Agent paths distinguish it from the separately installed Nessus scanner, which also uses nessusd. Manager linkage, plugin feed, and scan schedule determine actual coverage.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files\Tenable\Nessus Agent\nessusd.exe` | Agent scanning daemon; scoped to Agent path | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |
| `C:\Program Files\Tenable\Nessus Agent\nessus-service.exe` | Agent service | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |
| `C:\Program Files\Tenable\Nessus Agent\nessus-agent-module.exe` | Optional agent module (context only) | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |
| `C:\Program Files\Tenable\Nessus Agent\nessuscli.exe` | Administrative CLI (context only) | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |
| `C:\Program Files\Tenable\Nessus Agent\nasl.exe` | NASL scanner during scans (context only) | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/Library/NessusAgent/run/sbin/nessusd` | Agent scanning daemon | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |
| `/Library/NessusAgent/run/sbin/nessus-service` | Agent service | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |
| `/Library/NessusAgent/run/sbin/nessus-agent-module` | Optional agent module (context only) | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |
| `/Library/NessusAgent/run/sbin/nessuscli` | Administrative CLI (context only) | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |
| `/Library/NessusAgent/run/bin/nasl` | NASL scanner during scans (context only) | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |

### Linux endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/opt/nessus_agent/sbin/nessusd` | Agent scanning daemon | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |
| `/opt/nessus_agent/sbin/nessus-service` | Agent service | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |
| `/opt/nessus_agent/sbin/nessus-agent-module` | Optional agent module (context only) | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |
| `/opt/nessus_agent/sbin/nessuscli` | Administrative CLI (context only) | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |
| `/opt/nessus_agent/bin/nasl` | NASL scanner during scans (context only) | [vendor](https://docs.tenable.com/agent/10_9/Content/Allowlist.htm) |

## Network telemetry

A cloud-linked agent communicates with Tenable Vulnerability Management, commonly `sensor.cloud.tenable.com`, over TLS; an on-prem deployment instead reports to its configured Nessus Manager. Join the Agent process and product installation path to the enrolled manager FQDN, agent UUID, and scan/heartbeat records. A visit to the Tenable website is not an endpoint presence signal.

## Signing certificates

The reviewed process inventory does not publish a current platform certificate subject, Mac Team ID, or Linux package key. Verify signatures on the installed Agent package before a signer-only detector.

## Company and iconography

[Tenable investor materials](https://investors.tenable.com/static-files/02d8536a-2b49-48dd-8239-dbd29007a34e) trace the U.S. company to 2002. The current product page provides Nessus/Tenable branding; headless Agent installations need not display an icon.

## Analyst notes

The publisher documents alternate Windows Program Files (x86) and non-C-drive installs. Pre-install-check temporary copies and NASL plugin activity are contextual, not baseline daemon evidence. CVE-2026-15265 applies to affected Agent builds; check actual version before treating a process hit as exposure.

## TPRM intake considerations

**Potential risk.** A privileged scanner executes changing plugin content and sends detailed device inventory to a manager. Faulty plugins or broad manager access can affect performance and confidentiality.

**Questions and evidence to request.** Request manager tenancy and region, linked Agent UUID inventory, plugin approval/update controls, scan schedule and resource limits, credential scope, telemetry retention, administrator MFA, agent tamper and removal policy, SBOM, and patch evidence for CVE-2026-15265.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T16:17:15Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-15265](https://nvd.nist.gov/vuln/detail/CVE-2026-15265) | 2026-07-14 | Agent plugin-directory path traversal can permit privileged file writes and potential code execution in affected builds. | 9.1 (v3.1, Critical) |

## Threat intelligence and security research

Product-specific security updates reviewed in the six-month window:

- [Tenable Agent versions 11.2.1 and 11.1.4 fix a path traversal vulnerability](https://www.tenable.com/security/tns-2026-18) — 2026-07-14 UTC. Publisher advisory for CVE-2026-15265; elevated risk depends on Agent version and plugin directory handling.
