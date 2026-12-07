---
title: Microsoft Configuration Manager Client
slug: microsoft-configuration-manager-client
summary: Windows SMS Agent Host client for Configuration Manager software deployment, inventory, policy, patching, and remote control.
vendor: Microsoft
website: https://learn.microsoft.com/en-us/intune/configmgr/core/clients/manage/manage-clients
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:09:35Z'
supported_os:
- name: Windows
  scope: Current Configuration Manager client runs on supported Windows desktop, server, and embedded editions.
  source: https://learn.microsoft.com/en-us/intune/configmgr/core/plan-design/configs/supported-operating-systems-for-clients-and-devices
  source_party: first-party
indicators:
  binaries:
  - value: CcmExec.exe
    role: Persistent SMS Agent Host client service image.
    source: https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/endpoint-protection/recommended-antivirus-exclusions
    source_party: first-party
  - value: CcmSetup.exe
    role: Windows client installer and uninstaller; transient and context only.
    source: https://learn.microsoft.com/en-us/intune/configmgr/core/clients/manage/manage-clients
    source_party: first-party
    detect: false
  - value: CmRcService.exe
    role: Optional Configuration Manager Remote Control service; context only.
    source: https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/endpoint-protection/recommended-antivirus-exclusions
    source_party: first-party
    detect: false
  paths:
  - value: C:\Windows\CCM\CcmExec.exe
    role: Default Windows SMS Agent Host executable path; verify actual service ImagePath for nondefault installations.
    source: https://learn.microsoft.com/es-es/troubleshoot/windows-server/support-tools/scripts-list-running-wmi-providers
    source_party: first-party
  - value: C:\Windows\CCMSetup\CcmSetup.exe
    role: Default client setup executable; context only.
    source: https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/endpoint-protection/recommended-antivirus-exclusions
    source_party: first-party
    detect: false
  - value: C:\Windows\CCM\RemCtrl\CmRcService.exe
    role: Optional Remote Control service under the default client installation root; context only.
    source: https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/endpoint-protection/recommended-antivirus-exclusions
    source_party: first-party
    detect: false
  - value: C:\Windows\CCM\Logs\
    role: Default client logs; context only.
    source: https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/client-management/turn-on-debuglogging-key
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20Configuration%20Manager%20Client
  scope_note: No exact current SMS Agent Host client CPE was verified. Configuration Manager site and console CPEs must not be assigned to this endpoint client without a scoped match.
cve_snapshot:
  checked_utc: '2026-12-07T17:05:00Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cve_basis: cpe
  cves: []
windows_process_path_guard: true
---

# Microsoft Configuration Manager Client

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20Configuration%20Manager%20Client). No exact current SMS Agent Host client CPE was verified. Configuration Manager site and console CPEs must not be assigned to this endpoint client without a scoped match.

## Application brief

Microsoft Configuration Manager Client is the Windows endpoint component of Configuration Manager current branch. Its SMS Agent Host service retrieves site policy, reports inventory, installs applications and updates, and can participate in compliance and remote-control workflows. It connects to an assigned management point and distribution infrastructure chosen by the organization. The client may coexist with Intune through co-management, but the two agents have different processes and policy channels. ([first party](https://learn.microsoft.com/en-us/intune/configmgr/core/clients/manage/manage-clients)).

## Endpoint footprint

**Windows processes and folders**

- CcmExec.exe — persistent SMS Agent Host at the default C:\Windows\CCM\CcmExec.exe path. The path is [shown in Microsoft troubleshooting material](https://learn.microsoft.com/es-es/troubleshoot/windows-server/support-tools/scripts-list-running-wmi-providers); service identity is [documented by Configuration Manager](https://learn.microsoft.com/en-us/intune/configmgr/core/clients/manage/client-health-checks).
- CcmSetup.exe — setup or uninstall program in C:\Windows\CCMSetup\; context only because it is transient. ([first party](https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/endpoint-protection/recommended-antivirus-exclusions)).
- CmRcService.exe — optional Remote Control service under C:\Windows\CCM\RemCtrl\; context only because the feature may be disabled. ([first party](https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/endpoint-protection/recommended-antivirus-exclusions)).
- C:\Windows\CCM\Logs\ — client diagnostics; context only and not a live-process proof. ([first party](https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/client-management/turn-on-debuglogging-key)).

The process detection is path guarded. Verify the CcmExec service ImagePath and the assigned site code before treating the default-path hit as an active managed client.

## Operating system support

- **Windows:** Current client supports listed Windows desktop, server, and embedded editions. ([first party](https://learn.microsoft.com/en-us/intune/configmgr/core/plan-design/configs/supported-operating-systems-for-clients-and-devices)).

The historical Configuration Manager client for macOS was deprecated in 2022 and new deployments are unavailable; its support ended 2022-12-31. It is not part of this current Windows client card. No current Linux client is listed by Microsoft. ([first party](https://learn.microsoft.com/en-us/intune/configmgr/core/plan-design/configs/supported-operating-systems-for-clients-and-devices)).

## Network telemetry

There is no universal public client hostname: management points, distribution points, and cloud management gateways are specific to each deployment. Microsoft documents default client-to-management-point TCP 80 or 443 and client notification TCP 10123, with configurable alternatives. Discover the actual site hostnames and certificate chain in the managed environment before building a network rule. ([first party](https://learn.microsoft.com/en-us/intune/configmgr/core/plan-design/hierarchy/ports)).

## Signing certificates

No current product-scoped leaf Authenticode certificate for CcmExec.exe was verified in the reviewed sources. Validate the deployed client binary's Microsoft signer and chain in fleet telemetry before adding a signer condition.

## Company and iconography

Microsoft was founded in 1975 in the United States. Configuration Manager uses Microsoft's endpoint-management branding and console iconography; the SMS Agent Host is an endpoint component, not a separate publisher. [Microsoft company facts](https://news.microsoft.com/facts-about-microsoft/) support origin and [Microsoft's client guide](https://learn.microsoft.com/en-us/intune/configmgr/core/clients/manage/manage-clients) establishes product identity. Icons are not detection indicators.

## Analyst notes

Correlate CcmExec with the SMS Agent Host service, site assignment, policy retrieval, client logs, software-deployment history, and optional remote-control service. A site server, administrator console, setup cache, and endpoint client have distinct roles. Console-only security advisories should not be attributed to the endpoint process. Co-management may cause both this client and the Intune Management Extension to be present.

## TPRM intake considerations

Request the hierarchy owner, site and management-point architecture, administrator RBAC and MFA, application and script approval, remote-control consent and logging, software-update lifecycle, client certificate and PKI design, cloud management gateway configuration, log retention, distribution-point content integrity, and device offboarding. Clarify which principals can deploy code or take remote control of managed clients.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:05:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security story was verified as specifically affecting the current SMS Agent Host client. Configuration Manager console or site-server findings are outside this client card.

## Sources and credits

- [Microsoft Configuration Manager client management](https://learn.microsoft.com/en-us/intune/configmgr/core/clients/manage/manage-clients) (first party; client lifecycle and setup)
- [Microsoft supported client operating systems](https://learn.microsoft.com/en-us/intune/configmgr/core/plan-design/configs/supported-operating-systems-for-clients-and-devices) (first party; Windows scope and historical macOS deprecation)
- [Microsoft client file exclusions](https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/endpoint-protection/recommended-antivirus-exclusions) (first party; executable names and folders)
- [Microsoft Configuration Manager ports](https://learn.microsoft.com/en-us/intune/configmgr/core/plan-design/hierarchy/ports) (first party; management-point network scope)
