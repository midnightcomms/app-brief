---
title: CyberArk / Idira Endpoint Privilege Manager
slug: cyberark-endpoint-privilege-manager
category: endpoint-security
summary: Endpoint least-privilege and application-control agent across Windows, macOS, and Linux, now branded Idira
  EPM.
vendor: CyberArk
website: https://www.paloaltonetworks.com/idira
first_party_domains:
- cyberark.com
supported_os:
- name: Windows
  scope: EPM Windows agent; vf_agent.exe in the documented default agent folder.
  source: https://live.paloaltonetworks.com/t5/idira-success-blogs/better-together-configuring-lcd-with-idira-pam-and-idira-epm/ba-p/1430323
  source_party: first-party
- name: macOS
  scope: EPM Mac agent and system extension, including legacy CyberArk branding.
  source: https://live.paloaltonetworks.com/t5/endpoint-privilege-manager-epm/epm-on-prem-integrating-epm-agent-with-jamf-pro/ta-p/1428422
  source_party: first-party
- name: Linux
  scope: EPM Linux agent with epmd daemon and epmcli CLI.
  source: https://docs.cyberark.com/epm/latest/en/content/installation/linux-agentcommands.htm
  source_party: first-party
indicators:
  binaries:
  - value: vf_agent.exe
    role: Windows EPM agent executable
    source: https://live.paloaltonetworks.com/t5/idira-success-blogs/better-together-configuring-lcd-with-idira-pam-and-idira-epm/ba-p/1430323
    source_party: first-party
  paths:
  - value: C:\Program Files\CyberArk\Endpoint Privilege Manager\Agent\vf_agent.exe
    role: Default Windows EPM image path
    source: https://live.paloaltonetworks.com/t5/idira-success-blogs/better-together-configuring-lcd-with-idira-pam-and-idira-epm/ba-p/1430323
    source_party: first-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: CyberArkEPM
      role: macOS agent command and process name, legacy and transitional builds
      source: https://live.paloaltonetworks.com/t5/idira-success-blogs/better-together-configuring-lcd-with-idira-pam-and-idira-epm/ba-p/1430323
      source_party: first-party
    - value: com.cyberark.CyberArkEPMEndpointSecurityExtension
      role: macOS endpoint-security system extension identifier
      source: https://live.paloaltonetworks.com/t5/endpoint-privilege-manager-epm/epm-on-prem-integrating-epm-agent-with-jamf-pro/ta-p/1428422
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Application Support/CyberArk/
      role: Legacy Mac agent data directory; package-version context
      source: https://live.paloaltonetworks.com/t5/endpoint-privilege-manager-epm/epm-on-prem-integrating-epm-agent-with-jamf-pro/ta-p/1428422
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: epmd
      role: Linux EPM daemon name
      source: https://docs.cyberark.com/epm/latest/en/content/installation/linux-agentcommands.htm
      source_party: first-party
    paths:
    - value: /opt/cyberark/epm/bin/epmcli
      role: Linux EPM command-line executable, file-presence evidence
      source: https://docs.cyberark.com/epm/latest/en/content/installation/linux-agentcommands.htm
      source_party: first-party
    - value: /var/opt/cyberark/epm/log/epm.log
      role: Linux diagnostic log; context only
      source: https://live.paloaltonetworks.com/t5/idira-success-blogs/better-together-configuring-lcd-with-idira-pam-and-idira-epm/ba-p/1430323
      source_party: first-party
      detect: false
recent_research:
- title: Idira EPM agent security fixes in version 26.5
  url: https://docs.cyberark.com/epm/latest/en/content/release%20notes/rn-os-linux.htm#Version2650
  published_utc: '2026-06-11'
  scope_note: Linux release notes describe 26.5 security enhancements; the three linked CVE records establish affected
    platform and version scope.
updated: '2026-12-10'
updated_utc: '2026-12-10T15:55:48Z'
---

# CyberArk / Idira Endpoint Privilege Manager

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Idira%20Endpoint%20Privilege%20Manager). The 2026 Idira/CyberArk rename and platform-specific CPEs require a fresh NVD CPE dictionary match. The three listed CVEs are product-named in published CVE records, independent of a family-CPE assertion.

## Application brief

[CyberArk Endpoint Privilege Manager](https://www.paloaltonetworks.com/idira) enforces least privilege, application elevation, and policy-based controls at the endpoint. The same product lineage is now branded Idira EPM after [Palo Alto Networks acquired CyberArk](https://investors.paloaltonetworks.com/news-releases/news-release-details/palo-alto-networks-completes-acquisition-cyberark-secure--ai-era). This card covers the EPM endpoint agent only, not CyberArk PAM vault, Remote Access, or the Palo Alto Cortex endpoint agent.

## Endpoint footprint

The [publisher's Windows walkthrough](https://live.paloaltonetworks.com/t5/idira-success-blogs/better-together-configuring-lcd-with-idira-pam-and-idira-epm/ba-p/1430323) gives the default `C:\Program Files\CyberArk\Endpoint Privilege Manager\Agent\vf_agent.exe` path. Match process image and that folder together. The same walkthrough names `CyberArkEPM` on Mac; its exact image path can change with Idira branding, so only the name is an active Mac process clue. [Publisher MDM guidance](https://live.paloaltonetworks.com/t5/endpoint-privilege-manager-epm/epm-on-prem-integrating-epm-agent-with-jamf-pro/ta-p/1428422) identifies the `com.cyberark.CyberArkEPMEndpointSecurityExtension` bundle ID and Team ID. On Linux, the [EPM CLI reference](https://docs.cyberark.com/epm/latest/en/content/installation/linux-agentcommands.htm) names the `epmd` daemon, `cyberark-epm.service`, and `/opt/cyberark/epm/bin/epmcli`. The CLI path is file-presence evidence and should be paired with daemon status; it is not a persistent process.

## Network telemetry

The [Linux agent status example](https://docs.cyberark.com/epm/latest/en/content/installation/linux-agentcommands.htm) displays tenant-specific `DispatcherURL` and `ManagerURL` values plus policy and keep-alive timestamps. Windows and Mac also communicate with the configured EPM service. Record the actual dispatcher/manager URLs, tenant, agent ID, TLS connection, and enrollment before attributing traffic. No universal CyberArk or Palo Alto hostname is a product-specific EPM detector.

## Signing certificates

The [publisher's macOS MDM profile](https://live.paloaltonetworks.com/t5/endpoint-privilege-manager-epm/epm-on-prem-integrating-epm-agent-with-jamf-pro/ta-p/1428422) gives Apple Team ID `DF8U2CCCD8` for the CyberArk EPM system extension. No current Windows Authenticode subject, serial, or full certificate fingerprint was established. Team ID is a signing-identity clue, not a complete X.509 certificate; the certificate array remains empty until a deployed image is verified.

## Company and iconography

[CyberArk's SEC filing](https://www.sec.gov/Archives/edgar/data/1598110/000117891325000811/zk2532806.htm) dates its founding to 1999 and identifies the Israeli company. [Palo Alto Networks completed the acquisition](https://investors.paloaltonetworks.com/news-releases/news-release-details/palo-alto-networks-completes-acquisition-cyberark-secure--ai-era) in 2026 and [introduced the Idira identity brand](https://investors.paloaltonetworks.com/news-releases/news-release-details/palo-alto-networks-introduces-idira-next-generation-identity). Current UI and installation packages may retain CyberArk names. Use the current product page for marks and distinguish identity-platform branding from local executable identity.

## Analyst notes

Inventory both CyberArk and Idira aliases as one EPM product family. Correlate process path, service, set ID, version, and actual policy heartbeat. Version 26.5 is the important boundary for the three June 2026 EPM CVEs; the Linux daemon issue does not apply to Windows or Mac. A stale CyberArk directory or the `epmcli` CLI alone does not prove a running managed agent.

## TPRM intake considerations

**Potential risk.** The high-privilege agent can alter execution and elevation decisions, monitor user activity, and interact with privileged local accounts. A policy or service outage could affect administrators and recovery workflows.

**Questions and evidence to request.** Document tenant region and hosting, least-privilege policies and approvals, break-glass control, credential rotation linkage, local log and event retention, role separation, MFA, installer signing and Team ID, update cadence, anti-tamper controls, support access, incident notice, and exit procedures. Confirm migration terms and subprocessors after the Idira rebrand.

## CVEs published in the past six months

**Verified NVD product mentions: at least 3.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T15:55:48Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-45176](https://nvd.nist.gov/vuln/detail/CVE-2026-45176) | 2026-06-11 | Internal communications or file-operation handling may permit local privilege escalation. | 8.9 (v4.0, High) |
| [CVE-2026-45175](https://nvd.nist.gov/vuln/detail/CVE-2026-45175) | 2026-06-11 | Agent validation weakness can bypass internal security or cryptographic checks. | 8.5 (v4.0, High) |
| [CVE-2026-45174](https://nvd.nist.gov/vuln/detail/CVE-2026-45174) | 2026-06-11 | Linux EPM agent daemon initialization may be bypassed by a local attacker. | 8.5 (v4.0, High) |

## Threat intelligence and security research

Product-specific research and security updates reviewed over the six-month window:

- [Idira EPM agent security fixes in version 26.5](https://docs.cyberark.com/epm/latest/en/content/release%20notes/rn-os-linux.htm#Version2650) — 2026-06-11 UTC. Linux release notes describe 26.5 security enhancements; the three linked CVE records establish affected platform and version scope.
