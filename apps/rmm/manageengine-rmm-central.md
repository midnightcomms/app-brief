---
title: ManageEngine RMM Central
slug: manageengine-rmm-central
summary: MSP remote monitoring platform using a product-scoped Endpoint Central agent installation.
vendor: Zoho Corporation
website: https://www.manageengine.com/remote-monitoring-management/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:38:49Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ManageEngine%20RMM%20Central
  scope_note: An NVD keyword search returned no exact product CPE during this review. This does not establish that
    the product has no CVEs; review vendor advisories and later NVD enrichment.
cve_snapshot:
  checked_utc: '2026-12-07T13:38:49Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
supported_os:
- name: Windows
  scope: RMM Central agent installed as a managed endpoint service.
  source: https://www.manageengine.com/remote-monitoring-management/agent-installation.html
  source_party: first-party
- name: macOS
  scope: RMM Central agent package deployed for Mac devices; process identity needs separate confirmation.
  source: https://www.manageengine.com/remote-monitoring-management/agent-installation.html
  source_party: first-party
- name: Linux
  scope: RMM Central agent package deployed for Linux devices; process identity needs separate confirmation.
  source: https://www.manageengine.com/remote-monitoring-management/agent-installation.html
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: dcagentservice.exe
    role: Shared ManageEngine endpoint agent service image; pair with the RMM Central install root.
    source: https://www.manageengine.com/products/desktop-central/help/device-onboarding/agent-footprint.html
    source_party: first-party
  - value: dcondemand.exe
    role: On-demand agent task process, shared with Endpoint Central.
    source: https://www.manageengine.com/products/desktop-central/help/device-onboarding/agent-footprint.html
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\RMMCentral_Agent\bin
    role: RMM Central-specific Windows agent install root from vendor troubleshooting.
    source: https://www.manageengine.com/remote-monitoring-management/kb/desktop_configuration_status.html
    source_party: first-party
  domains: []
  certificates: []
windows_process_path_guard: true
---

# ManageEngine RMM Central

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ManageEngine%20RMM%20Central). An NVD keyword search returned no exact product CPE during this review. This does not establish that the product has no CVEs; review vendor advisories and later NVD enrichment.

## Application brief

RMM Central deploys an agent to MSP-managed computers and uses a central server for inventory, configurations, patching and remote support. Its vendor installation guide explicitly describes Windows, Mac and Linux agent packages; the Windows package is named `DesktopCentralAgent.msi` in deployment examples. The running `dcagentservice.exe` image is shared with related ManageEngine endpoint products, so the RMM Central directory is essential for product attribution.

## Endpoint footprint

**Windows processes and executables**

- `dcagentservice.exe` — Shared ManageEngine endpoint agent service image; pair with the RMM Central install root. ([first party](https://www.manageengine.com/products/desktop-central/help/device-onboarding/agent-footprint.html)).
- `dcondemand.exe` — On-demand agent task process, shared with Endpoint Central. ([first party](https://www.manageengine.com/products/desktop-central/help/device-onboarding/agent-footprint.html)); context only.

**Windows folders and paths**

- `C:\Program Files\RMMCentral_Agent\bin` — RMM Central-specific Windows agent install root from vendor troubleshooting. ([first party](https://www.manageengine.com/remote-monitoring-management/kb/desktop_configuration_status.html)).

A process-name-only match for `dcagentservice.exe` cannot distinguish RMM Central from Endpoint Central or Endpoint Central MSP. The path guard narrows the presence hunt to the RMM Central install root. Vendor docs show a `cfgupdate` utility in that folder, but do not establish its executable extension in this review; it is not used as a process indicator.

The vendor lists macOS and Linux management agents, but the reviewed RMM Central material does not identify a product-specific Mac or Linux image path. Those OS detections remain a research gap.

## Operating system support

- **Windows:** RMM Central agent installed as a managed endpoint service. ([first party](https://www.manageengine.com/remote-monitoring-management/agent-installation.html)).
- **macOS:** RMM Central agent package deployed for Mac devices; process identity needs separate confirmation. ([first party](https://www.manageengine.com/remote-monitoring-management/agent-installation.html)).
- **Linux:** RMM Central agent package deployed for Linux devices; process identity needs separate confirmation. ([first party](https://www.manageengine.com/remote-monitoring-management/agent-installation.html)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

The RMM Central agent contacts a customer-selected central server or distribution server. Vendor troubleshooting cites 8090/8091 as server-side HTTP/HTTPS defaults for some deployments, but hostname and transport are configurable. No universal service FQDN is asserted; join agent process/path to approved server enrollment and server certificates.

## Signing certificates

No current RMM Central-specific agent signer or leaf certificate was verified. Shared ManageEngine executables may be signed, but the signer alone would not distinguish this product from its sibling offerings. Inspect the installed agent file signature and signed MSI supplied to the tenant.

## Company and iconography

ManageEngine is a Zoho Corporation product line. Zoho traces its origin to 1996 in India; RMM Central uses ManageEngine’s multicolor product iconography and its own console branding. The same publisher offers Endpoint Central, so vendor name and executable names should not be treated as unique product identifiers.

## Analyst notes

Check the agent’s directory, server registration, agent package name, service creation event and console tenant before assigning RMM Central presence. A legitimate MSP deployment can generate remote-control and script activity; a newly enrolled agent under an unexpected account merits review. Separate server and distribution-server processes from endpoint agent detections.

## TPRM intake considerations

Request evidence of MSP tenant isolation, remote action approval, privileged role assignment, MFA/SSO, patch and script signing, distribution-server trust, customer-data scope and residency. Determine whether Zoho or the MSP can initiate sessions, how audit logs are exported, how agents are updated, and how tenant certificates, credentials and endpoint agents are removed on termination.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:38:49Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research story published in the past six months was verified in this review. This is a research gap, not evidence of no abuse or vulnerabilities.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/manageengine-rmm-central/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [RMM Central agent installation](https://www.manageengine.com/remote-monitoring-management/agent-installation.html) (first party)
- [RMM Central configuration troubleshooting](https://www.manageengine.com/remote-monitoring-management/kb/desktop_configuration_status.html) (first party)
- [ManageEngine shared agent process footprint](https://www.manageengine.com/products/desktop-central/help/device-onboarding/agent-footprint.html) (first party)
- [Zoho company history](https://www.zoho.com/blog/general/25-years-of-zoho.html) (first party)
