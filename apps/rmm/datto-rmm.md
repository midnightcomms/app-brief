---
title: Datto RMM
slug: datto-rmm
category: rmm
summary: Cloud remote monitoring and management platform with CentraStage Windows agent components.
vendor: Datto, a Kaseya company
website: https://www.datto.com/products/rmm/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:11:03Z'
supported_os:
  - name: Windows
    scope: "Datto RMM agent on Windows 10/11 and Windows Server 2016/2019/2022/2025; Home and IoT editions are excluded."
    source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AgentRequirements.htm
  - name: macOS
    scope: "Datto RMM agent on macOS 15, 26, and 27; Mono runtime is required."
    source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AgentRequirements.htm
  - name: Linux
    scope: "Datto RMM agent on listed Fedora, Debian, CentOS Stream, Ubuntu, and RHEL releases; Mono and distribution dependencies apply."
    source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AgentRequirements.htm
indicators:
  binaries:
    - value: CagService.exe
      role: Windows agent service
      source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm
    - value: AEMAgent.exe
      role: Windows agent component
      source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm
    - value: RMM.WebRemote.exe
      role: Optional Web Remote support component; version dependent
      detect: false
      source: https://rmm.datto.com/help/en/Content/0HOME/ReleaseNotes/2026/ReleaseNotesDattoRMMv15.1.4.htm
  paths:
    - value: C:\Program Files (x86)\CentraStage\
      role: Service install directory
      source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm
    - value: C:\ProgramData\CentraStage\AEMAgent\
      role: Agent data and component directory
      source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm
  domains:
    - value: '*.centrastage.net'
      role: Regional RMM service domain
      source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm
    - value: '*.rmm.datto.com'
      role: RMM service domain
      source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: AEMAgent
      role: macOS per-user menu-bar agent process documented by Datto
      source: https://rmm.datto.com/help/en/Content/5AGENT/Deployment/DeployAgent.htm
      source_party: first-party
    - value: RMM.WebRemote
      role: Optional macOS Web Remote component; context only because it runs only when the module is present
      source: https://rmm.datto.com/help/en/Content/5AGENT/Deployment/DeployAgent.htm
      source_party: first-party
      detect: false
    paths:
    - value: /usr/local/share/CentraStage/AEMAgent
      role: Documented location of the macOS AEMAgent session component; directory or executable boundary not established
      source: https://rmm.datto.com/help/en/Content/5AGENT/Deployment/DeployAgent.htm
      source_party: first-party
      detect: false
    - value: /Applications/RMM Agent.app
      role: Application bundle after the Datto RMM 15.2.0 agent rollout; not an executable path
      source: https://rmm.datto.com/help/en/Content/0HOME/ReleaseNotes/2026/ReleaseNotesDattoRMMv15.2.0.htm
      source_party: first-party
      detect: false
    - value: /Applications/AEM Agent.app
      role: Application bundle before the Datto RMM 15.2.0 agent rollout; not an executable path
      source: https://rmm.datto.com/help/en/Content/0HOME/ReleaseNotes/2026/ReleaseNotesDattoRMMv15.2.0.htm
      source_party: first-party
      detect: false
recent_research:
- title: Fake Adobe Update Emails Are Handing Threat Actors Remote Control of Victims’ Computers
  url: https://cofense.com/blog/fake-adobe-update-emails-are-handing-threat-actors-remote-control-of-victims-computers
  published_utc: '2026-12-02'
  scope_note: Cofense lists Datto RMM in 8% of its observed software-update lure campaigns; this is attacker abuse of a legitimate
    tool.
---

# Datto RMM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Datto+RMM). No exact NVD CPE for the Datto RMM endpoint agent was established from the reviewed product searches.

## Application brief

Datto RMM uses an installed agent and cloud console to collect endpoint health and inventory, deploy patches and policies, schedule jobs and scripts, and support remote takeover. The [agent documentation](https://rmm.datto.com/help/en/Content/5AGENT/AGENTANDAGENTBROWSER.htm?Highlight=Agent+Browser) distinguishes the background agent from the Agent Browser used for interactive support. A technician with job or remote-control rights can change endpoint state; review those permissions separately. The original CentraStage name remains visible in Windows components.

## Endpoint footprint

[Datto's agent deployment guide](https://rmm.datto.com/help/en/Content/5AGENT/Deployment/DeployAgent.htm) names the macOS `AEMAgent` menu-bar process at `/usr/local/share/CentraStage/AEMAgent` and an optional versioned `RMM.WebRemote` component. The guide also names a `CagService` service, which is not treated here as a verified process filename. [Datto RMM 15.2.0 release notes](https://rmm.datto.com/help/en/Content/0HOME/ReleaseNotes/2026/ReleaseNotesDattoRMMv15.2.0.htm) resolve the two documented bundle names: `/Applications/AEM Agent.app` precedes rollout and `/Applications/RMM Agent.app` follows the agent update. Both bundles remain context only because the release notes do not identify the executable within them. Check the installed agent version and actual process path before attribution.

The [Datto allowlist requirements](https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm) identify `CagService.exe` under `C:\Program Files (x86)\CentraStage\` and `AEMAgent.exe` under `C:\ProgramData\CentraStage\AEMAgent\`. A [2026 release note](https://rmm.datto.com/help/en/Content/0HOME/ReleaseNotes/2026/ReleaseNotesDattoRMMv15.1.4.htm) also names the optional, versioned `RMM.WebRemote.exe`. It is listed for analyst context and excluded from the generated presence query because it is tied to a remote-support component. Versioned components and tenant installations may add more files.

## Network telemetry

The same [official requirements](https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm) list `*.centrastage.net` and `*.rmm.datto.com` as service domains. Service endpoints vary by platform and geography, so a DNS match alone does not identify an enrolled agent. The KQL network hunt scopes matches to documented agent process names; the DNS Sigma rule lacks that process context and needs correlation.

## Signing certificates

No durable signer subject or certificate serial is pinned in this profile. The signing KQL retrieves Defender's observed certificate data for matched process hashes. Validate the value and certificate chain before turning it into a fixed allowlist.

## Company and iconography

Datto's [product page](https://www.datto.com/products/rmm/) provides the current Datto RMM branding and iconography. [Kaseya completed its acquisition in 2022](https://www.datto.com/news/press-releases/kaseya-closes-acquisition-of-datto-with-promise-to-boost-innovation-and-lower-prices/); Datto remains a brand within that company. This page describes the mark and links to its owner instead of copying a logo into the repository.

## Analyst notes

Compare the service installation, process tree, signer, tenant, and remote support activity with authorized administration records. A CentraStage path can persist through product rebranding.

## TPRM intake considerations

**Potential risk.** Datto RMM can execute jobs and scripts, deploy policies and patches, and initiate remote support across enrolled devices. A compromised account or broadly scoped policy could affect many endpoints. This is a capability-based intake scenario, not an allegation about the vendor.

**Questions and evidence to request.**

- Identify the contracting entity, tenant, MSP and subcontractor access, enrollment method, device groups, and exact modules licensed. Document who may create, approve, and run scripts, jobs, patches, and remote sessions.
- Review enforced MFA, SSO, role and security levels, IP restrictions, agent policies, and the activity log against [Datto's security guidance](https://rmm.datto.com/help/en/Content/1INTRODUCTION/Infrastructure/SecurityBestPractices.htm?cshid=5125). Ask for tenant-specific configuration evidence and a log export or SIEM integration test.
- Define collected inventory, script output, support session content, personal data, geographic hosting, retention, DPA, subprocessors, and deletion terms. Request current audit reports and scope, penetration test summary, incident notification terms, and continuity objectives from the contracting entity.
- Set offboarding criteria: revoke technicians and integrations, cancel jobs and remote-control rights, remove agents, export required records, and confirm data deletion.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [Fake Adobe Update Emails Are Handing Threat Actors Remote Control of Victims’ Computers](https://cofense.com/blog/fake-adobe-update-emails-are-handing-threat-actors-remote-control-of-victims-computers) — 2026-12-02 UTC. Cofense lists Datto RMM in 8% of its observed software-update lure campaigns; this is attacker abuse of a legitimate tool.
