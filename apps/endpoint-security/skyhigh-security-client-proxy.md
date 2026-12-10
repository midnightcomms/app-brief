---
title: Skyhigh Security Client Proxy
slug: skyhigh-security-client-proxy
category: endpoint-security
summary: Secure web gateway traffic-steering client for Windows and macOS, with McAfee lineage.
vendor: Skyhigh Security
website: https://www.skyhighsecurity.com/en-us/products/client-proxy.html
supported_os:
- name: Windows
  scope: Skyhigh Client Proxy 4.5+ Windows service.
  source: https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues
  source_party: first-party
- name: macOS
  scope: Skyhigh Client Proxy 4.5+ Mac daemon.
  source: https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues
  source_party: first-party
indicators:
  binaries:
  - value: ScpService.exe
    role: Core Client Proxy Windows service from 4.5
    source: https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues
    source_party: first-party
  - value: SCPUninstallProtection.exe
    role: Uninstall protection component
    source: https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues
    source_party: first-party
    detect: false
  - value: McpService.exe
    role: Legacy Client Proxy through 4.4
    source: https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Skyhigh\SCP\ScpService.exe
    role: Core Client Proxy Windows service from 4.5
    source: https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues
    source_party: first-party
  - value: C:\Program Files\Skyhigh\SCP\SCPUninstallProtection.exe
    role: Uninstall protection component
    source: https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues
    source_party: first-party
    detect: false
  - value: C:\Program Files\McAfee\MCP\McpService.exe
    role: Legacy Client Proxy through 4.4
    source: https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: scpd
      role: Core Mac daemon from 4.5
      source: https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues
      source_party: first-party
    - value: mcpd
      role: Legacy Mac daemon through 4.4
      source: https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues
      source_party: first-party
      detect: false
    paths:
    - value: /usr/local/McAfee/Scp/bin/scpd
      role: Core Mac daemon from 4.5
      source: https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues
      source_party: first-party
    - value: /usr/local/McAfee/Mcp/bin/mcpd
      role: Legacy Mac daemon through 4.4
      source: https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-10'
updated_utc: '2026-12-10T16:05:28Z'
---

# Skyhigh Security Client Proxy

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Skyhigh%20Security%20Client%20Proxy). No exact current Skyhigh Client Proxy CPE was verified in the reviewed NVD CPE dictionary. Historical McAfee Client Proxy names are version-specific.

## Application brief

Client Proxy steers endpoint web traffic to Skyhigh Security Service Edge for policy inspection, even when a user is off-network. It is the successor lineage of McAfee Client Proxy. This card covers the local proxy steering agent, not the full SSE cloud, Trellix Endpoint Security, or the McAfee management agent.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files\Skyhigh\SCP\ScpService.exe` | Core Client Proxy Windows service from 4.5 | [vendor](https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues) |
| `C:\Program Files\Skyhigh\SCP\SCPUninstallProtection.exe` | Uninstall protection component (context only) | [vendor](https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues) |
| `C:\Program Files\McAfee\MCP\McpService.exe` | Legacy Client Proxy through 4.4 (context only) | [vendor](https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues) |

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/usr/local/McAfee/Scp/bin/scpd` | Core Mac daemon from 4.5 | [vendor](https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues) |
| `/usr/local/McAfee/Mcp/bin/mcpd` | Legacy Mac daemon through 4.4 (context only) | [vendor](https://success.skyhighsecurity.com/docs/troubleshooting-client-proxy-installation-issues) |

## Network telemetry

Client Proxy redirects selected traffic to a configured Skyhigh SWG or tenant proxy. Correlate `ScpService.exe` or `scpd` with configured proxy destinations, policy, and ePO or SSE enrollment. Do not infer the agent solely from a generic McAfee framework process or Skyhigh portal visit.

## Signing certificates

No current `ScpService.exe` Authenticode subject or Mac developer certificate fingerprint was verified. Legacy McAfee directory names remain on Mac even in the current Skyhigh build; path lineage is not signing identity.

## Company and iconography

[Skyhigh Security corporate brochure](https://www.skyhighsecurity.com/wp-content/uploads/2023/01/Skyhigh_Security_Corporate_Brochure_Jan-2023.pdf) says the current company launched in 2022 from McAfee Enterprise. The product UI and documentation use Skyhigh branding; Mac binary folders can retain McAfee names.

## Analyst notes

Version 4.5 separates current `ScpService.exe`/`scpd` from older `McpService.exe`/`mcpd`. The generic McAfee SystemCore and Agent processes in the compatibility guide are shared components and are excluded as product detectors. No Linux client was established.

## TPRM intake considerations

**Potential risk.** The local proxy can route or inspect web traffic and apply access decisions. Misconfiguration can block browsing or permit bypass; captured URLs may contain sensitive information.

**Questions and evidence to request.** Request SWG tenant, proxy forwarding rules, TLS inspection and certificate handling, bypass exceptions, local tamper and uninstall controls, update mechanism, admin roles/MFA, logs and retention, region, outage policy, and incident notice.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:05:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story was verified in the six-month review window. Recheck current advisories and incident research before treating this as exhaustive.
