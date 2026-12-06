---
title: Tanium Client
slug: tanium-client
category: endpoint-security
summary: Endpoint management client for inventory, patching, investigations, and response modules.
vendor: Tanium
website: https://www.tanium.com/platform/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:17:58Z'
supported_os:
- name: Windows
  scope: Endpoint client; feature and version support follow the linked vendor requirements.
  source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
- name: macOS
  scope: Endpoint client on vendor-listed macOS versions; universal and older x86-64
    client builds have different extension layouts.
  source: https://help.tanium.com/bundle/ug_platform_management_cloud/page/platform_management/client_configuration/requirements.html
  source_party: first-party
- name: Linux
  scope: Endpoint client; feature and version support follow the linked vendor requirements.
  source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
- name: AIX
  scope: Endpoint client; feature and version support follow the linked vendor requirements.
  source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
- name: Solaris
  scope: Endpoint client; feature and version support follow the linked vendor requirements.
  source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
indicators:
  binaries:
  - value: TaniumClient.exe
    role: Windows application process
    source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
  - value: TaniumCX.exe
    role: Windows application process
    source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
  paths:
  - value: C:\Program Files (x86)\Tanium\Tanium Client\
    role: Documented Windows application directory
    source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: TaniumClient
      role: Native Tanium Client image listed in the first-party macOS process
        exclusion table
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
      source_party: first-party
    - value: TaniumCX
      role: Client Extensions image; universal builds can run it from a nested
        app bundle
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
      source_party: first-party
    - value: TaniumExecWrapper
      role: Optional standard-utilities helper on macOS; context only because it
        can be absent or short-lived
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Tanium/TaniumClient
      role: Default and Client Management fixed macOS installation directory;
        context only because folder presence does not prove agent execution
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/installation_path.html
      source_party: first-party
      detect: false
    - value: /Library/Tanium/TaniumClient/TaniumClient
      role: Native macOS Tanium Client executable in the vendor deployment guide
      source: https://help.tanium.com/bundle/ug_platform_management_cloud/page/platform_management/client_configuration/deploy_package_mac.html
      source_party: first-party
    - value: /Library/Tanium/TaniumClient/TaniumCX
      role: Client Extensions executable location in the vendor deployment guide
      source: https://help.tanium.com/bundle/ug_platform_management_cloud/page/platform_management/client_configuration/deploy_package_mac.html
      source_party: first-party
    - value: /Library/Tanium/TaniumClient/TaniumCX.app/Contents/MacOS/TaniumCX
      role: Client Extensions executable inside universal Tanium Client bundle;
        absent from older x86-64-only layout
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
      source_party: first-party
    - value: /Library/Tanium/TaniumClient/Tools/StdUtils/TaniumExecWrapper
      role: Optional standard-utilities executable; context only
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html
      source_party: first-party
      detect: false
    - value: /Library/LaunchDaemons/com.tanium.taniumclient.plist
      role: macOS launch daemon configuration file; context only
      source: https://help.tanium.com/bundle/ug_client_cloud/page/client/uninstalling.html
      source_party: first-party
      detect: false
recent_research: []
---

# Tanium Client

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:tanium:tanium:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Tanium+Client). The reviewed NVD application family identifies Tanium Client; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[Tanium Client](https://www.tanium.com/platform/) is endpoint management client for inventory, patching, investigations, and response modules. It answers managed queries and can perform authorized endpoint actions through Tanium modules. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `TaniumClient.exe`, `TaniumCX.exe` on Windows. [Review the source](https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files (x86)\Tanium\Tanium Client\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

For macOS, Tanium's [current deployment guide](https://help.tanium.com/bundle/ug_platform_management_cloud/page/platform_management/client_configuration/deploy_package_mac.html) names `/Library/Tanium/TaniumClient/TaniumClient`, `TaniumCX`, and `TaniumCX.app`; its [process exclusion table](https://help.tanium.com/bundle/ug_client_cloud/page/client/requirements.html) also lists a lowercase `taniumclient` image and a nested `TaniumCX.app/Contents/MacOS/TaniumCX` executable for universal builds. [Tanium's path reference](https://help.tanium.com/bundle/ug_client_cloud/page/client/installation_path.html) gives the default directory, and its [uninstall guide](https://help.tanium.com/bundle/ug_client_cloud/page/client/uninstalling.html) identifies the launch daemon plist. The GUI extensions and helper paths can differ by build and feature; match the running process to the installed universal or x86-64 package.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Tanium** brand. The [official product site](https://www.tanium.com/platform/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Operator permissions and action approval matter because the client supports broad fleet changes. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Device inventory, software state, query results, and action logs. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 1.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-108323](https://nvd.nist.gov/vuln/detail/CVE-2026-108323) | 2026-11-18 | Tanium addressed an uncontrolled resource consumption vulnerability in Tanium Client. | 6.5 (v3.1, MEDIUM) |

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
