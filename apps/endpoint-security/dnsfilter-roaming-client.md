---
title: DNSFilter Roaming Client
slug: dnsfilter-roaming-client
category: endpoint-security
summary: Off-network DNS filtering and policy enforcement agent for managed Windows and macOS endpoints.
vendor: DNSFilter
website: https://www.dnsfilter.com/products/roaming-clients
supported_os:
- name: Windows
  scope: Roaming Client Agent Service, watchdog, and tray process.
  source: https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments
  source_party: first-party
- name: macOS
  scope: Roaming Client app and privileged helper.
  source: https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments
  source_party: first-party
indicators:
  binaries:
  - value: DNSFilter Agent.exe
    role: Windows Agent Service
    source: https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments
    source_party: first-party
  - value: DNSFilter Agent Service Manager.exe
    role: Service watchdog
    source: https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments
    source_party: first-party
  - value: DNSFilter Agent TrayIcon.exe
    role: User tray process
    source: https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\DNSFilter Agent\Agent\DNSFilter Agent.exe
    role: Windows Agent Service
    source: https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments
    source_party: first-party
  - value: C:\Program Files\DNSFilter Agent\Service Manager\DNSFilter Agent Service Manager.exe
    role: Service watchdog
    source: https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments
    source_party: first-party
  - value: C:\Program Files\DNSFilter Agent\Tray Icon\DNSFilter Agent TrayIcon.exe
    role: User tray process
    source: https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: DNSFilter Agent
      role: Mac client
      source: https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments
      source_party: first-party
    - value: com.dnsfilter.agent.macos.helper
      role: Privileged Mac helper
      source: https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments
      source_party: first-party
    paths:
    - value: /Applications/DNSFilter Agent.app/Contents/MacOS/DNSFilter Agent
      role: Mac client
      source: https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments
      source_party: first-party
    - value: /Library/PrivilegedHelperTools/com.dnsfilter.agent.macos.helper
      role: Privileged Mac helper
      source: https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments
      source_party: first-party
recent_research: []
updated: '2026-12-10'
updated_utc: '2026-12-10T16:05:28Z'
---

# DNSFilter Roaming Client

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=DNSFilter%20Roaming%20Client). No exact NVD CPE was verified for the current Roaming Client; a DNSFilter cloud-service name would not identify the endpoint package.

## Application brief

The Roaming Client applies DNSFilter policy when a laptop leaves the office. It steers DNS requests to the configured filtering infrastructure and associates them with a device and user. Windows, Mac, and legacy whitelabel packages share the product family, but exact filenames differ.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files\DNSFilter Agent\Agent\DNSFilter Agent.exe` | Windows Agent Service | [vendor](https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments) |
| `C:\Program Files\DNSFilter Agent\Service Manager\DNSFilter Agent Service Manager.exe` | Service watchdog | [vendor](https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments) |
| `C:\Program Files\DNSFilter Agent\Tray Icon\DNSFilter Agent TrayIcon.exe` | User tray process (context only) | [vendor](https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments) |

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/Applications/DNSFilter Agent.app/Contents/MacOS/DNSFilter Agent` | Mac client | [vendor](https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments) |
| `/Library/PrivilegedHelperTools/com.dnsfilter.agent.macos.helper` | Privileged Mac helper | [vendor](https://help.dnsfilter.com/hc/en-us/articles/49866440358675-Security-best-practices-for-DNSFilter-deployments-in-regulated-environments) |

## Network telemetry

The Windows client can operate in fail-closed mode in Classic DNS Filtering; DNS PreCheck changes to fail-open when resolvers are unreachable. Hunt for the agent service plus DNS resolver traffic and dashboard device activity. Use the tenant-configured DNSFilter resolver and feature mode rather than any single public `dnsfilter.com` visit.

## Signing certificates

The reviewed publisher process inventory does not provide Windows Authenticode or Mac Developer ID identities. Inspect enrolled package signatures on a managed device before signer-only detection.

## Company and iconography

[DNSFilter history](https://www.dnsfilter.com/about) dates the company to 2015. A [third-party company profile](https://www.cbinsights.com/company/dnsfilter) places its origin in the United States. The client may show a tray/menu icon, but the current brand mark should come from the publisher site.

## Analyst notes

The publisher documents legacy whitelabel installs replacing `DNSFilter Agent` with `DNS Agent` in folder and file names. The card records current branded paths only; a detection miss on a whitelabel endpoint does not rule out DNSFilter. No Linux Roaming Client was verified.

## TPRM intake considerations

**Potential risk.** A faulty DNS policy or fail-closed outage can block name resolution. DNS logs may reveal users, hostnames, and web activity.

**Questions and evidence to request.** Request resolver regions, DNS log and identity retention, policy allowlist approvals, failover mode, TLS certificate deployment, on-device tamper resistance, update cadence, dashboard roles/MFA, SIEM export licensing, and deprovisioning.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:05:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story was verified in the six-month review window. Recheck current advisories and incident research before treating this as exhaustive.
