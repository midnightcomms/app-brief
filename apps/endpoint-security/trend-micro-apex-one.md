---
title: Trend Micro Apex One Security Agent
slug: trend-micro-apex-one
category: endpoint-security
summary: Enterprise malware prevention and endpoint controls delivered by Windows and macOS Apex One security agents.
vendor: Trend Micro, Incorporated
website: https://www.trendmicro.com/en_us/business/products/user-protection/sps/endpoint.html
updated: '2026-12-10'
updated_utc: '2026-12-10T16:05:28Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Apex One 2019 on-premises and Apex One as a Service Security Agent; feature modules and paths vary with
    version and server-selected installation folder.
  source: https://docs.trendmicro.com/en-us/documentation/article/apex-one-service-pack-1-2025-install-guide-installation-and-upg
  source_party: first-party
- name: macOS
  scope: Apex One (Mac) Security Agent is a separate Mac package in the Apex One family; module names and approval
    requirements vary with macOS and agent release.
  source: https://docs.trendmicro.com/en-us/documentation/article/apex-one-%28mac%29-patch-19-server-online-help-agent-post-install
  source_party: first-party
indicators:
  binaries:
  - value: TmListen.exe
    role: Windows agent listener that receives management commands and notifications
    source: https://docs.trendmicro.com/en-US/documentation/article/trend-micro-apex-one-service-pack-1-online-help-trend-client-program_017
    source_party: first-party
  - value: NTRtScan.exe
    role: Windows agent real-time, scheduled, and manual scanning service
    source: https://docs.trendmicro.com/en-US/documentation/article/trend-micro-apex-one-service-pack-1-online-help-trend-client-program_017
    source_party: first-party
  - value: TmPfw.exe
    role: Optional Windows agent firewall and network scanning component
    source: https://docs.trendmicro.com/en-US/documentation/article/trend-micro-apex-one-service-pack-1-online-help-trend-client-program_017
    source_party: first-party
    detect: false
  - value: TMBMSRV.exe
    role: Behavior-monitoring component in the separate Trend Micro BM directory; component may also occur in related
      Trend Micro products
    source: https://docs.trendmicro.com/en-US/documentation/article/trend-micro-apex-one-service-pack-1-online-help-trend-client-program_017
    source_party: first-party
    detect: false
  - value: TmCCSF.exe
    role: Common Client Solution Framework module under the agent CCSF child directory
    source: https://docs.trendmicro.com/en-US/documentation/article/trend-micro-apex-one-service-pack-1-online-help-trend-client-program_017
    source_party: first-party
    detect: false
  - value: TmWSCSvc.exe
    role: Windows Security Center status reporting module
    source: https://docs.trendmicro.com/en-US/documentation/article/trend-micro-apex-one-service-pack-1-online-help-trend-client-program_017
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Trend Micro\Security Agent\
    role: Publisher-documented default 64-bit Windows Security Agent installation directory; installer can choose
      another path
    source: https://docs.trendmicro.com/en-us/documentation/article/apex-one-service-pack-1-2025-install-guide-installation-and-upg
    source_party: first-party
  - value: C:\Program Files (x86)\Trend Micro\Security Agent\
    role: Publisher-documented alternate default Windows Security Agent installation directory; installer can choose
      another path
    source: https://docs.trendmicro.com/en-us/documentation/article/apex-one-service-pack-1-2025-install-guide-installation-and-upg
    source_party: first-party
  - value: C:\Program Files (x86)\Trend Micro\BM\
    role: TMBMSRV component directory; shared-component context only
    source: https://docs.trendmicro.com/en-US/documentation/article/trend-micro-apex-one-service-pack-1-online-help-trend-client-program_017
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: iCoreService
      role: Mac service and extension loader documented for Apex One (Mac), but shared with other Trend Micro Mac
        agents; context only
      source: https://docs.trendmicro.com/en-us/documentation/article/apex-one-%28mac%29-patch-15-server-online-help-installing-on-a-sing_001
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/TrendMicroSecurity.app/Contents/Resources/iCoreService.app
      role: Trend Micro Mac iCore service bundle listed for Apex One (Mac) and other TrendAI agents; shared-component
        context only
      source: https://success.trendmicro.com/en-us/solution/ka-0011072
      source_party: first-party
      detect: false
    - value: /Applications/TrendMicroSecurity.app/Contents/Resources/iCoreService.app/Contents/Library/SystemExtensions/com.trendmicro.icore.es.systemextension
      role: System extension bundle; verify approval and the Apex One (Mac) package identity
      source: https://success.trendmicro.com/en-us/solution/ka-0011072
      source_party: first-party
      detect: false
    - value: /Library/Application Support/TrendMicro/TmccMac
      role: Publisher-documented protected Mac agent directory; corroborate package receipt before product attribution
      source: https://docs.trendmicro.com/en-us/documentation/article/apex-central-patch-9-widget-and-policy-guide-protect-security-age
      source_party: first-party
      detect: false
    - value: /Library/LaunchDaemons/com.trendmicro.tmsm.launcher.plist
      role: Mac launch daemon listed in Apex One self-protection inventory; context only
      source: https://docs.trendmicro.com/en-us/documentation/article/apex-central-patch-9-widget-and-policy-guide-protect-security-age
      source_party: first-party
      detect: false
recent_research:
- title: 'SECURITY BULLETIN: Apex One and Apex One as a Service - November 2026'
  url: https://success.trendmicro.com/en-US/solution/KA-0024778
  published_utc: '2026-11-13'
  scope_note: Publisher bulletin identifies 18 Windows Security Agent CVEs and fixed on-premises and SaaS agent
    builds; two separate PHP server CVEs are excluded from this endpoint brief.
- title: TrendAI Apex One Security Agent Cache Mechanism Time-Of-Check Time-Of-Use Local Privilege Escalation Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-653/
  published_utc: '2026-09-10'
  scope_note: ZDI describes a local privilege-escalation flaw in the agent cache signature-verification path; assess
    affected versions through the linked publisher update.
- title: Trend Micro Apex One as a Service August 2026 Readme
  url: https://files.trendmicro.com/documentation/readme/ApexSaaS/ApexOne_SaaS_202608_Readme.html
  published_utc: '2026-08-18'
  scope_note: Publisher documents a 7-Zip library fix in the Windows agent; the library CVE was published before
    this brief's six-month CVE window.
---

# Trend Micro Apex One Security Agent

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:trendmicro:apex_one:*:*:*:*:on-premises:windows:*:*`, `cpe:2.3:a:trendmicro:apex_one:*:*:*:*:saas:windows:*:*`, `cpe:2.3:a:trendmicro:apex_one:*:*:*:*:saas:macos:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trend%20Micro%20Apex%20One). NVD names Windows on-premises and SaaS Apex One plus macOS SaaS CPEs, but these broad suite identifiers do not separate the management server from the endpoint Security Agent. The CVEs below come from Trend Micro's November 2026 bulletin and explicitly concern the Windows agent. The bulletin's two PHP CVEs affect the on-premises server and are excluded.

## Application brief

[Apex One](https://www.trendmicro.com/en_us/business/products/user-protection/sps/endpoint.html) is Trend Micro's enterprise endpoint protection family. Its Windows Security Agent receives policy from an on-premises Apex One server or the SaaS control plane, scans files, and can run firewall, behavior monitoring, web reputation, and data protection modules according to the licensed features and policy. [Trend Micro's service inventory](https://docs.trendmicro.com/en-US/documentation/article/trend-micro-apex-one-service-pack-1-online-help-trend-client-program_017) distinguishes the listener, real-time scanner, and optional components. [Apex One (Mac)](https://docs.trendmicro.com/en-us/documentation/article/apex-one-%28mac%29-patch-19-server-online-help-agent-post-install) is a separate Mac Security Agent in the same product family. The management server, Apex Central, Vision One basecamp, and other Trend Micro agents are distinct installation identities.

## Operating system support

- **Windows:** Apex One 2019 on-premises and SaaS Security Agent. Verify installed build, management model, and enabled modules; the default program directory can be overridden during setup.
- **macOS:** Apex One (Mac) Security Agent. The [current setup guide](https://docs.trendmicro.com/en-us/documentation/article/apex-one-%28mac%29-patch-19-server-online-help-agent-post-install) requires approval of iCore extensions and Full Disk Access on applicable releases. This is not a Windows binary port.
- **Linux:** No Apex One Security Agent Linux edition was established in the reviewed product documentation. Trend Micro offers other Linux workload agents; their presence does not identify Apex One.

## Endpoint footprint

On Windows, [Trend Micro identifies](https://docs.trendmicro.com/en-US/documentation/article/trend-micro-apex-one-service-pack-1-online-help-trend-client-program_017) `TmListen.exe` as the agent command listener and `NTRtScan.exe` as its scanning service. The same table lists optional `TmPfw.exe`, `TMBMSRV.exe`, `TmCCSF.exe`, and `TmWSCSvc.exe`; absence of one optional module is not absence of the agent. The [installation checklist](https://docs.trendmicro.com/en-us/documentation/article/apex-one-service-pack-1-2025-install-guide-installation-and-upg) gives `C:\Program Files\Trend Micro\Security Agent\` or `C:\Program Files (x86)\Trend Micro\Security Agent\` as defaults and explicitly permits a different location. Generated Windows process hunts pair the listener or scanner basename with those default roots, so custom installs require a separately verified local path.

On macOS, the [publisher's installation guide](https://docs.trendmicro.com/en-us/documentation/article/apex-one-%28mac%29-patch-15-server-online-help-installing-on-a-sing_001) names `iCoreService`, and the [Mac MDM profile guide](https://success.trendmicro.com/en-us/solution/ka-0011072) lists `/Applications/TrendMicroSecurity.app/Contents/Resources/iCoreService.app`, its Endpoint Security extension, and the Apex One (Mac) bundle identifier `com.trendmicro.tmsm.MainUI`. Its [protected-files inventory](https://docs.trendmicro.com/en-us/documentation/article/apex-central-patch-9-widget-and-policy-guide-protect-security-age) also lists `/Library/Application Support/TrendMicro/TmccMac` and launch daemons. The iCore paths are **context only** because they also occur in other Trend Micro Mac products. Correlate the Apex One-specific bundle ID, package receipt, Team ID, and tenant registration before attribution. No Apex One-exclusive Mac executable image path was established, so the shared iCore service remains excluded from generated Mac process detections.

## Network telemetry

The agent talks to its configured on-premises or SaaS management service, so there is no universal endpoint hostname suitable for a presence rule. The [Windows installation checklist](https://docs.trendmicro.com/en-us/documentation/article/apex-one-service-pack-1-2025-install-guide-installation-and-upg) makes the server address, SSL/HTTP ports, and agent communication port deployment settings. For [Apex One (Mac)](https://docs.trendmicro.com/en-us/documentation/article/apex-one-%28mac%29-patch-17-server-online-help-agent-install-req), modern agent releases use default listening port 4343 and older 3.5.2 builds use 61617, subject to server configuration and proxy. Pair network connections with the known local agent process and the organization's actual server or tenant; broad `trendmicro.com` DNS traffic can be caused by many unrelated products and browsers.

## Signing certificates

The [Mac MDM profile guide](https://success.trendmicro.com/en-us/solution/ka-0011072) gives Trend Micro Apple Team ID **E8P47U2H32** for iCore system extensions and `com.trendmicro.tmsm.MainUI`; this is a publisher-documented signing identity shared with other TrendAI Mac agents, not a unique Apex One certificate fingerprint. A current Windows Authenticode signer subject and full leaf certificate with issuer, serial, fingerprint, and expiry were not established. Inspect a deployed agent binary's chain, publisher, hash, version, and designated requirement before using signer-based detection.

## Company and iconography

[Trend Micro's company fact sheet](https://www.trendmicro.com/content/dam/trendmicro/global/en/global/docs/misc/ds-corporate-company-fact-sheet.pdf) states it was founded in **1988 in the United States**; the group is now a Japanese listed company, which differs from its origin. The [product site](https://www.trendmicro.com/en_us/business/products/user-protection/sps/endpoint.html) carries current Trend Micro and TrendAI branding. The Apex One tray or menu-bar icon can help an operator locate the package, but branding has changed across OfficeScan, Apex One, and Vision One releases and is weaker evidence than a signed image plus enrollment state.

## Analyst notes

Confirm whether the endpoint is managed by on-premises Apex One or SaaS/SEP, the exact agent build, policy modules, service health, and update source. Distinguish agent CVEs from management-console CVEs when prioritizing remediation; a server vulnerability may expose a whole fleet but does not imply every installed client binary contains the flaw. The November 2026 bulletin's 18 agent issues are vendor-published and not yet indexed by NVD at review time. `TmListen.exe` and `NTRtScan.exe` can be copied or renamed, so a name/path match is a triage lead rather than proof of authorized installation.

## TPRM intake considerations

**Potential risk.** The agent can inspect files and process activity, enforce web or device policy, quarantine content, and receive centralized changes. Server compromise or broad policy privileges may affect many hosts. Optional endpoint sensor and DLP modules expand telemetry and data access; the Mac extension needs system permissions.

**Questions and evidence to request.** Identify contracted modules and cloud/on-premises control plane, supported OS and release matrix, region and retention for telemetry, data classes collected, administrator MFA/SSO and audit trails, quarantine/isolation approval, update and rollback controls, signer baselines, agent health monitoring, vulnerability response and incident-notification terms, subprocessors, offboarding procedure, and the management server's exposure controls. Require evidence that both on-premises and SaaS agent builds meet the [November 2026 fixed versions](https://success.trendmicro.com/en-US/solution/KA-0024778) where applicable.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 18.** The publisher's linked advisories assign these CVE IDs in the 2026-06-10 through 2026-12-10 UTC publication window; checked 2026-12-10T15:40:13Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-111790](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | Another agent origin-validation component can enable local privilege escalation. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111789](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | A further agent origin-validation error can enable local privilege escalation. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111788](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | A second type-confusion flaw can permit local privilege escalation; the advisory title calls it a server flaw. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111787](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | Agent type-confusion flaw can permit local privilege escalation; the advisory title calls it a server flaw. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111786](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | Agent out-of-bounds read is rated by the publisher as a local privilege-escalation flaw. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111785](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | A second agent heap overflow component can permit local privilege escalation. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111784](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | Agent null-pointer handling issue can permit local privilege escalation according to the publisher. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111783](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | Agent heap buffer overflow can permit local privilege escalation. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111782](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | Agent stack buffer overflow can permit local privilege escalation. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111781](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | Another Apex One agent origin-validation component can enable local privilege escalation. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111780](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | A separate agent component has an origin-validation error allowing local privilege escalation. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111779](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | Agent origin-validation error can enable local privilege escalation. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111778](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | COM hijacking in the Apex One or SEP agent can enable local privilege escalation. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111777](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | Uncontrolled search-path element can enable local privilege escalation. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111776](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | Agent service heap overflow can crash the service and interrupt protection. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-111775](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | Unprivileged OIPC interface access can trigger SYSTEM-level processes or manipulate quarantined files. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111774](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | DLL search-order hijacking can allow low-privilege local code to execute as SYSTEM. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111773](https://success.trendmicro.com/en-US/solution/KA-0024778) | 2026-11-13 | Insecure temporary-directory permissions can allow low-privilege code to write to a SYSTEM-trusted agent directory. [Vendor confirmation](https://success.trendmicro.com/en-US/solution/KA-0024778) | 7.8 (v3.1, HIGH) |

## Threat intelligence and security research

- [SECURITY BULLETIN: Apex One and Apex One as a Service - November 2026](https://success.trendmicro.com/en-US/solution/KA-0024778) (2026-11-13, first party) details 18 Windows agent CVEs and fixed builds; two PHP issues in its same bulletin apply to the management server and are excluded from this card.
- [Apex One Security Agent cache TOCTOU local privilege escalation](https://www.zerodayinitiative.com/advisories/ZDI-26-653/) (2026-09-10, third party) concerns the agent's signature-verification cache and requires local low-privilege execution.
- [Apex One as a Service August 2026 readme](https://files.trendmicro.com/documentation/readme/ApexSaaS/ApexOne_SaaS_202608_Readme.html) (2026-08-18, first party) documents an updated 7-Zip library in the Windows agent; the referenced component CVE was published 2026-06-05, before this CVE table's window.

## Sources

- [Apex One product site](https://www.trendmicro.com/en_us/business/products/user-protection/sps/endpoint.html) (First party; product scope and branding)
- [Apex One Windows Security Agent service inventory](https://docs.trendmicro.com/en-US/documentation/article/trend-micro-apex-one-service-pack-1-online-help-trend-client-program_017) (First party; executable names and roles)
- [Apex One installation checklist](https://docs.trendmicro.com/en-us/documentation/article/apex-one-service-pack-1-2025-install-guide-installation-and-upg) (First party; Windows default agent paths and configurable server)
- [Apex One (Mac) post-installation](https://docs.trendmicro.com/en-us/documentation/article/apex-one-%28mac%29-patch-19-server-online-help-agent-post-install) (First party; current Mac package and permissions)
- [TrendAI Mac MDM profile guide](https://success.trendmicro.com/en-us/solution/ka-0011072) (First party; Apex One (Mac) bundle ID, shared iCore paths, and Apple Team ID)
- [Apex One (Mac) protected files](https://docs.trendmicro.com/en-us/documentation/article/apex-central-patch-9-widget-and-policy-guide-protect-security-age) (First party; Mac support directories and launch daemons)
- [Apex One (Mac) installation requirements](https://docs.trendmicro.com/en-us/documentation/article/apex-one-%28mac%29-patch-17-server-online-help-agent-install-req) (First party; Mac communications and platform scope)
- [Trend Micro company fact sheet](https://www.trendmicro.com/content/dam/trendmicro/global/en/global/docs/misc/ds-corporate-company-fact-sheet.pdf) (First party; founding year and origin)
- [NVD Apex One CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trend%20Micro%20Apex%20One) (Third party; broad suite CPE identities)
- [November 2026 security bulletin](https://success.trendmicro.com/en-US/solution/KA-0024778) (First party; Windows agent CVEs and fixed versions)
- [September 2026 ZDI advisory](https://www.zerodayinitiative.com/advisories/ZDI-26-653/) (Third party; agent cache vulnerability)
- [August 2026 SaaS readme](https://files.trendmicro.com/documentation/readme/ApexSaaS/ApexOne_SaaS_202608_Readme.html) (First party; bundled-component update)
