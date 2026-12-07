---
title: InvGate Asset Management
slug: invgate-assets
category: rmm
summary: IT asset inventory agent with software deployment and optional remote support
  functions.
vendor: InvGate
website: https://invgate.com/asset-management/
supported_os:
- name: Windows
  scope: InvGate Asset Management agent and optional remote-desktop/deployment helpers;
    legacy InvGate.net client path reviewed.
  source: https://blog.invgate.com/invgate-asset-management-agent
  source_party: first-party
- name: macOS
  scope: InvGate Asset Management inventory agent; exact resident process/path not
    verified.
  source: https://blog.invgate.com/invgate-asset-management-agent
  source_party: first-party
- name: Linux
  scope: InvGate Asset Management inventory agent; exact resident process/path not
    verified.
  source: https://blog.invgate.com/invgate-asset-management-agent
  source_party: first-party
indicators:
  binaries:
  - value: InvGate-ED.exe
    role: InvGate Assets Client Windows service executable.
    source: https://www.shouldiremoveit.com/InvGate-Assets-Client-35975-program.aspx
    source_party: third-party
  - value: InvGateAssetsRD.exe
    role: Remote desktop helper within Windows client installation.
    source: https://lolrmm.io/tools/invgate/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\Inventec\InvGate.net Client\InvGate-ED.exe
    role: Legacy Windows asset-client service image.
    source: https://www.shouldiremoveit.com/InvGate-Assets-Client-35975-program.aspx
    source_party: third-party
  - value: C:\Program Files (x86)\Inventec\InvGate.net Client\files\InvGateAssetsRD.exe
    role: Remote-desktop helper in a reviewed build; context only.
    source: https://lolrmm.io/tools/invgate/
    source_party: third-party
    detect: false
  domains:
  - value: releases.invgate.com
    role: Agent release distribution host; context only, not a verified agent check-in
      destination.
    source: https://lolrmm.io/tools/invgate/
    source_party: third-party
    detect: false
  - value: instances-info.invgate.com
    role: Product service, relay, or distribution host; pair with endpoint process
      and approved tenant.
    source: https://lolrmm.io/tools/invgate/
    source_party: third-party
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:08:44Z'
---

# InvGate Asset Management

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=InvGate%20Asset%20Management). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

InvGate Asset Management inventories hardware and software through endpoint agents and network discovery. Its console can deploy software and initiate remote assistance, which makes the installed client a management foothold. The asset agent should not be conflated with the separately branded InvGate Service Management web portal. [InvGate](https://invgate.com/asset-management/) publishes the product; [LOLRMM](https://lolrmm.io/tools/invgate/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `InvGate-ED.exe` — InvGate Assets Client Windows service executable. ([third party](https://www.shouldiremoveit.com/InvGate-Assets-Client-35975-program.aspx))
- `InvGateAssetsRD.exe` — Remote desktop helper within Windows client installation. ([third party](https://lolrmm.io/tools/invgate/))

**Windows folders and paths**

- `C:\Program Files (x86)\Inventec\InvGate.net Client\InvGate-ED.exe` — Legacy Windows asset-client service image. ([third party](https://www.shouldiremoveit.com/InvGate-Assets-Client-35975-program.aspx))
- `C:\Program Files (x86)\Inventec\InvGate.net Client\files\InvGateAssetsRD.exe` — Remote-desktop helper in a reviewed build; context only. ([third party](https://lolrmm.io/tools/invgate/))

**macOS evidence gap.** The publisher supports macOS, but this review did not establish a stable, product-specific resident executable or folder path for that OS. No macOS process/path detection is generated.

**Linux evidence gap.** The publisher supports Linux, but this review did not establish a stable, product-specific resident executable or folder path for that OS. No Linux process/path detection is generated.

## Operating system support

**Windows**, **macOS**, **Linux** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

SaaS customers use tenant-specific InvGate endpoints. LOLRMM lists releases.invgate.com for distribution and instances-info.invgate.com for tenant discovery, but a generic visit to invgate.com is not proof of the asset agent. Correlate InvGate-ED.exe traffic with the assigned tenant and deployment policy.

**Reviewed hostname leads**

- `releases.invgate.com` — Agent release distribution host; context only, not a verified agent check-in destination. ([third party](https://lolrmm.io/tools/invgate/))
- `instances-info.invgate.com` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/invgate/))

## Signing certificates

No product-specific signer name or complete leaf certificate was established. Confirm Authenticode or platform code-signing metadata on the installed build before creating signer-based rules.

## Company and iconography

InvGate began in Buenos Aires, Argentina, in 2009 according to its company history. The current product is branded InvGate Asset Management; older Windows client artifacts retain the Inventec/InvGate.net naming. The official product page provides current blue InvGate iconography.

## Analyst notes

The specific Windows path represents a legacy client build. New deployments may change branding and directory structure. The publisher documents macOS and Linux agents, but their current resident executable and install paths were not verified; do not project the Windows indicators onto those systems.

## TPRM intake considerations

Ask which inventory fields are collected, whether personal data or software usage is captured, who can deploy scripts/packages or start remote sessions, approval and audit controls, tenant SSO/MFA, retention, hosting region, API access, patch cadence, and uninstall/offboarding procedures.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:59:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [LOLRMM InvGate Asset Management record](https://lolrmm.io/tools/invgate/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [InvGate agent overview](https://blog.invgate.com/invgate-asset-management-agent) (first party)
- [InvGate origin](https://blog.invgate.com/invgate-enters-a-new-era) (first party)
- [Windows client listing](https://www.shouldiremoveit.com/InvGate-Assets-Client-35975-program.aspx) (third party)
