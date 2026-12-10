---
title: VIPRE Endpoint Security Cloud
slug: vipre-endpoint-security-cloud
category: endpoint-security
summary: Cloud-managed VIPRE business endpoint protection agent with OS-dependent prevention and optional EDR.
vendor: VIPRE Security Group
website: https://www.vipreantivirus.com/products/endpoint-security/endpoint-solutions/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:17:00Z'
supported_os:
- name: Windows
  scope: VIPRE Cloud business agent; EDR depends on subscription.
  source: https://vipre.helpjuice.com/endpoint-cloud-restart-agent?kb_language=en_US
  source_party: first-party
- name: macOS
  scope: VIPRE Cloud Mac service and policy client.
  source: https://vipre.helpjuice.com/endpoint-cloud-restart-agent?kb_language=en_US
  source_party: first-party
- name: Linux
  scope: VIPRE Cloud Agent 12.0.99 introduced in March 2026.
  source: https://vipre.helpjuice.com/cloud-agent-release-notes/cloud-agent-linux-release-notes-20260309
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: SBAMSvc.exe
    role: VIPRE Business Agent Windows service binary.
    source: https://vipre.helpjuice.com/edr-endpoint-cloud-release-notes-20240807
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\VIPRE Business Agent\
    role: Observed 13.2 business agent directory; verify package architecture.
    source: https://www.advanceduninstaller.com/VIPRE-Business-Agent-Installer-2c8893e2d40469d507f447df8c1a1194-application.htm
    source_party: third-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: BDLDaemon
      role: Mac Cloud Agent protection component; shared Bitdefender-engine name, not unique to VIPRE or its Cloud edition.
      source: https://vipre.helpjuice.com/cloud-agent-macOS/cloud-agent-macos-install
      source_party: first-party
      detect: false
    paths:
    - value: /Library/LaunchDaemons/com.vipre.macos.agent.plist
      role: Cloud Mac agent launchd registration, not process image.
      source: https://vipre.helpjuice.com/endpoint-cloud-restart-agent?kb_language=en_US
      source_party: first-party
      detect: false
  Linux:
    processes: []
    paths: []
recent_research:
- title: 'AV-Comparatives EPR Product Validation: VIPRE Endpoint Detection & Response 13.4'
  url: https://www.av-comparatives.org/wp-content/uploads/2026/09/EPR_VIPRE_2026.pdf#page=3
  published_utc: '2026-09-09'
  scope_note: Independent EDR test of this Cloud Agent product line; ESC-only licenses may lack tested response
    functions.
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=VIPRE%20Endpoint%20Security%20Cloud
  scope_note: No current ESC Cloud Agent CPE was verified. Consumer VIPRE and server-edition CPEs must not be mapped
    here.
cve_snapshot:
  checked_utc: '2026-12-10T16:11:23Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# VIPRE Endpoint Security Cloud

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=VIPRE%20Endpoint%20Security%20Cloud). No current ESC Cloud Agent CPE was verified. Consumer VIPRE and server-edition CPEs must not be mapped here.


## Application brief

VIPRE Endpoint Security Cloud (ESC) is the centrally managed business prevention client. VIPRE EDR adds forensic telemetry under a separate subscription but uses the Cloud Agent lineage. The [March 2026 Linux release](https://vipre.helpjuice.com/cloud-agent-release-notes/cloud-agent-linux-release-notes-20260309) introduced active protection and optional EDR for supported Linux builds; older third-party reviews predate that release.

## Endpoint footprint

Windows [vendor help](https://vipre.helpjuice.com/endpoint-cloud-restart-agent?kb_language=en_US) identifies `sbamsvc` as the Cloud agent service and a vendor release note names `SBAMSvc.exe`; the product-scoped business installer inventory locates it under `C:\Program Files\VIPRE Business Agent\`. On macOS the vendor identifies the `vipre` service and `com.vipre.macos.agent.plist`. Its [January 2026 Cloud Mac installation guide](https://vipre.helpjuice.com/cloud-agent-macOS/cloud-agent-macos-install) also names `BDLDaemon`, but this is a shared engine component documented by Bitdefender products and cannot distinguish VIPRE Cloud enrollment. Linux [installation guidance](https://vipre.helpjuice.com/cloud-agent-linux/cloud-agent-linux-install) confirms systemd service `vipre` without an exact binary path. Mac/Linux entries remain context, not process hunts. Reviewed 2026-12-10T16:17:00Z UTC.

## Operating system support

Windows: VIPRE Cloud business agent; EDR depends on subscription.; macOS: VIPRE Cloud Mac service and policy client.; Linux: VIPRE Cloud Agent 12.0.99 introduced in March 2026.

## Network telemetry

The Cloud Agent reports to VIPRE cloud and definition services. Regional destinations vary by OS and product tier; [vendor network prerequisites](https://vipre.helpjuice.com/endpoint-cloud-system-administration/allow-vipre-content-update-servers) should be matched to the enrolled console. Generic VIPRE web DNS is not sufficient evidence.

## Signing certificates

No current Cloud Agent Windows leaf signer, Mac Team ID, or Linux package signing key was verified. Verify installed package signatures before trust decisions.

## Company and iconography

[VIPRE’s corporate timeline](https://www.vipreantivirus.com/about-vipre) traces Sunbelt Software to 1994, ThreatTrack Security to 2013, the VIPRE Security rename to 2017, and Ziff Davis ownership to 2021. This card’s publisher fact uses the 2013 ThreatTrack organization, not the age of the 2008 VIPRE brand. The U.S. brand uses a red shield and wordmark.

## Analyst notes

[VIPRE’s migration guide](https://vipre.helpjuice.com/endpoint-cloud-migration/endpoint-cloud-migrate) says its Home Mac edition is very similar to the Endpoint Cloud Mac agent, with features controlled by the Cloud administrator. The Mac launchd registration is context only and cannot distinguish the two editions; confirm the managed Cloud policy and enrollment. `SBAMSvc.exe` is a Windows business-agent lead, but licensed EDR capabilities require console verification. [AV-Comparatives tested VIPRE EDR 13.4](https://www.av-comparatives.org/wp-content/uploads/2026/09/EPR_VIPRE_2026.pdf#page=3) in 2026; do not generalize that EDR result to every ESC tier.

## TPRM intake considerations

**Potential risk.** The agent can quarantine files and upload telemetry or samples; optional response features increase remote-control impact.

**Questions and evidence to request.** Request exact subscription, package and agent builds per OS, Linux feature parity, tenant region, sample/telemetry retention, admin MFA/audit, exclusions, signing chain, and uninstall process.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:11:23Z. This is not a claim of zero vulnerabilities.


## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

- [AV-Comparatives EPR Product Validation: VIPRE Endpoint Detection & Response 13.4](https://www.av-comparatives.org/wp-content/uploads/2026/09/EPR_VIPRE_2026.pdf#page=3) — 2026-09-09 UTC. Independent EDR test of this Cloud Agent product line; ESC-only licenses may lack tested response functions.
