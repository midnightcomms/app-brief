---
title: JumpCloud Agent
slug: jumpcloud-agent
summary: Cross-platform device and identity-management agent with remote policy and command capability.
vendor: JumpCloud Inc.
website: https://jumpcloud.com/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:38:49Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=JumpCloud%20Agent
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
  scope: JumpCloud Agent service on managed Windows devices.
  source: https://jumpcloud.com/support/stop-start-or-restart-the-agent
  source_party: first-party
- name: macOS
  scope: JumpCloud Agent LaunchDaemon and /opt/jc binary layout.
  source: https://jumpcloud.com/support/stop-start-or-restart-the-agent
  source_party: first-party
- name: Linux
  scope: JumpCloud `jcagent` service and /opt/jc binary layout.
  source: https://jumpcloud.com/support/stop-start-or-restart-the-agent
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: jumpcloud-agent.exe
    role: Windows JumpCloud agent service image.
    source: https://jumpcloud.com/support/verify-jumpcloud-executables
    source_party: first-party
  paths:
  - value: C:\Program Files\JumpCloud\jumpcloud-agent.exe
    role: Vendor documented Windows agent path.
    source: https://jumpcloud.com/support/verify-jumpcloud-executables
    source_party: first-party
  - value: C:\Program Files\JumpCloud\jumpcloud-user-agent\jumpcloud-user-agent.exe
    role: Optional user-context Device Trust helper, separate from core agent.
    source: https://www.jumpcloud.com/support/agent-compatibility-system-requirements-and-impacts
    source_party: first-party
    detect: false
  domains:
  - value: device-cert.jumpcloud.com
    role: Device Trust certificate endpoint; component-specific and not core agent proof.
    source: https://www.jumpcloud.com/support/agent-compatibility-system-requirements-and-impacts
    source_party: first-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: jumpcloud-agent
      role: macOS agent image launched by vendor LaunchDaemon.
      source: https://jumpcloud.com/support/stop-start-or-restart-the-agent
      source_party: first-party
    paths:
    - value: /opt/jc/bin/jumpcloud-agent
      role: Vendor-documented macOS agent binary path.
      source: https://jumpcloud.com/support/stop-start-or-restart-the-agent
      source_party: first-party
  Linux:
    processes:
    - value: jumpcloud-agent
      role: Linux agent under the jcagent service.
      source: https://jumpcloud.com/support/stop-start-or-restart-the-agent
      source_party: first-party
    - value: agent-monitor
      role: Linux watchdog for the agent.
      source: https://jumpcloud.com/support/stop-start-or-restart-the-agent
      source_party: first-party
      detect: false
    paths:
    - value: /opt/jc/bin/jumpcloud-agent
      role: Vendor-documented Linux agent binary path.
      source: https://jumpcloud.com/support/stop-start-or-restart-the-agent
      source_party: first-party
windows_process_path_guard: true
---

# JumpCloud Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=JumpCloud%20Agent). An NVD keyword search returned no exact product CPE during this review. This does not establish that the product has no CVEs; review vendor advisories and later NVD enrichment.

## Application brief

JumpCloud places a device agent on Windows, macOS and Linux systems to apply directory identity, policy and device-management actions. The vendor describes `jumpcloud-agent` as the core process and documents distinct service wrappers on each OS. Remote command execution and device control make it relevant to RMM hunting, although it also functions as an identity platform; the Windows user-agent and browser Device Trust components are separate from the core service.

## Endpoint footprint

**Windows processes and executables**

- `jumpcloud-agent.exe` — Windows JumpCloud agent service image. ([first party](https://jumpcloud.com/support/verify-jumpcloud-executables)).

**Windows folders and paths**

- `C:\Program Files\JumpCloud\jumpcloud-agent.exe` — Vendor documented Windows agent path. ([first party](https://jumpcloud.com/support/verify-jumpcloud-executables)).
- `C:\Program Files\JumpCloud\jumpcloud-user-agent\jumpcloud-user-agent.exe` — Optional user-context Device Trust helper, separate from core agent. ([first party](https://www.jumpcloud.com/support/agent-compatibility-system-requirements-and-impacts)); context only.

**macOS process names**

- `jumpcloud-agent` — macOS agent image launched by vendor LaunchDaemon. ([first party](https://jumpcloud.com/support/stop-start-or-restart-the-agent)).

**macOS executable paths and folders**

- `/opt/jc/bin/jumpcloud-agent` — Vendor-documented macOS agent binary path. ([first party](https://jumpcloud.com/support/stop-start-or-restart-the-agent)).

**Linux process names**

- `jumpcloud-agent` — Linux agent under the jcagent service. ([first party](https://jumpcloud.com/support/stop-start-or-restart-the-agent)).
- `agent-monitor` — Linux watchdog for the agent. ([first party](https://jumpcloud.com/support/stop-start-or-restart-the-agent)); context only.

**Linux executable paths and folders**

- `/opt/jc/bin/jumpcloud-agent` — Vendor-documented Linux agent binary path. ([first party](https://jumpcloud.com/support/stop-start-or-restart-the-agent)).

The core Windows process is path guarded under Program Files; on Unix-like systems the official service guide shows `/opt/jc/bin/jumpcloud-agent`. The Windows Device Trust user-agent and Linux watchdog are context only so a helper alone does not establish core enrollment. Check the `jcagent.conf` identity and service state when validating installation.

## Operating system support

- **Windows:** JumpCloud Agent service on managed Windows devices. ([first party](https://jumpcloud.com/support/stop-start-or-restart-the-agent)).
- **macOS:** JumpCloud Agent LaunchDaemon and /opt/jc binary layout. ([first party](https://jumpcloud.com/support/stop-start-or-restart-the-agent)).
- **Linux:** JumpCloud `jcagent` service and /opt/jc binary layout. ([first party](https://jumpcloud.com/support/stop-start-or-restart-the-agent)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

Agent communication is tenant and function dependent. `device-cert.jumpcloud.com` is documented for Device Trust certificate use and is not a universal agent heartbeat. Correlate observed agent process/network activity with the authorized JumpCloud organization, policy enrollment and mTLS client certificate.

**Reviewed hostname leads**

- `device-cert.jumpcloud.com` — Device Trust certificate endpoint; component-specific and not core agent proof. ([first party](https://www.jumpcloud.com/support/agent-compatibility-system-requirements-and-impacts)); context only.

## Signing certificates

LOLRMM reports **JumpCloud Inc** as signer for sampled Windows files. The vendor also documents how to verify Windows Authenticode and macOS Developer ID signatures, but this brief does not pin a reusable leaf certificate fingerprint. Validate the specific local binary and certificate chain before trusting its signer.

## Company and iconography

JumpCloud Inc. publishes the cross-platform cloud directory and device-management platform. Its official site carries the cloud logo and product iconography. The exact founding year and country of incorporation will be recorded from separately verified corporate evidence; the product website alone does not prove them.

## Analyst notes

A legitimate JumpCloud agent usually persists as a service or LaunchDaemon and carries a device identity. Review new enrollment, certificate rotation or forced reregistration, admin role changes and remote commands. The user-agent can appear without proving the full device-management agent is healthy; avoid equating a generic JumpCloud website visit with enrollment.

## TPRM intake considerations

Request directory/agent trust architecture, tenant RBAC and MFA, command execution approvals, privileged local account handling, device-certificate lifecycle, audit export and retention, data-residency choices, update signing and offboarding. Assess whether JumpCloud admins can run code on endpoints and how break-glass access and device unenrollment are controlled.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:38:49Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research story published in the past six months was verified in this review. This is a research gap, not evidence of no abuse or vulnerabilities.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/jump-cloud/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [JumpCloud agent compatibility and install layout](https://www.jumpcloud.com/support/agent-compatibility-system-requirements-and-impacts) (first party)
- [JumpCloud agent service processes](https://jumpcloud.com/support/stop-start-or-restart-the-agent) (first party)
- [JumpCloud executable signature verification](https://jumpcloud.com/support/verify-jumpcloud-executables) (first party)
- [JumpCloud device identity lifecycle](https://jumpcloud.com/support/troubleshoot-force-the-agent-to-reregister) (first party)
