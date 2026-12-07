---
title: OCS Inventory NG
slug: ocs-inventory
vendor: OCS Inventory NG project
website: https://ocsinventory-ng.org/
summary: Self-hosted inventory and software deployment system with Windows, macOS,
  and Linux agents.
category: rmm
supported_os:
- name: Windows
  scope: Version 2.x OCS Windows agent and service; version 3.x may differ.
  source: https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-Windows-Agent-2.x-on-client-computers/
  source_party: first-party
- name: macOS
  scope: Version 2.x macOS PKG, Launchd schedule, and agent configuration.
  source: https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-MacOSX-agent-on-client-computers/
  source_party: first-party
- name: Linux
  scope: Linux agent documented by project; distribution package and path vary.
  source: https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-UNIX-agent-manually-on-client-computers/
  source_party: first-party
indicators:
  binaries:
  - value: OcsService.exe
    role: Windows 2.x agent service
    source: https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-Windows-Agent-2.x-on-client-computers/
    source_party: first-party
    detect: true
  - value: OCSInventory.exe
    role: Windows 2.x inventory collector launched by service
    source: https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-Windows-Agent-2.x-on-client-computers/
    source_party: first-party
    detect: true
  - value: OCS-NG-Windows-Agent-Setup.exe
    role: Windows 2.x installer, not persistence
    source: https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-Windows-Agent-2.x-on-client-computers/
    source_party: first-party
    detect: false
  paths:
  - value: C:\ProgramData\OCS Inventory NG\Agent\
    role: Windows 2.x agent configuration directory
    source: https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-Windows-Agent-2.x-on-client-computers/
    source_party: first-party
    detect: true
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /Applications/OCSNG.app
      role: macOS 2.x launchable app bundle
      source: https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-MacOSX-agent-on-client-computers/
      source_party: first-party
      detect: false
    - value: /etc/ocsinventory-agent/ocsinventory-agent.cfg
      role: macOS 2.x agent configuration
      source: https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-MacOSX-agent-on-client-computers/
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: ocsinventory-agent
      role: Unix/Linux 2.x inventory agent command
      source: https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-UNIX-agent-manually-on-client-computers/
      source_party: first-party
      detect: true
    paths:
    - value: /etc/ocsinventory-agent/ocsinventory-agent.cfg
      role: Example Linux 2.x agent configuration path
      source: https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-UNIX-agent-manually-on-client-computers/
      source_party: first-party
      detect: false
---

# OCS Inventory NG

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OCS%20Inventory%20NG). No exact current endpoint-product CPE was established during this review.

## Application brief

OCS Inventory NG inventories managed endpoints and can deploy packages from an administrator-operated server. In Windows 2.x, `OcsService.exe` launches `OCSInventory.exe`; the macOS 2.x package uses Launchd. The 3.x product line is newer, so version-specific artifacts must be checked before reusing these detections. [Project](https://ocsinventory-ng.org/).

## Endpoint footprint

Windows 2.x service, collector, installer, and ProgramData directory are directly described in the project guide. The macOS 2.x guide names `Ocsinventory_Agent_MacOSX.pkg`, `OCSNG.app`, and `/etc/ocsinventory-agent/ocsinventory-agent.cfg`; no current macOS process basename was established. The Unix/Linux 2.x guide names the `ocsinventory-agent` command and an example `/etc/ocsinventory-agent/ocsinventory-agent.cfg` configuration path, while distribution-specific installed executable paths vary.

**Windows executable names:** `OcsService.exe`, `OCSInventory.exe`, `OCS-NG-Windows-Agent-Setup.exe` (context).  **Windows paths:** `C:\ProgramData\OCS Inventory NG\Agent\`.  **macOS paths:** `/Applications/OCSNG.app` (context), `/etc/ocsinventory-agent/ocsinventory-agent.cfg` (context).  **Linux processes:** `ocsinventory-agent`.  **Linux paths:** `/etc/ocsinventory-agent/ocsinventory-agent.cfg` (context).

## Operating system support

- **Windows:** Version 2.x OCS Windows agent and service; version 3.x may differ. ([source](https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-Windows-Agent-2.x-on-client-computers/); first-party).
- **macOS:** Version 2.x macOS PKG, Launchd schedule, and agent configuration. ([source](https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-MacOSX-agent-on-client-computers/); first-party).
- **Linux:** Linux agent documented by project; distribution package and path vary. ([source](https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-UNIX-agent-manually-on-client-computers/); first-party).

## Network telemetry

Agents report inventory to an administrator-configured OCS server over HTTP or HTTPS; package downloads also use that deployment. The public project domain is not an agent control endpoint. Discover the tenant server URL from local agent configuration rather than applying a global domain rule.

## Signing certificates

A LOLRMM sample includes an EZ Web Enterprises Inc. signature, which does not establish the OCS project's agent signer. No universal Windows/macOS signing certificate is claimed here.

## Company and iconography

OCS Inventory NG is an open-source project; its [project site](https://ocsinventory-ng.org/) carries the current name and artwork. A single commercial publisher, founding year, and country for the whole open-source project were not established.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

Inventory can expose detailed hardware/software state, and package deployment can execute code. Review server custody, TLS configuration, agent authentication, package approval, deployment logs, data minimization, and administrator access.

**Intake evidence requests**

- Show the managed endpoint installer, exact version, signer, and update provenance.
- Document remote-access authorization, roles, session audit logs, and retention.
- Explain data collected from endpoints, transfer destinations, residency, and deletion.
- Demonstrate offboarding, agent removal, and revocation of unattended access.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:08:56Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or malware research published in the past six months was verified in this review. This is a research gap, not evidence of no abuse.

## Credits and sources

- [https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-Windows-Agent-2.x-on-client-computers/](https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-Windows-Agent-2.x-on-client-computers/) (First party)
- [https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-MacOSX-agent-on-client-computers/](https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-MacOSX-agent-on-client-computers/) (First party)
- [https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-UNIX-agent-manually-on-client-computers/](https://wiki.ocsinventory-ng.org/03.Basic-documentation/Setting-up-the-UNIX-agent-manually-on-client-computers/) (First party)
- [https://lolrmm.io/tools/ocs-inventory/](https://lolrmm.io/tools/ocs-inventory/) (Third party)
- [https://ocsinventory-ng.org/](https://ocsinventory-ng.org/) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OCS%20Inventory%20NG](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OCS%20Inventory%20NG) (Third party)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party)
