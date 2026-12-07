---
title: HCL BigFix Client
slug: hcl-bigfix-client
vendor: HCL Technologies Ltd.
website: https://www.hcl-software.com/bigfix
summary: Cross-platform BigFix endpoint agent for inventory, policy evaluation, patching,
  and signed remediation actions.
category: rmm
supported_os:
- name: Windows
  scope: BigFix 11 BESClient service and Windows client executable.
  source: https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_client_requirements.html
  source_party: first-party
- name: macOS
  scope: BESAgent app and client service under /Library/BESAgent.
  source: https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_client_requirements.html
  source_party: first-party
- name: Linux
  scope: BESClient service and program/data trees; supported distribution details
    vary.
  source: https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_client_requirements.html
  source_party: first-party
indicators:
  binaries:
  - value: BESClient.exe
    role: Windows BigFix Client service executable, distinct from BigFix server and
      relay
    source: https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Config/win_real_time_av.html
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files (x86)\BigFix Enterprise\BES Client\
    role: Default Windows BES Client installation root
    source: https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_client_requirements.html
    source_party: first-party
    detect: true
  domains: []
  certificates: []
recent_research:
- title: 'Security Bulletin: HCL BigFix Platform is affected by security vulnerability
    around intermediate CA certificate bundle'
  url: https://support.hcl-software.com/csm?id=kb_article&sysparm_article=KB0134758
  published_utc: '2026-10-24'
  scope_note: CVE-2026-108013 concerns BigFix Platform's stale CA bundle; the client
    applicability depends on the installed bundle and release.
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
platform_indicators:
  macOS:
    processes:
    - value: BESAgent
      role: macOS BigFix agent executable
      source: https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Config/mac_real_time_av.html
      source_party: first-party
      detect: true
    paths:
    - value: /Library/BESAgent/BESAgent.app/Contents/MacOS/BESAgent
      role: macOS agent executable path
      source: https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Config/mac_real_time_av.html
      source_party: first-party
      detect: true
    - value: /Library/Application Support/Bigfix
      role: macOS client data root; capitalization varies in HCL guides
      source: https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_client_requirements.html
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: BESClient
      role: Linux BigFix client executable in /opt/BESClient/bin
      source: https://help.hcl-software.com/bigfix/11.0/platform/pdf/BigFix_Configuration_Guide.pdf#page=162
      source_party: first-party
      detect: true
    paths:
    - value: /opt/BESClient/bin/BESClient
      role: Linux client executable path
      source: https://help.hcl-software.com/bigfix/11.0/platform/pdf/BigFix_Configuration_Guide.pdf#page=162
      source_party: first-party
      detect: true
    - value: /var/opt/BESClient
      role: Linux client data directory
      source: https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_client_requirements.html
      source_party: first-party
      detect: false
    - value: /etc/opt/BESClient/actionsite.afxm
      role: Linux deployment masthead; tenant-specific content
      source: https://help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_folder_structure.html
      source_party: first-party
      detect: false
windows_process_path_guard: true
---

# HCL BigFix Client

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HCL%20BigFix%20Client). No exact current NVD CPE for the endpoint BESClient component was established; BigFix server, relay, and MCM CPEs are separate.

## Application brief

BigFix deploys a small client that evaluates subscribed Fixlets locally, reports relevance and inventory to an assigned relay, and runs server-signed remediation actions issued by operators. Its action-signing model is described in the [BigFix 11 security requirements](https://help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_security_requirements.html). Server, relay, console, inventory add-ons, and Modern Client Management are separate component scopes.

## Endpoint footprint

HCL documents `BESClient.exe` under the default Windows `BES Client` tree, Linux `/opt/BESClient/bin/BESClient` with `/var/opt/BESClient` data, and macOS `/Library/BESAgent/BESAgent.app/Contents/MacOS/BESAgent`. The Linux `actionsite.afxm` masthead identifies the deployment, but file contents are operator-specific. These paths are defaults and can be relocated. The macOS process is directly documented; no macOS endpoint gap remains for the core 11.x agent.

**Windows executable names:** `BESClient.exe`.  **Windows paths:** `C:\Program Files (x86)\BigFix Enterprise\BES Client\`.  **macOS processes:** `BESAgent`.  **macOS paths:** `/Library/BESAgent/BESAgent.app/Contents/MacOS/BESAgent`, `/Library/Application Support/Bigfix` (context).  **Linux processes:** `BESClient`.  **Linux paths:** `/opt/BESClient/bin/BESClient`, `/var/opt/BESClient` (context), `/etc/opt/BESClient/actionsite.afxm` (context).

## Operating system support

- **Windows:** BigFix 11 BESClient service and Windows client executable. ([source](https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_client_requirements.html); first-party).
- **macOS:** BESAgent app and client service under /Library/BESAgent. ([source](https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_client_requirements.html); first-party).
- **Linux:** BESClient service and program/data trees; supported distribution details vary. ([source](https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_client_requirements.html); first-party).

## Network telemetry

The client communicates with its configured BigFix relay or root server, generally using deployment-specific hostnames and the BigFix service port. The [client settings guide](https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_adding_more_settings_.html) uses port 52311 in an example; that value is a configuration lead, not a universal network IOC. Resolve the assigned relay and TLS trust from the local masthead/settings and link traffic to the client process.

## Signing certificates

A third-party historical `BESClient.exe` 9.5 sample reports Windows signer `HCL Technologies Limited`; the current 11.x certificate subject and fingerprint were not independently verified. BigFix action PKI and its relay TLS certificates serve different purposes from code signing.

## Company and iconography

[HCLTech's key facts](https://www.hcltech.com/investor-relations/key-facts-and-data) identify HCL Technologies Ltd. as established on 12 November 1991 in India. HCLSoftware is its software business and supplies the [BigFix product mark](https://www.hcl-software.com/bigfix); the corporate origin should not be confused with BigFix's own earlier product history.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

The agent can deploy code, patches, and scripts at enterprise scale. Require relay/server ownership, action-key custody and multi-party approvals, operator roles, TLS and masthead validation, fixlet content provenance, change windows, tenant data retention, client upgrade controls, and evidence that an offboarded endpoint can no longer accept actions.

**Intake evidence requests**

- Show the managed endpoint installer, exact version, signer, and update provenance.
- Document remote-access authorization, roles, session audit logs, and retention.
- Explain data collected from endpoints, transfer destinations, residency, and deletion.
- Demonstrate offboarding, agent removal, and revocation of unattended access.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 1.** The publisher's linked advisories assign these CVE IDs in the 2026-06-07 through 2026-12-07 UTC publication window; checked 2026-12-07T17:08:56Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-108013](https://support.hcl-software.com/csm?id=kb_article&sysparm_article=KB0134758) | 2026-10-24 | A stale Mozilla CA bundle can trust compromised keys and permit an on-path attacker to impersonate servers or tamper with BigFix downloads. [Vendor confirmation](https://support.hcl-software.com/csm?id=kb_article&sysparm_article=KB0134758) | 6.8 (v3.1, MEDIUM) |

## Threat intelligence and security research

- [Security Bulletin: HCL BigFix Platform is affected by security vulnerability around intermediate CA certificate bundle](https://support.hcl-software.com/csm?id=kb_article&sysparm_article=KB0134758) (2026-10-24): CVE-2026-108013 concerns BigFix Platform's stale CA bundle; the client applicability depends on the installed bundle and release.

## Credits and sources

- [https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_client_requirements.html](https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_client_requirements.html) (First party)
- [https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Config/win_real_time_av.html](https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Config/win_real_time_av.html) (First party)
- [https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Config/mac_real_time_av.html](https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Config/mac_real_time_av.html) (First party)
- [https://help.hcl-software.com/bigfix/11.0/platform/pdf/BigFix_Configuration_Guide.pdf#page=162](https://help.hcl-software.com/bigfix/11.0/platform/pdf/BigFix_Configuration_Guide.pdf#page=162) (First party)
- [https://help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_folder_structure.html](https://help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_folder_structure.html) (First party)
- [https://help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_security_requirements.html](https://help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_security_requirements.html) (First party)
- [https://support.hcl-software.com/csm?id=kb_article&sysparm_article=KB0134758](https://support.hcl-software.com/csm?id=kb_article&sysparm_article=KB0134758) (First party)
- [https://softwaretested.com/file-library/file/besclient.exe-hcl-technologies-limited/](https://softwaretested.com/file-library/file/besclient.exe-hcl-technologies-limited/) (Third party)
- [https://www.tenable.com/plugins/nessus/373596](https://www.tenable.com/plugins/nessus/373596) (Third party)
- [https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_adding_more_settings_.html](https://www.help.hcl-software.com/bigfix/11.0/platform/Platform/Installation/c_adding_more_settings_.html) (First party)
- [https://www.hcl-software.com/bigfix](https://www.hcl-software.com/bigfix) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HCL%20BigFix%20Client](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HCL%20BigFix%20Client) (Third party)
