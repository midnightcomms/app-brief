---
title: Azure Connected Machine Agent
slug: azure-connected-machine-agent
summary: Windows and Linux Azure Arc agent that connects non-Azure servers for identity, extensions, policy, and remote management.
vendor: Microsoft
website: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
category: rmm
updated: '2026-12-15'
updated_utc: '2026-12-15T20:19:36Z'
supported_os:
- name: Windows
  scope: Agent MSI installs on supported Windows servers outside Azure and exposes the HIMDS, ExtensionService, and GCArcService services.
  source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
  source_party: first-party
- name: Linux
  scope: Agent package installs on supported Linux servers and starts himdsd, gcad, and extd daemons.
  source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
  source_party: first-party
indicators:
  binaries:
  - value: himds.exe
    role: Core Windows Azure Hybrid Instance Metadata Service image.
    source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
    source_party: first-party
  - value: gc_arc_service.exe
    role: Windows machine-configuration service; sibling component, context only.
    source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
    source_party: first-party
    detect: false
  - value: gc_extension_service.exe
    role: Windows extension service; sibling component, context only.
    source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
    source_party: first-party
    detect: false
  - value: azcmagent.exe
    role: Windows administrative CLI; not a persistent daemon.
    source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\AzureConnectedMachineAgent\himds.exe
    role: Standard Windows HIMDS executable under the vendor-documented installation root.
    source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
    source_party: first-party
  - value: C:\Program Files\AzureConnectedMachineAgent\ExtensionService2\GC\
    role: Windows extension-service executable directory; context only.
    source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
    source_party: first-party
    detect: false
  - value: C:\Program Files\AzureConnectedMachineAgent\GCArcService2\GC\
    role: Windows machine-configuration executable directory; context only.
    source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
    source_party: first-party
    detect: false
  - value: C:\ProgramData\AzureConnectedMachineAgent\Log\
    role: Windows agent logs; context only and can persist after uninstall.
    source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
    source_party: first-party
    detect: false
  domains:
  - value: management.azure.com
    role: Azure Resource Manager onboarding and disconnect endpoint, shared with other Azure clients.
    source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/network-requirements
    source_party: first-party
    detect: false
  - value: login.microsoftonline.com
    role: Global Entra token endpoint, shared with many applications.
    source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/network-requirements
    source_party: first-party
    detect: false
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: himds
      role: Linux Hybrid Instance Metadata Service daemon.
      source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
      source_party: first-party
    - value: gc_linux_service
      role: Linux machine-configuration and extension-service process; generic sibling, context only.
      source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
      source_party: first-party
      detect: false
    paths:
    - value: /opt/azcmagent/bin/himds
      role: Linux HIMDS executable under the Azure Connected Machine agent directory.
      source: https://github.com/AzureAD/microsoft-authentication-library-for-python/blob/dev/msal/managed_identity.py
      source_party: first-party
    - value: /opt/GC_Ext/
      role: Linux extension-service installation directory; context only.
      source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
      source_party: first-party
      detect: false
    - value: /var/opt/azcmagent/log/himds.log
      role: Linux HIMDS log; context only and can remain after uninstall.
      source: https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview
      source_party: first-party
      detect: false
recent_research:
- title: Azure Connected Machine Agent Elevation of Privilege Vulnerability (CVE-2026-47632)
  url: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-47632
  published_utc: '2026-07-14'
  scope_note: TLS certificate validation in agent versions before 1.65; Microsoft release notes say 1.65 addressed it.
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:microsoft:azure_connected_machine_agent:1.65:*:*:*:*:*:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Azure%20Connected%20Machine%20Agent
  scope_note: NVD has a versioned 1.65 CPE. It is a product identity lead, not a claim that current agent 1.70 is vulnerable.
cve_snapshot:
  checked_utc: '2026-12-07T17:04:30Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cve_basis: vendor-advisory
  cves:
  - id: CVE-2026-47632
    published_utc: '2026-07-14'
    summary: Improper TLS certificate validation may allow adjacent-network privilege escalation on Azure Connected Machine Agent versions before 1.65.
    score: 8.8
    score_version: '3.1'
    severity: High
    evidence_url: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-47632
    scope_note: Product-specific Microsoft advisory and release-note confirmation; Windows and Linux 1.65 strengthened TLS validation.
windows_process_path_guard: true
---

# Azure Connected Machine Agent

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:microsoft:azure_connected_machine_agent:1.65:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Azure%20Connected%20Machine%20Agent). NVD has a versioned 1.65 CPE. It is a product identity lead, not a claim that current agent 1.70 is vulnerable. Three additional listed CVEs are explicitly vendor-confirmed in bundled PowerShell or Go components of agent 1.70; they are not direct agent-code CVEs.

## Application brief

The Azure Connected Machine Agent is the server-side component of Azure Arc-enabled servers. It registers Windows and Linux machines outside Azure with an Azure subscription, synchronizes server metadata, provides a managed identity, applies machine configuration, and installs optional extensions that can enable patching, monitoring, or remote operations. Microsoft distinguishes the agent from Azure Monitor Agent and from the cloud portal. The HIMDS component exposes a local identity endpoint; extension and configuration services may run with system or root privileges. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/security-overview)).

## Endpoint footprint

**Windows processes and folders**

- himds.exe — core metadata and managed-identity service at C:\Program Files\AzureConnectedMachineAgent\himds.exe; this is the emitted process/path presence lead. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview)).
- gc_arc_service.exe — machine configuration policy service; context only. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview)).
- gc_extension_service.exe — extension management service; context only. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview)).
- azcmagent.exe — local administration CLI, not persistent service; context only. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview)).
- C:\Program Files\AzureConnectedMachineAgent\ExtensionService2\GC\ and C:\Program Files\AzureConnectedMachineAgent\GCArcService2\GC\ — service executable folders; context only. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview)).
- C:\ProgramData\AzureConnectedMachineAgent\Log\ — logs that may remain after uninstall; context only. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview)).

**Linux processes and folders**

- himds — Linux metadata daemon at /opt/azcmagent/bin/himds. The [Microsoft managed-identity library](https://github.com/AzureAD/microsoft-authentication-library-for-python/blob/dev/msal/managed_identity.py) checks this exact file; the [agent guide](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview) names the daemon.
- gc_linux_service — shared machine-configuration and extension-service process; context only. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview)).
- /opt/GC_Ext/ — extension binaries and downloads; context only. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview)).
- /var/opt/azcmagent/log/himds.log — daemon log, which may remain after uninstall; context only. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview)).

The Windows HIMDS query is path guarded. Confirm service state, Arc resource identity, and recent heartbeats before treating a file hit as an active connection.

## Operating system support

- **Windows:** Agent MSI installs HIMDS, ExtensionService, and GCArcService. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview)).
- **Linux:** Agent deb or rpm installs himdsd, gcad, and extd. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview)).

Microsoft does not list a macOS Connected Machine Agent for this server product; macOS Azure management uses other components.

## Network telemetry

The agent connects outbound over TLS on TCP 443 to Azure Arc services. Microsoft lists regional identity, guest configuration, notification, and extension endpoints that can differ by cloud and gateway configuration. The exact management.azure.com and login.microsoftonline.com hosts in this card are shared Azure infrastructure, so they are context only. Correlate process, tenant, subscription, and regional connection before attribution. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/network-requirements)).

## Signing certificates

Microsoft documents MSI signature validation in the installation workflow but this review did not verify a current leaf Authenticode certificate for himds.exe or its sibling services. Check the installed build's signer and trust chain before a signer-based hunt. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-release-notes)).

## Company and iconography

Microsoft was founded in 1975 in the United States. The agent is represented under Microsoft Azure Arc product branding, not by a separate company. [Microsoft company facts](https://news.microsoft.com/facts-about-microsoft/) support the publisher origin; [Azure's agent guide](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview) establishes the product identity. Icon colors or filenames are not used as endpoint indicators.

## Analyst notes

Verify the local HIMDS service and the matching Azure Arc resource, managed-identity configuration, extension allowlist, RBAC assignments, and recent extension activity. The local identity endpoint is a sensitive trust boundary. Arc can enable privileged extensions, but an agent process alone does not prove a remote shell was run. Microsoft release notes for 1.70 also describe bundled PowerShell and Go security fixes; those component CVEs should not be counted as product CPE findings without version and component scope. ([first party](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-release-notes)).

## TPRM intake considerations

Request the subscription and tenant ownership, Azure RBAC and PIM design, onboarding principal and secret lifecycle, extension allowlists, Run Command permissions, local managed-identity token access, patch cadence, network routing or private link design, metadata sent to Azure, regional residency, audit export, incident response, and offboarding. Confirm whether extension publishers beyond Microsoft are allowed and whether the organization can execute remote commands on registered servers.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 4.** The publisher's linked advisories assign these CVE IDs in the 2026-06-15 through 2026-12-15 UTC publication window; checked 2026-12-15T20:18:06Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-114148](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-release-notes) | 2026-10-29 | Incorrect default permissions in bundled PowerShell ASP.NET Core can permit an authorized local attacker to elevate privileges. [Vendor confirmation](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-release-notes) | 7.8 (v3.1, HIGH) |
| [CVE-2026-111497](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-release-notes) | 2026-10-22 | A buffer overflow in the bundled PowerShell Brotli decoder can disclose memory, cause denial of service, or potentially execute code when processing crafted compressed data. [Vendor confirmation](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-release-notes) | 9.8 (v3.1, CRITICAL) |
| [CVE-2026-111943](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-release-notes) | 2026-10-21 | Bundled Go crypto/x509 trust handling can continue accepting withdrawn intermediate certificates on hosts whose trust stores were not updated; the agent updates Go in version 1.70. [Vendor confirmation](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-release-notes) | 6.8 (v3.1, MEDIUM) |
| [CVE-2026-47632](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-47632) | 2026-07-14 | Improper TLS certificate validation may allow adjacent-network privilege escalation on Azure Connected Machine Agent versions before 1.65. [Vendor confirmation](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-47632) | 8.8 (v3.1, High) |

## Threat intelligence and security research

- [Azure Connected Machine Agent Elevation of Privilege Vulnerability (CVE-2026-47632)](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-47632) — Microsoft, 2026-07-14; agent TLS validation and affected version scope.

## Sources and credits

- [Microsoft Azure Connected Machine Agent overview](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-overview) (first party; processes, services, folders, operating systems)
- [Microsoft Azure Arc security overview](https://learn.microsoft.com/en-us/azure/azure-arc/servers/security-overview) (first party; identity and privilege model)
- [Microsoft network requirements](https://learn.microsoft.com/en-us/azure/azure-arc/servers/network-requirements) (first party; service traffic)
- [Microsoft agent release notes](https://learn.microsoft.com/en-us/azure/azure-arc/servers/agent-release-notes) (first party; security fixes and version scope)
- [Microsoft advisory for CVE-2026-47632](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-47632) (first party; product-specific vulnerability)
