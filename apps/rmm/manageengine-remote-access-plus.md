---
title: ManageEngine Remote Access Plus
slug: manageengine-remote-access-plus
vendor: Zoho Corporation
website: https://www.manageengine.com/remote-desktop-management/
summary: Cross-platform remote troubleshooting product with separate console and managed
  endpoint agents.
category: rmm
supported_os:
- name: Windows
  scope: Remote Access Plus agent EXE or MSI installed on target endpoint.
  source: https://www.manageengine.com/remote-desktop-management/help/agent-installation.html
  source_party: first-party
- name: macOS
  scope: UEMS_MacAgent.pkg from product console; installed basename unresolved.
  source: https://www.manageengine.com/remote-desktop-management/help/agent-installation.html
  source_party: first-party
- name: Linux
  scope: UEMS_LinuxAgent.bin installer and default /usr/local/uemsagent tree.
  source: https://www.manageengine.com/remote-desktop-management/help/agent-installation.html
  source_party: first-party
indicators:
  binaries:
  - value: DCAgent.exe
    role: Cloud Remote Access Plus Windows agent download/installer; shared UEMS family,
      confirm tenant
    source: https://www.manageengine.com/remote-desktop-management/help/device-onboarding/agent-installation.html
    source_party: first-party
    detect: true
  - value: LocalOffice_Agent.exe
    role: On-premises example Windows installer name; tenant-derived
    source: https://www.manageengine.com/remote-desktop-management/help/agent-installation.html
    source_party: first-party
    detect: false
  paths: []
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
platform_indicators:
  Linux:
    processes:
    - value: UEMS_LinuxAgent.bin
      role: Linux agent installer, not the persistent daemon
      source: https://www.manageengine.com/remote-desktop-management/help/agent-installation.html
      source_party: first-party
      detect: false
    paths:
    - value: /usr/local/uemsagent
      role: Default Linux installed agent directory
      source: https://www.manageengine.com/remote-desktop-management/help/agent-installation.html
      source_party: first-party
      detect: false
  macOS:
    processes: []
    paths: []
---

# ManageEngine Remote Access Plus

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ManageEngine%20Remote%20Access%20Plus). No exact current endpoint-product CPE was established during this review.

## Application brief

Remote Access Plus is ManageEngine's remote-troubleshooting product. Its console deploys or provides an endpoint agent to Windows, macOS, and Linux, then permits screen control and diagnostic tools. The vendor uses UEMS/Endpoint Central package naming across products; a UEMS agent alone does not establish a Remote Access Plus license or tenant.

## Endpoint footprint

The product guide identifies Windows agent EXE installation, `UEMS_MacAgent.pkg` with `serverinfo.plist`, and `UEMS_LinuxAgent.bin` with a default `/usr/local/uemsagent` tree. The cloud guide names downloaded `DCAgent.exe`. The DCAgent KQL is an installer download lead shared by the UEMS family; it is not proof of a Remote Access Plus tenant. Current installed Windows and macOS process basenames require a tenant sample.

**Windows executable names:** `DCAgent.exe`, `LocalOffice_Agent.exe` (context).  **Linux processes:** `UEMS_LinuxAgent.bin` (context).  **Linux paths:** `/usr/local/uemsagent` (context).

## Operating system support

- **Windows:** Remote Access Plus agent EXE or MSI installed on target endpoint. ([source](https://www.manageengine.com/remote-desktop-management/help/agent-installation.html); first-party).
- **macOS:** UEMS_MacAgent.pkg from product console; installed basename unresolved. ([source](https://www.manageengine.com/remote-desktop-management/help/agent-installation.html); first-party).
- **Linux:** UEMS_LinuxAgent.bin installer and default /usr/local/uemsagent tree. ([source](https://www.manageengine.com/remote-desktop-management/help/agent-installation.html); first-party).

## Network telemetry

The product follows a client-server model. An on-premises agent connects to the configured Remote Access Plus server IP; cloud tenants use region-dependent ManageEngine endpoints. The vendor allows HTTPS configuration. Correlate observed agent process and tenant server, not generic ManageEngine domains.

## Signing certificates

No product-specific current agent certificate was verified. The shared UEMS package family and varying tenant downloads make a universal signer fingerprint inappropriate until a release sample is checked.

## Company and iconography

ManageEngine is an enterprise IT management division of [Zoho Corporation](https://www.manageengine.com/in/makeinindia/), which dates its origins to 1996 in Chennai, India. The [Remote Access Plus site](https://www.manageengine.com/remote-desktop-management/) supplies product branding and artwork.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

Remote Access Plus may require administrator credentials to push agents and can grant broad troubleshooting control. Ask for hosting model, regional relay endpoints, credential handling for Mac/Linux deployment, session consent, technician roles, logs, and whether an Endpoint Central/UEMS shared agent is already present.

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

- [https://www.manageengine.com/remote-desktop-management/help/agent-installation.html](https://www.manageengine.com/remote-desktop-management/help/agent-installation.html) (First party)
- [https://www.manageengine.com/remote-desktop-management/help/device-onboarding/agent-installation.html](https://www.manageengine.com/remote-desktop-management/help/device-onboarding/agent-installation.html) (First party)
- [https://www.manageengine.com/remote-desktop-management/help/agent-settings.html](https://www.manageengine.com/remote-desktop-management/help/agent-settings.html) (First party)
- [https://www.manageengine.com/remote-desktop-management/](https://www.manageengine.com/remote-desktop-management/) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ManageEngine%20Remote%20Access%20Plus](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ManageEngine%20Remote%20Access%20Plus) (Third party)
