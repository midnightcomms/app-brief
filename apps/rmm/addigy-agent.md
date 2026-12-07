---
title: Addigy Agent
slug: addigy-agent
summary: macOS management Agent enabling Addigy inventory, scripts, remote terminal and LiveDesktop.
vendor: Addigy
website: https://addigy.com/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:46:30Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Addigy%20Agent
  scope_note: An exact product CPE mapping was not established during this review. The public API was rate limited;
    this is not a claim that no CPE or CVEs exist.
cve_snapshot:
  checked_utc: '2026-12-07T13:46:30Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
supported_os:
- name: macOS
  scope: Agent binaries and LaunchDaemons run on managed Macs; other Apple device types use MDM without this Agent.
  source: https://support.addigy.com/hc/en-us/articles/4414558437651-Overview-Addigy-Agent
  source_party: first-party
recent_research: []
indicators:
  binaries: []
  paths: []
  domains:
  - value: prod.addigy.com
    role: LOLRMM cloud hostname lead; shared platform use.
    source: https://lolrmm.io/tools/addigy/
    source_party: third-party
    detect: false
  - value: agents.addigy.com
    role: LOLRMM Agent distribution hostname; not agent-only telemetry.
    source: https://lolrmm.io/tools/addigy/
    source_party: third-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: go-agent
      role: Primary Addigy Agent executable.
      source: https://support.addigy.com/hc/en-us/articles/4403542654483-Addigy-Antivirus-and-Antimalware-Exclusion-Recommendations
      source_party: first-party
    - value: auditor
      role: Addigy inventory/audit component; generic basename requires product path.
      source: https://support.addigy.com/hc/en-us/articles/4403542654483-Addigy-Antivirus-and-Antimalware-Exclusion-Recommendations
      source_party: first-party
      detect: false
    - value: collector
      role: Addigy fact and telemetry collector; generic basename requires product path.
      source: https://support.addigy.com/hc/en-us/articles/4403542654483-Addigy-Antivirus-and-Antimalware-Exclusion-Recommendations
      source_party: first-party
      detect: false
    - value: tunnel
      role: LiveDesktop tunnel component; generic basename requires product path.
      source: https://support.addigy.com/hc/en-us/articles/4403542654483-Addigy-Antivirus-and-Antimalware-Exclusion-Recommendations
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Addigy/go-agent
      role: Primary Agent executable under the Addigy root.
      source: https://support.addigy.com/hc/en-us/articles/4403542654483-Addigy-Antivirus-and-Antimalware-Exclusion-Recommendations
      source_party: first-party
    - value: /Library/Addigy/tunnel
      role: LiveDesktop tunnel component path.
      source: https://support.addigy.com/hc/en-us/articles/4403542654483-Addigy-Antivirus-and-Antimalware-Exclusion-Recommendations
      source_party: first-party
      detect: false
    - value: /Library/LaunchDaemons/com.addigy.agent.plist
      role: Agent startup LaunchDaemon.
      source: https://support.addigy.com/hc/en-us/articles/26329427518099-FAQ-Troubleshooting-Agent-Connection-Issues-macOS
      source_party: first-party
      detect: false
---

# Addigy Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Addigy%20Agent). An exact product CPE mapping was not established during this review. The public API was rate limited; this is not a claim that no CPE or CVEs exist.

## Application brief

The Addigy Agent is a macOS-only process that complements the Apple MDM channel. It gathers Device Facts and online state, deploys software and scripts, supports LiveTerminal through SSH and LiveDesktop through remote desktop services, and can launch Splashtop. The Agent starts through `com.addigy.agent.plist` and runs with root-level permissions. iOS, iPadOS and tvOS are supported by Addigy MDM but do not run this Agent; they are outside this endpoint card.

## Endpoint footprint

**macOS process names**

- `go-agent` — Primary Addigy Agent executable. ([first party](https://support.addigy.com/hc/en-us/articles/4403542654483-Addigy-Antivirus-and-Antimalware-Exclusion-Recommendations)).
- `auditor` — Addigy inventory/audit component; generic basename requires product path. ([first party](https://support.addigy.com/hc/en-us/articles/4403542654483-Addigy-Antivirus-and-Antimalware-Exclusion-Recommendations)); context only.
- `collector` — Addigy fact and telemetry collector; generic basename requires product path. ([first party](https://support.addigy.com/hc/en-us/articles/4403542654483-Addigy-Antivirus-and-Antimalware-Exclusion-Recommendations)); context only.
- `tunnel` — LiveDesktop tunnel component; generic basename requires product path. ([first party](https://support.addigy.com/hc/en-us/articles/4403542654483-Addigy-Antivirus-and-Antimalware-Exclusion-Recommendations)); context only.

**macOS executable paths and folders**

- `/Library/Addigy/go-agent` — Primary Agent executable under the Addigy root. ([first party](https://support.addigy.com/hc/en-us/articles/4403542654483-Addigy-Antivirus-and-Antimalware-Exclusion-Recommendations)).
- `/Library/Addigy/tunnel` — LiveDesktop tunnel component path. ([first party](https://support.addigy.com/hc/en-us/articles/4403542654483-Addigy-Antivirus-and-Antimalware-Exclusion-Recommendations)); context only.
- `/Library/LaunchDaemons/com.addigy.agent.plist` — Agent startup LaunchDaemon. ([first party](https://support.addigy.com/hc/en-us/articles/26329427518099-FAQ-Troubleshooting-Agent-Connection-Issues-macOS)); context only.

The exact `/Library/Addigy/go-agent` path and launchd label are vendor documented. `auditor`, `collector` and `tunnel` are legitimate sibling components but their basenames are generic, so they are context only and should be matched only under `/Library/Addigy`. A Mac enrolled in Addigy MDM may look online while the Agent itself is unresponsive; confirm the daemon and a recent successful command.

## Operating system support

- **macOS:** Agent binaries and LaunchDaemons run on managed Macs; other Apple device types use MDM without this Agent. ([first party](https://support.addigy.com/hc/en-us/articles/4414558437651-Overview-Addigy-Agent)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

Addigy documents outbound Agent traffic to `*.addigy.com` over TCP 443 with no inbound Agent port. LiveDesktop adds different admin-side ports and endpoint traffic on 443. LOLRMM-specific hosts are discovery leads, but the same namespace serves the browser console; correlate DNS/TLS with `/Library/Addigy/go-agent` and tenant enrollment.

**Reviewed hostname leads**

- `prod.addigy.com` — LOLRMM cloud hostname lead; shared platform use. ([third party](https://lolrmm.io/tools/addigy/)); context only.
- `agents.addigy.com` — LOLRMM Agent distribution hostname; not agent-only telemetry. ([third party](https://lolrmm.io/tools/addigy/)); context only.

## Signing certificates

No full current macOS leaf certificate, Team ID or certificate expiry for the Agent was established in the reviewed sources. The official package should be assessed with macOS codesign and notarization data on the installed build before a signing rule is proposed.

## Company and iconography

Addigy publishes the Mac-management platform and its blue cloud/device wordmark on official pages. Its support documentation separates the macOS Agent from Apple MDM and documents security controls. The publisher legal entity, founding year and country were not established in this review.

## Analyst notes

Agent presence grants root-level management and remote script capability. Confirm the tenant, enrolled policy, operator roles and whether LiveTerminal, LiveDesktop or Splashtop are enabled. Review launchd persistence, executed scripts and remote session history; do not confuse an MDM check-in with a live Agent process.

## TPRM intake considerations

Ask for the contracting entity, data residency and subprocessors; distinguish MDM command rights from Agent root execution. Review admin MFA, least-privilege roles, scripting approvals, LiveTerminal/LiveDesktop consent and logs, remote software deployment, update signature checks, certificate pinning, incident notification and removal of enrollment and Agent binaries on termination.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:46:30Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research story published in the past six months was verified in this review. This is a research gap, not evidence of no abuse or vulnerabilities.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/addigy/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Addigy Agent platform and capabilities](https://support.addigy.com/hc/en-us/articles/4414558437651-Overview-Addigy-Agent) (first party)
- [Addigy Agent paths and components](https://support.addigy.com/hc/en-us/articles/4403542654483-Addigy-Antivirus-and-Antimalware-Exclusion-Recommendations) (first party)
- [Addigy ports and hostnames](https://support.addigy.com/hc/en-us/articles/4403549696275-Complete-Port-Usage-for-Addigy) (first party)
- [Agent privilege and transport security](https://support.addigy.com/hc/en-us/articles/4403542599955-Addigy-Security-Compliance) (first party)
- [Agent LaunchDaemon and connection troubleshooting](https://support.addigy.com/hc/en-us/articles/26329427518099-FAQ-Troubleshooting-Agent-Connection-Issues-macOS) (first party)
