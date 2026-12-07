---
title: baramundi Management Suite
slug: baramundi-management-suite
summary: Unified endpoint management suite with a Windows Management Agent, macOS agent and Linux agent or SSH modes.
vendor: baramundi software GmbH
website: https://www.baramundi.com/en/products/baramundi-management-suite
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:44:13Z'
supported_os:
- name: Windows
  scope: Resident Management Agent for inventory, deployment, patching and remote administration; Windows 10/11
    and selected Windows Server versions are supported in 2026 R2.
  source: https://cms.baramundi.com/fileadmin/Produkt/01_Management_Suite/System_Requirements/baramundi_System_Requirements_2026_R2.pdf#page=2
  source_party: first-party
- name: macOS
  scope: Separate baramundi Agent for supported macOS versions; exact runtime process and install path remain unverified.
  source: https://cms.baramundi.com/fileadmin/Produkt/01_Management_Suite/System_Requirements/baramundi_System_Requirements_2026_R2.pdf#page=6
  source_party: first-party
- name: Linux
  scope: Linux devices can be managed using a native agent on supported distributions or agentless SSH mode on others.
  source: https://www.baramundi.com/en-gb/products/linux-devices/
  source_party: first-party
indicators:
  binaries:
  - value: bma.exe
    role: Windows baramundi Management Agent service image.
    source: https://lolrmm.io/tools/baramundi-management-suite/
    source_party: third-party
  - value: SoftwareInventoryAgent.exe
    role: Additional Windows Agent component observed in a version 24.2 inventory; verify package version before
      use.
    source: https://www.advanceduninstaller.com/baramundi-Management-Agent-ec2b584aa5aeef06aac4c28a4b5d6259-application.htm
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\baramundi\BMA\
    role: Observed Windows Management Agent directory for version 24.2.
    source: https://www.advanceduninstaller.com/baramundi-Management-Agent-ec2b584aa5aeef06aac4c28a4b5d6259-application.htm
    source_party: third-party
  - value: C:\Program Files\bsag\bma\bma.exe
    role: Historical baramundi Agent path in LOLRMM and an archived signed sample.
    source: https://lolrmm.io/tools/baramundi-management-suite/
    source_party: third-party
  - value: C:\Program Files (x86)\bsag\bma\
    role: Historical 32-bit baramundi Agent tree.
    source: https://lolrmm.io/tools/baramundi-management-suite/
    source_party: third-party
  domains:
  - value: agent.bms-downloads.de
    role: 2026 R2 optional CDN for approved agent setup updates over HTTPS; update traffic does not prove management
      sessions.
    source: https://cms.baramundi.com/fileadmin/Produkt/01_Management_Suite/Release_Notes/ReleaseNotes_2026R2.pdf#page=11
    source_party: first-party
    detect: false
  - value: baramundi.com
    role: Public company and product website; not an agent-only destination.
    source: https://www.baramundi.com/en/facts
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
platform_indicators:
  macOS:
    processes: []
    paths: []
  Linux:
    processes: []
    paths: []
windows_process_path_guard: true
---

# baramundi Management Suite

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=baramundi). NVD has historical baramundi Management Suite CPE versions through 2022 R2, but no exact current 2026 product mapping was established; a reliable six-month count for the current suite cannot be inferred.

## Application brief

baramundi Management Suite is a unified endpoint management system for discovery, inventory, software and OS deployment, patching, configuration, vulnerability management and remote operations. Its Windows Management Agent, bMA, runs as a service on enrolled devices and communicates with a customer-configured bServer. A separate Mac Agent and Linux agent exist; Linux can alternatively be managed through SSH with no resident baramundi process. The 2026 R2 release notes describe an optional CDN path for approved Windows agent updates.

## Operating system support

The vendor 2026 R2 requirements explicitly support Windows bMA and macOS Agent. Linux support depends on distribution and mode: some versions support the Linux agent, while others are SSH-only. The reviewed public documents did not expose exact current macOS/Linux agent executable paths, so this page does not invent them or emit those process detections.

## Endpoint footprint

LOLRMM and an archived signed sample place older bma.exe in the bsag/BMA tree, while a version 24.2 installer inventory places the newer agent under C:\Program Files (x86)\baramundi\BMA. The Windows service is identified as BARAAGNT by LOLRMM. SoftwareInventoryAgent.exe is a version-scoped component, not a universal management process. Check the installed package and service ImagePath because legacy and current paths differ.

The reviewed macOS material establishes management support but does not identify a stable resident Mac process or package path; no macOS process detection is generated. Linux SSH management likewise has no verified resident agent path in this profile.

## Network telemetry

Windows bMA connects to a customer-configured management server; its destination cannot be represented by a single vendor domain. The 2026 R2 optional update feature downloads approved setup files from agent.bms-downloads.de/production over TCP 443. That host is marked context-only because software update traffic alone is not evidence of an active management or remote-control session. For Linux SSH mode, source will be the management server rather than an endpoint agent.

## Signing certificates

LOLRMM and an older signed bma.exe sample show baramundi software AG, the publisher name used before the corporate conversion to GmbH. A current 2026 leaf certificate or stable current signer was not verified. Confirm the actual signature, timestamp and build version before trusting a present agent.

## Company and iconography

baramundi began in Augsburg, Germany, in 2000 and is now baramundi software GmbH. The vendor states that WITTENSTEIN SE is its parent and that the 2026 organization has about 300 staff. Its lowercase baramundi wordmark and circular emblem appear on first-party product pages. The parent, legal publisher and U.S. subsidiary should be separated in vendor records.

## Analyst notes

A bMA process with a matching installation directory is a lead for enrolled endpoint management, but the suite can execute scripts and distribute software, so task history and operator identity matter. Compare the Windows service, configured bServer, approved tenant, agent version, recent jobs and remote-control events. Linux SSH-only management may leave no resident agent artifact.

## TPRM intake considerations

Ask for management-server placement, gateway/DMZ architecture, operator MFA and role separation, script and software deployment approvals, remote-session consent and recording, endpoint service privileges, database backup and audit-log retention, update approval and code signing, CDN use, data residency and subcontractors. Require inventory of Mac and Linux agent versions plus the SSH-only estate, and a plan to revoke agents, credentials and server certificates on exit.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or threat-intelligence story published in the past six months was verified. The 2026 R2 release notes are product change evidence rather than an intrusion report.

## Sources and credits

LOLRMM is the lead catalog source for this profile. Endpoint, publisher and security claims are scoped to the linked evidence below.

- [LOLRMM baramundi Management Suite record](https://lolrmm.io/tools/baramundi-management-suite/) (Third Party)
- [baramundi Management Suite product](https://www.baramundi.com/en/products/baramundi-management-suite) (First Party)
- [baramundi 2026 R2 Windows, Mac and Linux requirements](https://cms.baramundi.com/fileadmin/Produkt/01_Management_Suite/System_Requirements/baramundi_System_Requirements_2026_R2.pdf#page=2) (First Party)
- [baramundi Linux agent and SSH management](https://www.baramundi.com/en-gb/products/linux-devices/) (First Party)
- [baramundi 2026 R2 agent and CDN release notes](https://cms.baramundi.com/fileadmin/Produkt/01_Management_Suite/Release_Notes/ReleaseNotes_2026R2.pdf#page=11) (First Party)
- [baramundi corporate history](https://www.baramundi.com/en/company/history/) (First Party)
- [baramundi company facts](https://www.baramundi.com/en/facts) (First Party)
- [Observed version 24.2 Windows Agent location](https://www.advanceduninstaller.com/baramundi-Management-Agent-ec2b584aa5aeef06aac4c28a4b5d6259-application.htm) (Third Party)
- [Historical signed bma.exe sample](https://www.herdprotect.com/bma.exe-fcf742c1a764b713f94e0e377e4e4089c1274dfc.aspx) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third Party)
