---
title: RoamRMM
slug: roamrmm
vendor: RoamRMM open-source project
website: https://github.com/Stranded92/RoamRMM
summary: Early self-hosted RMM focused on OS patching, inventory, scripts, and remote
  shell.
category: rmm
supported_os:
- name: Windows
  scope: Windows service agent cross-builds; project says real-hardware validation
    is pending.
  source: https://github.com/Stranded92/RoamRMM
  source_party: first-party
- name: Linux
  scope: Systemd/SysV agent; project reports end-to-end Linux patching validation.
  source: https://github.com/Stranded92/RoamRMM
  source_party: first-party
indicators:
  binaries:
  - value: roamrmm-agent.exe
    role: Windows RoamRMM service executable
    source: https://github.com/Stranded92/RoamRMM
    source_party: first-party
    detect: true
  paths: []
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
platform_indicators:
  Linux:
    processes:
    - value: roamrmm-agent
      role: Linux RoamRMM service executable
      source: https://github.com/Stranded92/RoamRMM
      source_party: first-party
      detect: true
    paths:
    - value: /var/lib/roamrmm
      role: Default Linux agent identity/token state directory
      source: https://github.com/Stranded92/RoamRMM
      source_party: first-party
      detect: false
---

# RoamRMM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RoamRMM). No exact current endpoint-product CPE was established during this review.

## Application brief

RoamRMM is a self-hosted open-source project with a TLS WebSocket agent, inventory, patch policies, scripts, audit history, and a remote shell. The repository calls its status an early vertical slice; Linux patching is verified by its author, while Windows functionality is implemented but not yet exercised on real Windows hardware.

## Endpoint footprint

The project distributes `roamrmm-agent` for Linux and `roamrmm-agent.exe` for Windows and installs each as a service. Linux agent state defaults to `/var/lib/roamrmm`; installation directory can be chosen by the deployment script. macOS is explicitly unsupported by the current project. No signed MSI is currently provided.

**Windows executable names:** `roamrmm-agent.exe`.  **Linux processes:** `roamrmm-agent`.  **Linux paths:** `/var/lib/roamrmm` (context).

## Operating system support

- **Windows:** Windows service agent cross-builds; project says real-hardware validation is pending. ([source](https://github.com/Stranded92/RoamRMM); first-party).
- **Linux:** Systemd/SysV agent; project reports end-to-end Linux patching validation. ([source](https://github.com/Stranded92/RoamRMM); first-party).

## Network telemetry

Agents dial outbound WSS to the operator-configured server, with default development endpoint `wss://localhost:8080/ws`. There is no universal cloud hostname; correlate the agent process with the approved server URL and pinned TLS certificate.

## Signing certificates

The README says there is no signed Windows MSI package yet. This is not a verified observation that every agent build is unsigned; no code-signing certificate was established.

## Company and iconography

The [RoamRMM repository](https://github.com/Stranded92/RoamRMM) carries the open-source project's identity. A legal publisher, founding year, and country were not established; avoid treating the author's GitHub handle as a registered company.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

The current project documents admin-only scripts and remote root shell without script signatures or multi-party approval, and Windows remains unverified on real hardware. Treat these as deployment-maturity issues to test; require server hardening, role scoping, audit retention, signed build provenance, enrollment-token rotation, and a pilot before broad rollout.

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

- [https://github.com/Stranded92/RoamRMM](https://github.com/Stranded92/RoamRMM) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RoamRMM](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RoamRMM) (Third party)
