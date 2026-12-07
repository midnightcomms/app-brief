---
title: Roster RMM
slug: roster-rmm
vendor: Roster open-source project
website: https://github.com/boonkerz/roster
summary: Self-hosted remote monitoring and management with cross-platform Go agents.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:02:47Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Roster%20RMM
  scope_note: An exact product CPE mapping was not established during this review. The NVD API was inaccessible
    from this environment; this is not a claim that no product CVEs exist.
cve_snapshot:
  cves: []
  checked_utc: '2026-12-07T17:02:47Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
supported_os:
- name: Windows
  scope: Installed Go agent as Windows service.
  source: https://github.com/boonkerz/roster/blob/master/deploy/windows/install-agent.ps1
  source_party: first-party
- name: Linux
  scope: Installed Go agent with systemd service.
  source: https://github.com/boonkerz/roster/blob/master/deploy/linux/pc-inventory-agent.service
  source_party: first-party
- name: macOS
  scope: Installed Go agent with launchd service.
  source: https://github.com/boonkerz/roster/blob/master/deploy/macos/com.pc-inventory.agent.plist
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: agent.exe
    role: Windows Roster agent executable; generic basename must be path-guarded.
    source: https://github.com/boonkerz/roster/blob/master/deploy/windows/install-agent.ps1
    source_party: first-party
  paths:
  - value: C:\Program Files\Roster\agent.exe
    role: Windows installer destination for Roster agent.
    source: https://github.com/boonkerz/roster/blob/master/deploy/windows/install-agent.ps1
    source_party: first-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  Linux:
    processes:
    - value: roster-agent
      role: Linux agent executable started by systemd.
      source: https://github.com/boonkerz/roster/blob/master/deploy/linux/pc-inventory-agent.service
      source_party: first-party
    paths:
    - value: /usr/local/bin/roster-agent
      role: Linux agent service ExecStart path.
      source: https://github.com/boonkerz/roster/blob/master/deploy/linux/pc-inventory-agent.service
      source_party: first-party
  macOS:
    processes:
    - value: roster-agent
      role: macOS agent executable started by launchd.
      source: https://github.com/boonkerz/roster/blob/master/deploy/macos/com.pc-inventory.agent.plist
      source_party: first-party
    paths:
    - value: /usr/local/bin/roster-agent
      role: macOS launchd ProgramArguments path.
      source: https://github.com/boonkerz/roster/blob/master/deploy/macos/com.pc-inventory.agent.plist
      source_party: first-party
---

# Roster RMM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Roster%20RMM). An exact product CPE mapping was not established during this review. The NVD API was inaccessible from this environment; this is not a claim that no product CVEs exist.

## Application brief

Roster is a self-hosted MSP-style RMM. A Go server embeds a React console and agent binaries; installed agents report inventory and monitoring checks, poll tasks, run scripts, manage updates and support remote terminal and desktop capabilities. The server issues per-device enrollment tokens and the agent connects outbound, so the controller is organization-specific.

## Endpoint footprint

The Windows deployment script copies an agent to `C:\Program Files\Roster\agent.exe`, sets `C:\ProgramData\Roster\agent.yaml` and registers `roster-agent` as a service. The generic `agent.exe` name is guarded by its exact path. Linux’s systemd template executes `/usr/local/bin/roster-agent` with `/etc/roster/agent.yaml`; macOS’s launchd plist uses the same executable and config paths. The source has legacy `pc-inventory` filenames in deployment templates, so inventory should match actual binary/config contents rather than the template filename alone.

## Operating system support

- **Windows:** Installed Go agent as Windows service. ([source](https://github.com/boonkerz/roster/blob/master/deploy/windows/install-agent.ps1), first party).
- **Linux:** Installed Go agent with systemd service. ([source](https://github.com/boonkerz/roster/blob/master/deploy/linux/pc-inventory-agent.service), first party).
- **macOS:** Installed Go agent with launchd service. ([source](https://github.com/boonkerz/roster/blob/master/deploy/macos/com.pc-inventory.agent.plist), first party).

## Network telemetry

Agents use outbound HTTPS/TLS to the customer-managed Roster server and may long-poll for commands. The project describes optional CA pinning and enrollment tokens; no fixed cloud domain exists. Correlate exact endpoint executable paths with the approved server URL and audit log.

## Signing certificates

The repository builds cross-platform Go binaries, but a stable OS code-signing identity or certificate fingerprint was not verified. Confirm hashes and signatures of the exact artifacts distributed to endpoints.

## Company and iconography

Roster is an open-source project maintained by the `boonkerz` GitHub account, with a dedicated Roster visual identity and bilingual English/German UI. A registered publisher, country and legal founding year were not established; 2026 is a repository-activity date, not incorporation.

## Analyst notes

This is an RMM agent with script execution, patching and remote desktop capability. Verify the configured server, enrollment and device token, service account, update channel, technician RBAC and remote-session records. The viewer and tray components are separate operator-side binaries.

## TPRM intake considerations

For self-hosted deployment, assess server exposure, MFA/TOTP, RBAC, agent token rotation, CA pinning, remote desktop consent, script approval, update provenance, audit export and backup recovery. Confirm the organization’s support obligations for all three desktop OS agents.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:02:47Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research article published in the past six months was verified in this review. This does not establish absence of abuse.

## Sources and credits

- [Product or indicator evidence](https://github.com/boonkerz/roster) (first party)
- [Product or indicator evidence](https://github.com/boonkerz/roster/blob/master/README.md) (first party)
- [Product or indicator evidence](https://github.com/boonkerz/roster/blob/master/deploy/agent.yaml.example) (first party)
- [Product or indicator evidence](https://github.com/boonkerz/roster/blob/master/deploy/linux/pc-inventory-agent.service) (first party)
- [Product or indicator evidence](https://github.com/boonkerz/roster/blob/master/deploy/macos/com.pc-inventory.agent.plist) (first party)
- [Product or indicator evidence](https://github.com/boonkerz/roster/blob/master/deploy/windows/install-agent.ps1) (first party)
