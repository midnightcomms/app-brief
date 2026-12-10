---
title: Check Point Harmony Endpoint
slug: checkpoint-harmony-endpoint
category: endpoint-security
summary: Check Point endpoint prevention and response client, now also branded Endpoint Security.
vendor: Check Point
website: https://www.checkpoint.com/harmony/endpoint/
updated: '2026-12-10'
updated_utc: '2026-12-10T15:40:12Z'
supported_os:
- name: Windows
  scope: Endpoint Security client; blades depend on policy and edition.
  source: https://sc1.checkpoint.com/documents/R82.10/SmartEndpoint_OLH/EN/Content/Topics-Common-for-HEP/Supported-Operating-System-for-the-Client.htm
  source_party: first-party
- name: macOS
  scope: Endpoint Security client; supported blades and required system extensions vary by version.
  source: https://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Endpoint-Admin-Guide/_COMMON/Topics/EPS_client_requirements/macos.html
  source_party: first-party
- name: Linux
  scope: Endpoint Security for Linux; capabilities and distribution support differ from Windows.
  source: https://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Endpoint-Admin-Guide/_COMMON/Topics/EPS_client_requirements/linux.html
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: cpda.exe
    role: Windows Endpoint Common agent process in a third-party product exclusion list.
    source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
    source_party: third-party
    detect: true
  - value: EPNetUpdate.exe
    role: Optional Threat Emulation update process, launched approximately every six hours in the documented configuration.
    source: https://sc1.checkpoint.com/documents/R81.10/SmartEndpoint_OLH/EN/Topics-EPSG-R81.10/SandBlast-Agent-Dynamic-Updates.htm
    source_party: first-party
    detect: false
  - value: RemediationManagerUI.exe
    role: User-invoked quarantine manager, not a resident client process.
    source: https://sc1.checkpoint.com/documents/R81.10/SmartEndpoint_OLH/EN/Topics-EPSG-R81.10/Quarantine-Management.htm
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\CheckPoint\Endpoint Security\
    role: Windows Endpoint Security installation directory; component paths beneath it vary.
    source: https://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Endpoint-POC-Guide/Topics-HEP-POC-Guide/Installation_and_Deployment.htm
    source_party: first-party
    detect: true
  - value: C:\ProgramData\CheckPoint\Endpoint Security\
    role: Windows client data and logs directory, context only.
    source: https://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Endpoint-POC-Guide/Topics-HEP-POC-Guide/Installation_and_Deployment.htm
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: cpamdApp
      role: Endpoint Anti-Malware app named in macOS E88 release notes; approval requirement changed after E88.30.
      source: https://sc1.checkpoint.com/documents/E88.x/EN/Endpoint_Security_Clients_for_macOS_RN/Content/Topics-Endpoint_Security_Client_for_macOS_RN/What-is-New.htm
      source_party: first-party
      detect: true
    - value: cpdaApp
      role: Endpoint common-agent app named in macOS E88 release notes; verify release-specific process casing.
      source: https://sc1.checkpoint.com/documents/E88.x/EN/Endpoint_Security_Clients_for_macOS_RN/Content/Topics-Endpoint_Security_Client_for_macOS_RN/What-is-New.htm
      source_party: first-party
      detect: true
    paths:
    - value: /Applications/Check Point/agents/cpdaapp.app/Contents/MacOS/cpdaapp
      role: Third-party product exclusion path for the Mac common agent; case and package layout may differ.
      source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: cpla
      role: Linux Harmony Endpoint process reported in Check Point community support; the same name is also the
        vendor-documented CLI.
      source: https://community.checkpoint.com/t5/Endpoint/Troubleshooting-Harmony-Endpoint-for-Linux/td-p/200175
      source_party: third-party
      detect: true
    paths:
    - value: /var/log/checkpoint/cpla/
      role: Vendor-documented Linux client log directory; not an executable path.
      source: https://sc1.checkpoint.com/documents/R81/WebAdminGuides/EN/CP_R81_EndpointWebManagement_AdminGuide/Topics-HEPWM-R81/Harmony-Endpoint-for-Linux-Deploying.htm
      source_party: first-party
      detect: false
recent_research: []
---

# Check Point Harmony Endpoint

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:checkpoint:harmony_endpoint:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Harmony%20Endpoint). The Harmony Endpoint family is distinct from Check Point gateway, VPN-only client, and management server CPEs; NVD also has separate endpoint_security Windows entries.

## Application brief

[Harmony Endpoint](https://www.checkpoint.com/harmony/endpoint/) combines endpoint threat prevention with investigation and response. The client uses policy-selected blades, which can include anti-malware, behavioral guard, ransomware protection, forensics, and device or data controls. Check Point's [administration guide revision history](https://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Endpoint-Admin-Guide/Endpoint-Security/Admin-Guide/Topics/Important_Information/Revision%20History.html) says Harmony Endpoint was renamed **Endpoint Security** in March 2026. [AV-Comparatives listed Check Point in its 2026 EPR test](https://av-comparatives.org/endpoint-prevention-response-epr-test-2026/).

## Endpoint footprint

On Windows, a [Fortinet product exclusion list](https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902) gives `cpda.exe` under `C:\Program Files (x86)\CheckPoint\Endpoint Security\Endpoint Common\bin\`. Check Point's [deployment guide](https://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Endpoint-POC-Guide/Topics-HEP-POC-Guide/Installation_and_Deployment.htm) documents the broader installation and `C:\ProgramData\CheckPoint\Endpoint Security\` data directories. Its [dynamic-update guide](https://sc1.checkpoint.com/documents/R81.10/SmartEndpoint_OLH/EN/Topics-EPSG-R81.10/SandBlast-Agent-Dynamic-Updates.htm) names intermittent `EPNetUpdate.exe`; its [quarantine guide](https://sc1.checkpoint.com/documents/R81.10/SmartEndpoint_OLH/EN/Topics-EPSG-R81.10/Quarantine-Management.htm) names user-invoked `RemediationManagerUI.exe`. The two optional utilities are inventory context only.

On macOS, [E88 release notes](https://sc1.checkpoint.com/documents/E88.x/EN/Endpoint_Security_Clients_for_macOS_RN/Content/Topics-Endpoint_Security_Client_for_macOS_RN/What-is-New.htm) identify `cpamdApp` and `cpdaApp` among Endpoint Security apps; they describe a version change to approval requirements, so confirm current module load state. A [third-party exclusion list](https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902) gives the `cpdaapp` bundle path, but its casing and layout should be verified on the host. On Linux, the [vendor CLI guide](https://sc1.checkpoint.com/documents/R81.20/WebAdminGuides/EN/CP_R81.20_HarmonyEndpointWebManagement_AdminGuide/Endpoint-Security/Web-Management-Guides/Topics/harmony-endpoint-for-linux-commands/help-information-commands.html) documents `cpla`; a [Check Point community troubleshooting report](https://community.checkpoint.com/t5/Endpoint/Troubleshooting-Harmony-Endpoint-for-Linux/td-p/200175) also observes a `cpla` process. Because `cpla` is a command name and service context, confirm process command line and package ownership; `/var/log/checkpoint/cpla/` is a log directory, not a binary path.

Reviewed 2026-12-10T15:40:12Z UTC. This inventory covers verified component names, not all optional blades.

## Network telemetry

No universal tenant destination was established from the reviewed product sources. The management URL, proxy, and possible super-node topology are tenant-dependent. Investigate connections made by the installed agent processes and compare them with the tenant's approved Endpoint Security management hosts; a generic `checkpoint.com` connection is not sufficient.

## Signing certificates

A [historical third-party `cpda.exe` sample](https://www.herdprotect.com/cpda.exe-38818de91dd04f717227f8cb3d543e19c2cc7b8c.aspx) reports the signer **Check Point Software Technologies Ltd.** Its age prevents treating the old certificate as a current endpoint signature. No present-day Windows leaf serial, validity, and SHA-256 fingerprint were verified. Check the observed file and chain before policy use.

## Company and iconography

[Check Point's ESG report](https://www.checkpoint.com/resources/items/esg-report-2024) states that Check Point Software Technologies was founded in **1993** in **Israel**. The current product site is the first-party reference for its red-and-white Check Point and Harmony/Endpoint Security marks. Review the contracting legal entity and managed-service reseller separately.

## Analyst notes

Separate the Harmony security agent from Check Point VPN, gateway software, and admin tooling. A Windows `cpda.exe` match is a lead; inspect installed modules, parent directory, hash, signer, and Check Point tenant. The macOS E88 names and Linux CLI/service naming need version-specific validation on a real endpoint.

## TPRM intake considerations

**Potential risk.** Endpoint Security can enforce policy, inspect local files and processes, and perform remote response. Linux features differ materially from Windows, so policy equivalence must be demonstrated, not assumed.

**Questions and evidence to request.** Obtain the licensed blades and OS matrix, management region and data retention, telemetry and sample-submission settings, administrator/MSSP access model, SSO/MFA and audit logs, response approval controls, update/signature channels, tamper protection, exception governance, and uninstall/offboarding evidence.

## CVEs published in the past six months

**NVD count for mapped CPE: not established.** The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:40:12Z. The six-month CPE-specific NVD API query was not completed; a keyword query returned no in-window Harmony Endpoint results but cannot prove a zero CPE count. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No directly product-scoped security or malware research article within this six-month review window was verified. Review Check Point advisories for the deployed client version during intake.
