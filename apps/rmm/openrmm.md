---
title: OpenRMM
slug: openrmm
vendor: OpenRMM project
website: https://github.com/openrmm-project/openrmm
summary: Self-hosted RMM with a signed-update agent for Windows, macOS, and Linux
  endpoints.
category: rmm
supported_os:
- name: Windows
  scope: Agent service and ProgramData state/install directory.
  source: https://docs.openrmm.io/run-from-source/
  source_party: first-party
- name: macOS
  scope: Root-owned agent installation in libexec and enrollment state under /etc.
  source: https://docs.openrmm.io/run-from-source/
  source_party: first-party
- name: Linux
  scope: Agent executable under /usr/local/bin and enrollment state under /etc.
  source: https://docs.openrmm.io/run-from-source/
  source_party: first-party
indicators:
  binaries:
  - value: rmm-agent.exe
    role: Windows OpenRMM agent service executable
    source: https://docs.openrmm.io/run-from-source/
    source_party: first-party
    detect: true
  paths:
  - value: C:\ProgramData\rmm-agent\
    role: Windows agent install and enrollment state directory
    source: https://docs.openrmm.io/run-from-source/
    source_party: first-party
    detect: true
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
platform_indicators:
  macOS:
    processes:
    - value: rmm-agent
      role: macOS OpenRMM service executable
      source: https://docs.openrmm.io/run-from-source/
      source_party: first-party
      detect: true
    paths:
    - value: /usr/local/libexec/openrmm/
      role: macOS root-owned agent directory
      source: https://docs.openrmm.io/run-from-source/
      source_party: first-party
      detect: true
  Linux:
    processes:
    - value: rmm-agent
      role: Linux OpenRMM service executable
      source: https://docs.openrmm.io/run-from-source/
      source_party: first-party
      detect: true
    paths:
    - value: /usr/local/bin/rmm-agent
      role: Linux agent executable
      source: https://docs.openrmm.io/run-from-source/
      source_party: first-party
      detect: true
---

# OpenRMM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenRMM). No exact current endpoint-product CPE was established during this review.

## Application brief

OpenRMM operates a self-hosted management console and endpoint agent for fleet enrollment, telemetry, remote access, and updates. Its deployment guide describes agent ownership checks, signed artifact manifests, self-update, service installation, and removal behavior. The project is distinct from other similarly named openRMM repositories.

## Endpoint footprint

The current project guide places the Windows agent under `C:\ProgramData\rmm-agent`, Linux executable at `/usr/local/bin/rmm-agent`, and macOS agent under `/usr/local/libexec/openrmm/`. Enrollment state remains under `/etc/rmm-agent` on Unix and ProgramData on Windows; uninstall without state deletion can retain enrollment. Compare the service owner and exact package version.

**Windows executable names:** `rmm-agent.exe`.  **Windows paths:** `C:\ProgramData\rmm-agent\`.  **macOS processes:** `rmm-agent`.  **macOS paths:** `/usr/local/libexec/openrmm/`.  **Linux processes:** `rmm-agent`.  **Linux paths:** `/usr/local/bin/rmm-agent`.

## Operating system support

- **Windows:** Agent service and ProgramData state/install directory. ([source](https://docs.openrmm.io/run-from-source/); first-party).
- **macOS:** Root-owned agent installation in libexec and enrollment state under /etc. ([source](https://docs.openrmm.io/run-from-source/); first-party).
- **Linux:** Agent executable under /usr/local/bin and enrollment state under /etc. ([source](https://docs.openrmm.io/run-from-source/); first-party).

## Network telemetry

Agents connect to an operator-configured OpenRMM server and periodically HEAD `/dl/rmm-agent-<os>-<arch>` for updates. The examples in the guide use placeholder or local server names, so there is no universal management domain. Record the tenant's server URL and pinned update key.

## Signing certificates

The project documents detached Ed25519 signatures for agent downloads and updates. Those are artifact-signature controls, not an Authenticode certificate subject; no universal Windows code-signing certificate was verified.

## Company and iconography

The [OpenRMM repository](https://github.com/openrmm-project/openrmm) identifies this open-source project and its branding. A corporate publisher, founding year, and country were not established.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

The agent supports privileged remote administration and self-update. Review who controls the update signing key, endpoint enrollment tokens, TLS, remote-session permissions, audit retention, service permissions, and offboarding with token revocation.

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

- [https://docs.openrmm.io/run-from-source/](https://docs.openrmm.io/run-from-source/) (First party)
- [https://github.com/openrmm-project/openrmm](https://github.com/openrmm-project/openrmm) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenRMM](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenRMM) (Third party)
