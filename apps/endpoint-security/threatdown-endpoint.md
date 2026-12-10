---
title: ThreatDown Endpoint
slug: threatdown-endpoint
category: endpoint-security
summary: Cloud-managed endpoint protection and detection product from Malwarebytes.
vendor: Malwarebytes
website: https://www.threatdown.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:20:46Z'
supported_os:
- name: Windows
  scope: Endpoint agent; feature and version support follow the linked vendor requirements.
  source: https://support.threatdown.com/hc/en-us/articles/4686971340819-System-requirements-for-OneView
- name: macOS
  scope: Endpoint Agent for Nebula or OneView; protection, EDR, DNS filtering, and plugin processes depend on enabled
    policy features.
  source: https://support.threatdown.com/hc/en-us/articles/4686971340819-System-requirements-for-OneView
  source_party: first-party
- name: Linux
  scope: Current Endpoint Agent Linux daemon and optional EDR plugin; enabled components depend on policy.
  source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
  source_party: first-party
indicators:
  binaries:
  - value: MBCloudEA.exe
    role: Windows application process
    source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
  - value: MBAMService.exe
    role: Shared Malwarebytes protection service; it also appears in consumer Malwarebytes builds and is context
      only for this managed product.
    source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
    source_party: first-party
    detect: false
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: EndpointAgentDaemon
      role: Native Endpoint Agent daemon and cloud communication component on Mac
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
    - value: RTProtectionDaemon
      role: NCEP real-time protection daemon; feature-dependent component
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
    - value: SettingsDaemon
      role: NCEP settings daemon; generic name, so path context is required
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
    - value: UserAgent
      role: Endpoint Agent user-level component; generic name, so path context is required
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
    - value: FrontendAgent
      role: NCEP user-level component; generic name, so path context is required
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Application Support/Malwarebytes/Malwarebytes Endpoint Agent
      role: Endpoint Agent application and plugin directory; context only
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
    - value: /Library/Application Support/Malwarebytes/NCEP
      role: Endpoint Protection SDK directory; context only and shared across enabled protection features
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
    - value: /Library/Application Support/Malwarebytes/Malwarebytes Endpoint Agent/Plugins
      role: Policy-dependent Endpoint Agent plugin directory; context only
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
    - value: /Library/Application Support/Malwarebytes/Malwarebytes Endpoint Agent/EndpointAgentDaemon.app/Contents/MacOS/EndpointAgentDaemon
      role: Mac Endpoint Agent daemon image documented by ThreatDown
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
    - value: /Library/Application Support/Malwarebytes/NCEP/Engine.bundle/Contents/PlugIns/RTProtectionDaemon.app/Contents/MacOS/RTProtectionDaemon
      role: Mac real-time protection image when the NCEP component is enabled
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
    - value: /Library/Application Support/Malwarebytes/NCEP/Engine.bundle/Contents/PlugIns/SettingsDaemon.app/Contents/MacOS/SettingsDaemon
      role: Mac NCEP settings image when protection is enabled
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
    - value: /Library/Application Support/Malwarebytes/Malwarebytes Endpoint Agent/UserAgent.app/Contents/MacOS/UserAgent
      role: Mac Endpoint Agent user-level image
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
    - value: /Library/Application Support/Malwarebytes/NCEP/Engine.bundle/Contents/PlugIns/FrontendAgent.app/Contents/MacOS/FrontendAgent
      role: Mac NCEP user-level image when protection is enabled
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
    - value: /Library/Application Support/Malwarebytes/Malwarebytes Endpoint Agent/PlugIns/epa.mac.plugin.assetmanager.plugin/Contents/MacOS/epa.mac.plugin.assetmanager
      role: Optional asset-management plugin executable; context only
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
    - value: /Library/Application Support/Malwarebytes/Malwarebytes Endpoint Agent/PlugIns/epa.mac.plugin.epp.plugin/Contents/MacOS/epa.mac.plugin.epp
      role: Optional Endpoint Protection plugin executable; context only
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
    - value: /Library/Application Support/Malwarebytes/Malwarebytes Endpoint Agent/PlugIns/epa.mac.plugin.edr.plugin/Contents/MacOS/epa.mac.plugin.edr
      role: Optional EDR plugin executable; context only
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: mbdaemon
      role: Core Linux Endpoint Agent daemon and Nebula communication
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
    - value: mblinux
      role: Linux administrative CLI, on demand
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
    - value: epa.linux.plugin.edr
      role: Optional Linux EDR plugin
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
    paths:
    - value: /usr/bin/mbdaemon
      role: Core Linux Endpoint Agent daemon
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
    - value: /usr/bin/mblinux
      role: Linux administrative CLI, on demand
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
    - value: /usr/share/mblinux/plugins/epa.linux.plugin.edr/epa.linux.plugin.edr
      role: Optional Linux EDR plugin executable
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
    - value: /etc/mblinux
      role: Linux configuration directory, contextual
      source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
      source_party: first-party
      detect: false
recent_research: []
---

# ThreatDown Endpoint

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:malwarebytes:endpoint_detection_and_response:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Malwarebytes+Endpoint). The legacy Malwarebytes EDR CPE identifies a Linux component of the ThreatDown endpoint suite; this mapping does not cover every plan or operating system.

## Application brief

[ThreatDown Endpoint](https://www.threatdown.com/) is cloud-managed endpoint protection and detection product from Malwarebytes. Its agent and protection service collect endpoint state and enforce prevention settings. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked [technical source](https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components) identifies `MBCloudEA.exe` as the Windows managed endpoint agent. It also lists `MBAMService.exe`, but that service is shared with [consumer Malwarebytes](https://help.malwarebytes.com/hc/en-us/articles/31589222734875-Allow-Malwarebytes-through-your-firewall), so it remains context only and is excluded from ThreatDown presence detections. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath`, enrollment, and signer before attribution. The generated searches are presence leads; a filename can be copied or renamed.

For macOS, ThreatDown's [current component inventory](https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components) names the `EndpointAgentDaemon` process and its full image path under `/Library/Application Support/Malwarebytes/Malwarebytes Endpoint Agent/`. The same document lists `RTProtectionDaemon`, `SettingsDaemon`, `UserAgent`, `FrontendAgent`, their exact image paths, and optional plugin executables. The NCEP processes and plugin paths depend on the assigned protection policy; generic process names such as `UserAgent` are not standalone detection terms. System-extension locations contain a system-derived ID and are not represented here as fixed paths.

The same [component inventory](https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components) identifies Linux `mbdaemon` at `/usr/bin/mbdaemon` as the core Endpoint Agent and `mblinux` at `/usr/bin/mblinux` as an on-demand CLI. It also lists `/usr/share/mblinux/plugins/epa.linux.plugin.edr/epa.linux.plugin.edr` when the EDR plugin is enabled. The process and exact daemon path are active Linux presence clues; the CLI and optional plugin are context only.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Malwarebytes** brand. The [official product site](https://www.threatdown.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Policy authority, remediation actions, and endpoint telemetry transfer need vendor intake review. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Endpoint inventory, detections, quarantine metadata, and user or device identifiers. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
