---
title: BreezeRMM
slug: breezermm
vendor: Lantern Ops, LLC
website: https://breezermm.com/
summary: Self-hosted remote monitoring and management with endpoint agents, scripts, patching and remote
  sessions.
category: rmm
supported_os:
- name: Windows
  scope: Windows 10 and Server 2016 or later agent service.
  source: https://docs.breezermm.com/agents/installation/
  source_party: first-party
- name: macOS
  scope: Signed or tenant-managed package with macOS agent service.
  source: https://docs.breezermm.com/agents/advanced-install/
  source_party: first-party
- name: Linux
  scope: Linux agent service and systemd install.
  source: https://docs.breezermm.com/agents/advanced-install/
  source_party: first-party
indicators:
  binaries:
  - value: breeze-agent.exe
    role: Windows service image from current advanced installation guide.
    source: https://docs.breezermm.com/agents/advanced-install/
    source_party: first-party
  paths:
  - value: C:\Program Files\Breeze\breeze-agent.exe
    role: Documented Windows manual installation path.
    source: https://docs.breezermm.com/agents/advanced-install/
    source_party: first-party
  - value: C:\ProgramData\Breeze\agent.yaml
    role: Local agent configuration; context only.
    source: https://docs.breezermm.com/agents/installation/
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: breeze-agent
      role: macOS agent process name in advanced installation guide.
      source: https://docs.breezermm.com/agents/advanced-install/
      source_party: first-party
    paths:
    - value: /Library/Breeze/bin/breeze-agent
      role: Manual service-install runtime image; pkg path may differ.
      source: https://docs.breezermm.com/agents/advanced-install/
      source_party: first-party
  Linux:
    processes:
    - value: breeze-agent
      role: Linux agent process name in advanced installation guide.
      source: https://docs.breezermm.com/agents/advanced-install/
      source_party: first-party
    paths:
    - value: /usr/local/bin/breeze-agent
      role: Manual installation binary.
      source: https://docs.breezermm.com/agents/advanced-install/
      source_party: first-party
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# BreezeRMM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=breezermm). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

BreezeRMM is a self-hosted RMM stack with agent enrollment, health telemetry, remote access, scripting, patching, software inventory and policies. The control plane is hosted by the operator. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

Current vendor documentation names `breeze-agent.exe` at `C:\Program Files\Breeze\breeze-agent.exe` for Windows. Linux uses `/usr/local/bin/breeze-agent`. A macOS manual install stages at `/usr/local/bin/breeze-agent` then runs from `/Library/Breeze/bin/breeze-agent`; package installs may choose another runtime path. Older LOLRMM sample names belong to an earlier branding and are not mixed into current detections.

## Operating system support

Windows: Windows 10 and Server 2016 or later agent service.; macOS: Signed or tenant-managed package with macOS agent service.; Linux: Linux agent service and systemd install.

## Network telemetry

Enrollment uses the operator-provided `SERVER_URL` and a key/secret pair. The agent validates that server certificate; there is no fixed cloud domain shared by every BreezeRMM tenant. Investigate unknown hostnames against local `agent.yaml` and enrollment records.

## Signing certificates

Vendor documentation describes self-signing and customer package signing. A stable public signer for every Windows build is not established, so no certificate rule is published.

## Company and iconography

The terms identify Lantern Ops, LLC, a Colorado US entity, as contracting party. A reliable incorporation year was not found. The official BreezeRMM site supplies its current breeze/swirl visual mark and dark blue brand treatment.

## Analyst notes

An enrollment key plus agent execution can grant remote scripts and sessions. Check the actual server URL, issuer of the enrollment secret, agent service install time and administrator actions. Self-hosting changes who controls logs and patch cadence.

## TPRM intake considerations

Request hosting and backups, TLS CA handling, key creation/expiry and revocation, technician SSO/MFA, tenant boundaries, script approval, remote consent, audit retention, package signing responsibility, vulnerability response and offboarding.

**Intake evidence requests**

- Which operator hosts the BreezeRMM server and CA used for agent TLS trust?
- How are enrollment keys and secrets issued, rotated and tied to the approved tenant?
- Show script/remote-session approvals, logs and retention for managed devices.
- Who signs agent packages and how are agents unenrolled at termination?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Credits and sources

- [BreezeRMM agent install](https://docs.breezermm.com/agents/advanced-install/) (First Party)
- [BreezeRMM terms](https://www.breezermm.com/legal/terms-of-service/) (First Party)
- [LOLRMM BreezeRMM record](https://lolrmm.io/tools/breezermm/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
