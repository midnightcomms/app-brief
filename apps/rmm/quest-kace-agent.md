---
title: Quest KACE SMA Agent
slug: quest-kace-agent
vendor: Quest Software
website: https://www.quest.com/kace/
summary: Endpoint agent for Quest KACE Systems Management Appliance inventory, patching, software distribution,
  and scripted administration.
supported_os:
- name: Windows
  scope: SMA 15.1 supports selected Windows 10/11 and Windows Server 2016–2025 releases; verify edition and release
    in the matrix.
  source: https://support.quest.com/technical-documents/kace-systems-management-appliance/15.1/technical-specifications-for-virtual-appliances/
  source_party: first-party
- name: macOS
  scope: SMA 15.1 supports macOS 14, 15 and 26 agents; this differs from agentless macOS inventory.
  source: https://support.quest.com/technical-documents/kace-systems-management-appliance/15.1/technical-specifications-for-virtual-appliances/
  source_party: first-party
- name: Linux
  scope: SMA 15.1 supports listed RHEL, Ubuntu LTS, SLES and Raspbian releases; generic packages outside the matrix
    are unsupported.
  source: https://support.quest.com/technical-documents/kace-systems-management-appliance/15.1/technical-specifications-for-virtual-appliances/
  source_party: first-party
indicators:
  binaries:
  - value: konea.exe
    role: Persistent Windows SMA communication process
    source: https://support.quest.com/kb/4272244/which-directories-and-files-do-i-need-to-allow-list-for-the-sma-agent
    source_party: first-party
    detect: true
  - value: AMPAgent.exe
    role: Windows agent process in Quest component list
    source: https://support.quest.com/kb/4272244/which-directories-and-files-do-i-need-to-allow-list-for-the-sma-agent
    source_party: first-party
    detect: true
  - value: AMPWatchDog.exe
    role: Agent watchdog
    source: https://support.quest.com/kb/4272244/which-directories-and-files-do-i-need-to-allow-list-for-the-sma-agent
    source_party: first-party
    detect: true
  - value: AMPTools.exe
    role: Administrative agent utility
    source: https://support.quest.com/kb/4272244/which-directories-and-files-do-i-need-to-allow-list-for-the-sma-agent
    source_party: first-party
    detect: true
  - value: Inventory.exe
    role: Inventory helper; use only with Quest path guard
    source: https://support.quest.com/kb/4272244/which-directories-and-files-do-i-need-to-allow-list-for-the-sma-agent
    source_party: first-party
    detect: true
  - value: KacePatch.exe
    role: Patch deployment helper
    source: https://support.quest.com/kb/4272244/which-directories-and-files-do-i-need-to-allow-list-for-the-sma-agent
    source_party: first-party
    detect: true
  - value: KDeploy.exe
    role: Software deployment helper
    source: https://support.quest.com/kb/4272244/which-directories-and-files-do-i-need-to-allow-list-for-the-sma-agent
    source_party: first-party
    detect: true
  - value: KInventory.exe
    role: Inventory collector
    source: https://support.quest.com/kb/4272244/which-directories-and-files-do-i-need-to-allow-list-for-the-sma-agent
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\Quest\Kace\
    role: SMA 14+ 64-bit executable directory
    source: https://support.quest.com/kb/4272244/which-directories-and-files-do-i-need-to-allow-list-for-the-sma-agent
    source_party: first-party
    detect: true
  - value: C:\Program Files (x86)\Quest\Kace\
    role: Older 32-bit agent executable directory
    source: https://support.quest.com/kb/4272244/which-directories-and-files-do-i-need-to-allow-list-for-the-sma-agent
    source_party: first-party
    detect: true
  - value: C:\ProgramData\Quest\Kace\
    role: Windows configuration and log data, not an executable root
    source: https://support.quest.com/kb/4272244/which-directories-and-files-do-i-need-to-allow-list-for-the-sma-agent
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research: []
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:07:35Z'
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: konea
      role: Current Mac persistent agent process
      source: https://support.quest.com/pt-br/technical-documents/kace-systems-management-appliance/15.0/administration-guide/127
      source_party: first-party
      detect: true
    - value: AMPAgent
      role: Legacy Mac agent process, version 8 or earlier
      source: https://support.quest.com/kb/4213411/mac-agent-troubleshooting-basics
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Application Support/Quest/KACE/bin/
      role: Mac agent executable directory
      source: https://support.quest.com/technical-documents/kace-systems-management-appliance/14.1%20common%20documents/administration-guide/161
      source_party: first-party
      detect: true
    - value: /Library/Application Support/Quest/KACE/data/
      role: Mac agent data directory
      source: https://support.quest.com/technical-documents/kace-systems-management-appliance/14.1%20common%20documents/administration-guide/161
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: konea
      role: Linux persistent SMA agent process
      source: https://support.quest.com/pt-br/technical-documents/kace-systems-management-appliance/15.0/administration-guide/127
      source_party: first-party
      detect: true
    - value: AMPAgent
      role: Additional agent component; version-specific
      source: https://support.quest.com/pt-br/technical-documents/kace-systems-management-appliance/15.0/administration-guide/127
      source_party: first-party
      detect: false
    paths:
    - value: /opt/quest/kace/bin/
      role: Linux agent executable directory
      source: https://support.quest.com/technical-documents/kace-systems-management-appliance/14.1%20common%20documents/administration-guide/161
      source_party: first-party
      detect: true
    - value: /var/quest/kace/
      role: Linux agent data directory
      source: https://support.quest.com/technical-documents/kace-systems-management-appliance/14.1%20common%20documents/administration-guide/161
      source_party: first-party
      detect: false
---

# Quest KACE SMA Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Quest+KACE+Agent). The reviewed NVD search did not return an exact current CPE for the Quest KACE SMA Agent endpoint component. This is a mapping gap, not a verified zero-vulnerability claim; sibling products and server components are excluded.

## Application brief

The KACE SMA agent is the endpoint component of a customer-operated or hosted systems-management appliance. Quest's [15.0 component inventory](https://support.quest.com/pt-br/technical-documents/kace-systems-management-appliance/15.0/administration-guide/127) identifies `konea` as a persistent process on all three desktop platforms, plus inventory, patch, watchdog and deployment helpers. Administrators can inventory devices, distribute software, run scripts and apply patches from the appliance. These features make the relationship between a process and its approved SMA tenant more useful than filename alone.

## Endpoint footprint

Quest's [allowlisting guide](https://support.quest.com/kb/4272244/which-directories-and-files-do-i-need-to-allow-list-for-the-sma-agent) places modern Windows binaries under `C:\Program Files\Quest\Kace\` and older 32-bit agents under the x86 tree. It distinguishes `C:\ProgramData\Quest\Kace\` as configuration/log data. The [agent directory map](https://support.quest.com/technical-documents/kace-systems-management-appliance/14.1%20common%20documents/administration-guide/161) places Mac binaries in `/Library/Application Support/Quest/KACE/bin/` and Linux binaries in `/opt/quest/kace/bin/`; their separate data trees are listed in the inventory. `AMPAgent` on Mac is a legacy process and is not turned into a generated detection.

## Network telemetry

Quest's [network matrix](https://support.quest.com/kb/4211365/which-network-ports-and-urls-are-required-for-the-kace-sma-appliance-to-function) describes agent-to-appliance communication over HTTPS 443, with configuration-dependent provisioning ports and separate appliance update hosts. The endpoint's appliance hostname is tenant-specific. `*.kace.com` in [LOLRMM](https://lolrmm.io/tools/quest-kace-agent-formerly-dell-kace/) is therefore background context, not a reliable agent network indicator; this brief generates no fixed-domain hunt. Investigate `konea` connections to the configured appliance and validate the destination against the authorized deployment record.

## Signing certificates

[LOLRMM sample records](https://lolrmm.io/tools/quest-kace-agent-formerly-dell-kace/) name `Quest Software Inc.` as a historical Windows signer and supply SHA-1 thumbprints, but no complete current leaf certificate with SHA-256 fingerprint and validity dates. The signer is shown as an observed name; confirm the actual installed binary's Authenticode trust chain before using it as an allow rule.

## Company and iconography

[Quest Software's public filing](https://www.sec.gov/Archives/edgar/data/1088033/000119312511045005/d10k.htm) establishes its US corporate history and 1987 incorporation. Quest presents KACE in its [current product family](https://www.quest.com/kace/); use that site for current logo and branding. The KACE agent, KACE SMA appliance and KACE as a Service are related but distinct components with different exposure and vulnerability scope.

## Analyst notes

For unexpected presence, identify the SMA appliance or KACE as a Service tenant in `amp.conf` and the agent's `konea` log, then compare deployment time with an approved change. Separate agent execution from administrator-triggered scripts, patch helpers and Splashtop sessions. The [vendor log guide](https://support.quest.com/kb/4299403/reviewing-kace-agent-logs-during-troubleshooting) identifies platform-specific log directories.

## TPRM intake considerations

**Risk scenario.** A compromised SMA administrator or exposed appliance can turn a legitimate agent into software deployment and script-execution reach across managed endpoints. The appliance is a separate security boundary; agent presence does not prove compromise.

**Intake evidence to request.**

- Identify hosting model, appliance hostname, network exposure, managed endpoint groups and the administrators allowed to run scripts, packages and patches.
- Provide MFA/SSO, role separation, approval workflow, audit export, agent certificate validation and appliance hardening evidence for the proposed deployment.
- Map inventory fields, patch payload origin, remote-control integration, data residency, retention and subprocessor obligations.
- Require an offboarding plan that revokes administrator access, stops tasks, removes agents and remote-control add-ons, and deletes stored endpoint data.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:58:20Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research article published in the past six calendar months was verified at review time. This is a research result, not evidence of no abuse.

## Sources and credits

[LOLRMM](https://lolrmm.io/tools/quest-kace-agent-formerly-dell-kace/) supplied the RMM catalog lead. Product-specific endpoint and business facts are linked in the sections above; first-party and third-party provenance is marked in the structured inventory.
