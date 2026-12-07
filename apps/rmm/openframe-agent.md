---
title: OpenFrame Agent
slug: openframe-agent
vendor: Flamingo AI, Inc.
website: https://openframe.ai/
summary: Cross-platform RMM endpoint agent coordinating inventory, scripting, and
  MeshCentral remote control.
category: rmm
supported_os:
- name: Windows
  scope: OpenFrame client service with bundled Fleet/Mesh/RMM tools.
  source: https://hub.openframe.ai/onboarding-guides/install-the-openframe-agent-on-windows
  source_party: first-party
- name: macOS
  scope: OpenFrame client install and LaunchDaemon with MeshCentral component.
  source: https://content-api.openframe.ai/onboarding-guides/install-the-openframe-agent-on-macos
  source_party: first-party
- name: Linux
  scope: First-party repository describes an openframe-client system service; installed
    path not verified.
  source: https://github.com/flamingo-stack/openframe-oss-tenant
  source_party: first-party
indicators:
  binaries:
  - value: openframe-client.exe
    role: Windows OpenFrame endpoint client
    source: https://hub.openframe.ai/onboarding-guides/install-the-openframe-agent-on-windows
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\OpenFrame\
    role: Windows OpenFrame program directory
    source: https://hub.openframe.ai/onboarding-guides/install-the-openframe-agent-on-windows
    source_party: first-party
    detect: true
  - value: C:\ProgramData\OpenFrame\
    role: Windows OpenFrame data directory
    source: https://hub.openframe.ai/onboarding-guides/install-the-openframe-agent-on-windows
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
platform_indicators:
  macOS:
    processes:
    - value: openframe-client
      role: macOS installer executable; runtime basename not separately verified
      source: https://content-api.openframe.ai/onboarding-guides/install-the-openframe-agent-on-macos
      source_party: first-party
      detect: false
    paths:
    - value: /Library/LaunchDaemons/com.openframe.client.plist
      role: macOS client LaunchDaemon
      source: https://content-api.openframe.ai/onboarding-guides/install-the-openframe-agent-on-macos
      source_party: first-party
      detect: false
    - value: /Library/Application Support/OpenFrame/meshcentral-agent/
      role: Bundled macOS remote-control component
      source: https://content-api.openframe.ai/onboarding-guides/install-the-openframe-agent-on-macos
      source_party: first-party
      detect: false
  Linux:
    processes: []
    paths: []
---

# OpenFrame Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenFrame%20Agent). No exact current endpoint-product CPE was established during this review.

## Application brief

OpenFrame combines a Rust endpoint client with Fleet, MeshCentral, and RMM functions. The client is a coordinator for several tools and can self-update; the feature set differs by deployed components and whether the management plane is hosted or self-hosted. [Client maintenance guide](https://hub.openframe.ai/onboarding-guides/managing-the-openframe-client-updates-recovery).

## Endpoint footprint

The Windows installer extracts `openframe-client.exe`, registers a service, and uses `C:\Program Files\OpenFrame` plus ProgramData. The macOS install guide names `openframe-client`, a LaunchDaemon plist, and a MeshCentral agent folder. The first-party source describes Linux service support, but exact Linux installed path/process evidence is still a gap.

**Windows executable names:** `openframe-client.exe`.  **Windows paths:** `C:\Program Files\OpenFrame\`, `C:\ProgramData\OpenFrame\` (context).  **macOS processes:** `openframe-client` (context).  **macOS paths:** `/Library/LaunchDaemons/com.openframe.client.plist` (context), `/Library/Application Support/OpenFrame/meshcentral-agent/` (context).

## Operating system support

- **Windows:** OpenFrame client service with bundled Fleet/Mesh/RMM tools. ([source](https://hub.openframe.ai/onboarding-guides/install-the-openframe-agent-on-windows); first-party).
- **macOS:** OpenFrame client install and LaunchDaemon with MeshCentral component. ([source](https://content-api.openframe.ai/onboarding-guides/install-the-openframe-agent-on-macos); first-party).
- **Linux:** First-party repository describes an openframe-client system service; installed path not verified. ([source](https://github.com/flamingo-stack/openframe-oss-tenant); first-party).

## Network telemetry

Enrollment uses a per-tenant OpenFrame server URL, organization ID, and initial key. Other bundled components may have separate connections. The shared `.openframe.ai` suffix identifies hosted tenants but is not an exact destination for a self-hosted deployment; verify endpoint configuration and process-linked DNS.

## Signing certificates

The vendor documentation and a third-party Chocolatey package describe a signed Windows client, but no current full Authenticode certificate subject/fingerprint was verified in this review. MeshCentral's signature must be reviewed separately from the OpenFrame client.

## Company and iconography

The [September 2026 Flamingo license](https://content-api.openframe.ai/terms-of-service) names Flamingo AI, Inc. as licensor and Delaware law; its copyright begins in 2025 but that is not a verified founding year. The [OpenFrame site](https://openframe.ai/) carries the current product mark.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

The combined agent can execute scripts, update bundled tools, and enable unattended remote control. Request a component inventory and SBOM, hosted/self-hosted boundary, onboarding token handling, role and session logs, code-signing/update verification, subprocessor list, data regions, and removal of bundled MeshCentral on offboarding.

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

- [https://hub.openframe.ai/onboarding-guides/install-the-openframe-agent-on-windows](https://hub.openframe.ai/onboarding-guides/install-the-openframe-agent-on-windows) (First party)
- [https://content-api.openframe.ai/onboarding-guides/install-the-openframe-agent-on-macos](https://content-api.openframe.ai/onboarding-guides/install-the-openframe-agent-on-macos) (First party)
- [https://github.com/flamingo-stack/openframe-oss-tenant](https://github.com/flamingo-stack/openframe-oss-tenant) (First party)
- [https://hub.openframe.ai/onboarding-guides/managing-the-openframe-client-updates-recovery](https://hub.openframe.ai/onboarding-guides/managing-the-openframe-client-updates-recovery) (First party)
- [https://openframe.ai/](https://openframe.ai/) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenFrame%20Agent](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenFrame%20Agent) (Third party)
