---
title: Kaseya VSA 9
slug: kaseya-vsa
category: rmm
summary: Established VSA agent family for monitoring, scripting, patching, and Live Connect.
vendor: Kaseya
website: https://www.kaseya.com/products/vsa/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:27:45Z'
supported_os:
- name: Windows
  scope: Windows VSA 9 agent evidence in this profile; VSA 10 has a separate support matrix and agent lifecycle.
  source: https://helpdesk.kaseya.com/hc/en-gb/articles/229009708-Live-Connect-Log-File-Locations
  source_party: first-party
- name: macOS
  scope: VSA 9 Agent Minimum Requirements list macOS 13 Ventura, 14 Sonoma, and 15 Sequoia; newer versions are not established by this source and VSA 10 is a separate product generation.
  source: https://help.vsa9.kaseya.com/help/Content/VSA/reqs/home.htm
  source_party: first-party
indicators:
  binaries:
  - value: agentmon.exe
    role: VSA 9 Windows agent component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: KaUpdHlp.exe
    role: VSA 9 Windows agent component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: KaUsrTsk.exe
    role: VSA 9 Windows agent component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\Kaseya\
    role: VSA agent installation tree
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: C:\ProgramData\Kaseya\
    role: VSA data and logs
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: AgentMon
      role: Historical Kaseya Mac agent process observed in a 2018 diagnostic report; VSA 9 package version unverified
      source: https://learn.microsoft.com/en-us/answers/questions/4534931/slow-outlook-for-mac-2016
      source_party: third-party
      detect: false
    paths:
    - value: /Library/Kaseya/AgentMon
      role: Historical Kaseya Mac agent executable observed in 2018; VSA 9 package version unverified
      source: https://learn.microsoft.com/en-us/answers/questions/4534931/slow-outlook-for-mac-2016
      source_party: third-party
      detect: false
    - value: /Library/Kaseya/kworking
      role: VSA 9 Standard Solution Package Mac agent working directory, not an executable; context only
      source: https://help.vsa9.kaseya.com/help/Content/Modules/standard-solution-package/11576.htm
      source_party: first-party
      detect: false
recent_research: []
---

# Kaseya VSA 9

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:kaseya:vsa:*:*:*:*:*:*:*:*`, `cpe:2.3:a:kaseya:vsa_agent:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kaseya+VSA+9). The VSA and VSA Agent families cover the VSA platform and endpoint agent; verify CVE affected versions against the VSA 9 scope of this brief.

## Application brief

The [VSA 9 Agent Minimum Requirements](https://help.vsa9.kaseya.com/help/Content/VSA/reqs/home.htm) explicitly list macOS 13 through 15 for the VSA 9 agent. Check the current vendor matrix for later macOS versions; VSA 10 has a separate agent lifecycle.

Kaseya VSA is a remote monitoring and management platform with endpoint agents, patching, automation, and Live Connect remote administration. This brief scopes its Windows indicators to the VSA 9 era; VSA 10 documentation and binaries should not be folded into the same detection without validation. [Product information](https://www.kaseya.com/products/vsa/).

## Endpoint footprint

The [VSA 9 Standard Solution Package](https://help.vsa9.kaseya.com/help/Content/Modules/standard-solution-package/11576.htm) sets the Mac agent working directory to `/Library/Kaseya/kworking` (source party: first-party; scope: a policy-configured working directory, not the executable; reviewed 2026-12-06T21:27:45Z). A [2018 Mac diagnostic report](https://learn.microsoft.com/en-us/answers/questions/4534931/slow-outlook-for-mac-2016) observes process `AgentMon`, executable `/Library/Kaseya/AgentMon`, and its launchd definition `/Library/LaunchDaemons/com.kaseya.agentmon.plist` (source party: third-party; scope: historical Kaseya Mac agent, precise VSA 9 package version unverified; reviewed 2026-12-06T21:27:45Z). These entries are context only and do not generate Mac detections until a current VSA 9 package or managed endpoint corroborates them. The Windows filenames below must not be projected onto macOS or combined with VSA 10 observations.

LOLRMM identifies agentmon.exe, KaUpdHlp.exe, KaUsrTsk.exe, and Kaseya folders. ProgramData is context for logs and data, not a confirmed executable location. Tenant deployment can change directory layouts.

## Network telemetry

VSA agents contact the customer-specific VSA server, which may be self-hosted or managed. The generated hunt returns process-attributed destinations and does not use kaseya.com as an agent IOC.

## Signing certificates

No complete VSA 9 agent certificate was established. Inspect observed agent hashes with the signing KQL and correlate issuer and signer with the tenant installation package.

## Company and iconography

Kaseya states it was founded in 2000 and is based in Miami. Its VSA product page is the current branding source. [Company evidence](https://www.kaseya.com/company/). This catalog links to vendor imagery instead of copying its logo.

## Analyst notes

The generated KQL, Sigma, and LogScale files are application-presence leads. Compare process name with full image path, observed file signature, tenant enrollment, installer lineage, and an authorized support ticket. Names can be imitated, and a signed vendor installer can enroll a device into an attacker-controlled tenant.

## TPRM intake considerations

**Potential risk.** VSA server or technician compromise can propagate scripts, patches, and remote-control commands to managed estates. Intake needs server exposure, patch cadence, backup, and client-separation evidence. This is a capability-based scenario, not an allegation about the vendor.

**Questions and evidence to request.**

- Confirm the contracting entity, hosting model, management tenant, MSP and subcontractor access, supported endpoint groups, and any bundled remote-control products.
- Require MFA or SSO, scoped technician roles, script approval, remote-session controls, audit-log retention and export. Request screenshots or configuration exports from the proposed tenant.
- Map collected inventory, command output, credentials, file-transfer content, and personal data; obtain the DPA, region, retention, subprocessors, and incident-notification terms.
- Ask for current independent assurance evidence with service scope and exceptions, a penetration-test summary, resilience objectives, and evidence of vulnerability remediation.
- Define offboarding: revoke administrators and API tokens, disable remote sessions, remove agents and add-ons, export required logs, and confirm tenant-data deletion.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
