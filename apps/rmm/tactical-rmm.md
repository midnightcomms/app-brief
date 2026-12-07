---
title: Tactical RMM
slug: tactical-rmm
vendor: Amidaware Inc.
website: https://tacticalrmm.com/
summary: Self-hosted RMM with enrolled agents, remote desktop, scripting, monitoring and patch administration.
category: rmm
supported_os:
- name: Windows
  scope: Installed Tactical Agent and MeshCentral companion where deployed.
  source: https://docs.tacticalrmm.com/howitallworks/
  source_party: first-party
- name: macOS
  scope: Agent support is documented, but code-signing access and packaging differ by edition.
  source: https://docs.tacticalrmm.com/install_agent/
  source_party: first-party
- name: Linux
  scope: Beta agent support in product installation documentation.
  source: https://docs.tacticalrmm.com/install_agent/
  source_party: first-party
indicators:
  binaries:
  - value: tacticalrmm.exe
    role: Default Windows Tactical Agent service image.
    source: https://docs.tacticalrmm.com/howitallworks/
    source_party: first-party
  paths:
  - value: C:\Program Files\TacticalAgent\tacticalrmm.exe
    role: Default Windows agent image path.
    source: https://docs.tacticalrmm.com/howitallworks/
    source_party: first-party
  - value: C:\ProgramData\TacticalRMM
    role: Agent data and temporary work root; context only.
    source: https://docs.tacticalrmm.com/howitallworks/
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research:
- title: Tactical RMM contains a stored XSS vulnerability caused by improperly validated input
  url: https://github.com/advisories/ghsa-m795-4pj8-4r7f
  published_utc: '2026-11-03'
  scope_note: CVE-2026-121578 affects server-side web content through 1.6.2.
- title: Tactical RMM 0.17.0 through 1.6.1 contains an arbitrary file read
  url: https://github.com/advisories/GHSA-pw3r-7vg3-gqch
  published_utc: '2026-11-13'
  scope_note: CVE-2026-129165 affects server report preview and may expose server secrets.
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# Tactical RMM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=tactical%20rmm). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

Tactical RMM combines a self-hosted web console, agent monitoring, scheduled checks, script execution, Windows update management, and MeshCentral-backed remote sessions. A deployment controls its own server and agent enrollment. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

The documented Windows agent is `tacticalrmm.exe` at `C:\Program Files\TacticalAgent\tacticalrmm.exe`. MeshAgent may be installed as a companion but belongs to a distinct project and is not treated as a Tactical RMM image rule. macOS and Linux agents are supported in the installer guide; their exact resident process and path need a separate release-specific review.

## Operating system support

Windows: Installed Tactical Agent and MeshCentral companion where deployed.; macOS: Agent support is documented, but code-signing access and packaging differ by edition.; Linux: Beta agent support in product installation documentation.

## Network telemetry

The agent connects to the operator-configured Tactical RMM API, mesh and NATS endpoints. There is no universal vendor hostname for every self-hosted deployment. Correlate connections with the authorized server URLs from the installed agent configuration.

## Signing certificates

The project offers both signed and unsigned agent distribution depending on edition and operator configuration. A universal Windows leaf certificate or signer name is not established; validate the actual endpoint image and deployment-specific signing chain.

## Company and iconography

Amidaware maintains the open-source project. The public GitHub repository was created in 2019, which establishes a project start rather than an incorporation date. The official site supplies the current shield-style product branding; tenant-generated installers can vary.

## Analyst notes

The two current CVEs concern the RMM server and web console, not proof that an endpoint agent is vulnerable. Investigate unexpected enrollment, high-privilege technician access, script dispatch, and MeshCentral session history.

## TPRM intake considerations

Request server hosting model, external exposure, SSO/MFA, tenant isolation, technician RBAC, scripts and approval controls, audit retention, agent signing workflow, vulnerability response, backups, and offboarding steps. Review server versions against the CVEs below.

**Intake evidence requests**

- Which organization hosts the Tactical RMM API, MeshCentral and NATS services, and what is each public endpoint?
- Provide technician roles, MFA settings, script approval and a sample agent-to-tenant enrollment record.
- Show server patch versions for the two current server CVEs and the agent signing process.
- Provide audit export, backup and device unenrollment procedures.

## CVEs published in the past six months

**Verified NVD product mentions: at least 2.** These CVEs were published from 2026-06-07 through 2026-12-07 UTC and mention this product explicitly; checked 2026-12-07T13:06:26Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-129165](https://nvd.nist.gov/vuln/detail/CVE-2026-129165) | 2026-11-13 | Report preview in Tactical RMM 0.17.0 through 1.6.1 can read local server files and expose control-plane secrets. | 9.4 (v4.0, CRITICAL) |
| [CVE-2026-121578](https://nvd.nist.gov/vuln/detail/CVE-2026-121578) | 2026-11-03 | Stored cross-site scripting in Tactical RMM server content through 1.6.2 could execute in an operator browser. | 6.1 (v3.1, MEDIUM) |

## Threat intelligence and security research

- [Tactical RMM contains a stored XSS vulnerability caused by improperly validated input](https://github.com/advisories/ghsa-m795-4pj8-4r7f) — CVE-2026-121578 affects server-side web content through 1.6.2.
- [Tactical RMM 0.17.0 through 1.6.1 contains an arbitrary file read](https://github.com/advisories/GHSA-pw3r-7vg3-gqch) — CVE-2026-129165 affects server report preview and may expose server secrets.

## Credits and sources

- [Tactical RMM documentation](https://docs.tacticalrmm.com/howitallworks/) (First Party)
- [LOLRMM Tactical RMM record](https://lolrmm.io/tools/tactical-rmm/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
