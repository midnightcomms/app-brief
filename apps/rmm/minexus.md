---
title: Minexus
slug: minexus
vendor: Minexus open-source project
website: https://github.com/arhuman/minexus
summary: Self-hosted Nexus server and Minion agent for inventory, remote shell, and
  file management.
category: rmm
supported_os:
- name: Linux
  scope: Documented Minion agent with optional systemd installer.
  source: https://github.com/arhuman/minexus/blob/fe9174c5f3807b1f56fb772d3725b10a34552f37/internal/web/webroot/templates/install_minion.sh
  source_party: first-party
- name: Windows
  scope: Project documentation claims Windows Minion agent, but no release asset or
    path was validated.
  source: https://github.com/arhuman/minexus/blob/fe9174c5f3807b1f56fb772d3725b10a34552f37/README.md
  source_party: first-party
- name: macOS
  scope: Project documentation claims macOS Minion agent, but no installed path was
    validated.
  source: https://github.com/arhuman/minexus/blob/fe9174c5f3807b1f56fb772d3725b10a34552f37/README.md
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
platform_indicators:
  Linux:
    processes:
    - value: minion
      role: Linux Minion agent service executable
      source: https://github.com/arhuman/minexus/blob/fe9174c5f3807b1f56fb772d3725b10a34552f37/internal/web/webroot/templates/install_minion.sh
      source_party: first-party
      detect: true
    paths:
    - value: /etc/systemd/system/minion.service
      role: Optional Linux service unit
      source: https://github.com/arhuman/minexus/blob/fe9174c5f3807b1f56fb772d3725b10a34552f37/internal/web/webroot/templates/install_minion.sh
      source_party: first-party
      detect: false
  macOS:
    processes: []
    paths: []
---

# Minexus

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Minexus). No exact current endpoint-product CPE was established during this review.

## Application brief

Minexus is an open-source, self-hosted remote-management stack. The Nexus server and Console manage a Minion endpoint agent for inventory, heartbeat, remote shell, and file operations. The cited source is pinned to the reviewed commit so these facts remain build scoped.

## Endpoint footprint

The Linux installer creates `/etc/systemd/system/minion.service` and starts a `minion` binary from an operator-selected location; no universal executable path should be assumed. Windows and macOS are named in project documentation, but current downloadable package names and installed paths were not verified.

**Linux processes:** `minion`.  **Linux paths:** `/etc/systemd/system/minion.service` (context).

## Operating system support

- **Linux:** Documented Minion agent with optional systemd installer. ([source](https://github.com/arhuman/minexus/blob/fe9174c5f3807b1f56fb772d3725b10a34552f37/internal/web/webroot/templates/install_minion.sh); first-party).
- **Windows:** Project documentation claims Windows Minion agent, but no release asset or path was validated. ([source](https://github.com/arhuman/minexus/blob/fe9174c5f3807b1f56fb772d3725b10a34552f37/README.md); first-party).
- **macOS:** Project documentation claims macOS Minion agent, but no installed path was validated. ([source](https://github.com/arhuman/minexus/blob/fe9174c5f3807b1f56fb772d3725b10a34552f37/README.md); first-party).

## Network telemetry

Minion connects to an administrator-configured `NEXUS_SERVER`; the documented default server port is 11972. That port and the server hostname may be changed, so detection should pivot from the agent process and local configuration.

## Signing certificates

No verified signed endpoint release or publisher code-signing certificate was found for the reviewed open-source build.

## Company and iconography

The [Minexus repository](https://github.com/arhuman/minexus) identifies the project and its artwork. A corporate publisher, founding year, and country were not established for this open-source codebase.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

Remote shell and file actions place trust in the self-hosted server and its operator. Review server exposure, agent enrollment secret handling, role/command audit logs, binary provenance, TLS, and incident response for a compromised server.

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

- [https://github.com/arhuman/minexus/blob/fe9174c5f3807b1f56fb772d3725b10a34552f37/internal/web/webroot/templates/install_minion.sh](https://github.com/arhuman/minexus/blob/fe9174c5f3807b1f56fb772d3725b10a34552f37/internal/web/webroot/templates/install_minion.sh) (First party)
- [https://github.com/arhuman/minexus/blob/fe9174c5f3807b1f56fb772d3725b10a34552f37/README.md](https://github.com/arhuman/minexus/blob/fe9174c5f3807b1f56fb772d3725b10a34552f37/README.md) (First party)
- [https://lolrmm.io/tools/minexus/](https://lolrmm.io/tools/minexus/) (Third party)
- [https://github.com/arhuman/minexus](https://github.com/arhuman/minexus) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Minexus](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Minexus) (Third party)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party)
