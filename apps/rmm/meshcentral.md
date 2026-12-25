---
title: MeshCentral
slug: meshcentral
category: rmm
summary: Self-hosted remote management server and MeshAgent for desktop, terminal, file, and device access.
vendor: MeshCentral project
website: https://meshcentral.com/
supported_os:
- name: Windows
  scope: Installed MeshAgent service and a self-hosted MeshCentral server or browser console.
  source: https://docs.meshcentral.com/meshcentral/agents/
  source_party: first-party
- name: macOS
  scope: Installed MeshAgent using documented macOS binary installer; host server can also run on Node.js.
  source: https://docs.meshcentral.com/meshcentral/agents/
  source_party: first-party
- name: Linux
  scope: Installed MeshAgent service; self-hosted server runs on Node.js.
  source: https://docs.meshcentral.com/meshcentral/agents/
  source_party: first-party
indicators:
  binaries:
  - value: meshagent.exe
    role: Default Windows MeshAgent service executable; custom-branded or renamed deployments may differ.
    source: https://docs.meshcentral.com/meshcentral/agents/
    source_party: first-party
  paths:
  - value: C:\Program Files\Mesh Agent\meshagent.exe
    role: Default Windows MeshAgent service image path.
    source: https://docs.meshcentral.com/meshcentral/agents/
    source_party: first-party
  - value: C:\Program Files\Mesh Agent\meshagent.msh
    role: Agent configuration including enrolled server settings; context only.
    source: https://docs.meshcentral.com/meshcentral/agents/
    source_party: first-party
    detect: false
  - value: C:\Program Files\Mesh Agent\meshagent.db
    role: Agent local database; context only.
    source: https://docs.meshcentral.com/meshcentral/agents/
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: meshagent
      role: macOS binary-installer agent process.
      source: https://docs.meshcentral.com/meshcentral/agents/
      source_party: first-party
    paths:
    - value: /usr/local/mesh_services/meshagent/meshagent
      role: Documented default macOS binary-installer agent path.
      source: https://docs.meshcentral.com/meshcentral/agents/
      source_party: first-party
  Linux:
    processes:
    - value: meshagent
      role: Linux MeshAgent service process; exact directory may include an administrator-chosen agent
        name.
      source: https://docs.meshcentral.com/meshcentral/agents/
      source_party: first-party
    paths:
    - value: /usr/local/mesh_services/meshagent/
      role: Documented Linux agent installation root; image path can include a configured agent name.
      source: https://docs.meshcentral.com/meshcentral/agents/
      source_party: first-party
      detect: false
recent_research:
- title: 'Ready, Settra, Go: New Settra Ransomware Variant Deploys MeshAgent RMM'
  url: https://www.huntress.com/blog/new-settra-ransomware-variant
  published_utc: '2026-09-17'
  scope_note: Huntress observed MeshAgent in July and September Settra intrusions, including a renamed
    mvtcs.exe instance; this is abuse of a legitimate tool, not a vendor breach.
- title: MeshCentral cross-site WebSocket hijacking via origin validation bypass
  url: https://github.com/advisories/GHSA-fcvp-v754-r7rh
  published_utc: '2026-07-31'
  scope_note: CVE-2026-66420 concerns MeshCentral server 1.1.21 with self-signed certificates, not a vulnerability
    in every endpoint MeshAgent.
- title: 'The remote access blind spot: An analysis of RMM tool risk for SMBs'
  url: https://www.acronis.com/en/tru/posts/the-remote-access-blind-spot-an-analysis-of-rmm-tool-risk-for-smbs/
  published_utc: '2026-11-10'
  scope_note: Acronis TRU reports MeshAgent abuse across incident telemetry; its study window is older
    than its November 2026 publication.
updated: '2026-12-25'
updated_utc: '2026-12-25T16:43:13Z'
---

# MeshCentral

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:meshcentral:meshcentral:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=MeshCentral). NVD Dictionary identifies the MeshCentral server product family. The CPE and CVEs below concern server releases; they do not establish a vulnerable MeshAgent binary on every managed endpoint.

## Application brief

[MeshCentral](https://meshcentral.com/) is a self-hosted Node.js management server with a browser console and enrolled MeshAgent components. The server brokers remote desktop, terminal, file access and device administration; the agent maintains an outbound connection to its configured server. Agent deployment, branding and code signing are controlled by the operator. [LOLRMM](https://lolrmm.io/tools/meshcentral/) classifies it as RMM; the [project documentation](https://docs.meshcentral.com/meshcentral/agents/) independently establishes the default endpoint artifacts.

## Endpoint footprint

The [project agent guide](https://docs.meshcentral.com/meshcentral/agents/) documents `C:\Program Files\Mesh Agent\meshagent.exe` as the default Windows service image, alongside `meshagent.msh` configuration, `meshagent.db` database and `meshagent.log`; the service is named `Mesh Agent`. The generated Windows process hunt pairs `meshagent.exe` with the default installation path. A renamed or customized agent can evade that filename pair, so inspect service ImagePath, installer provenance and the `.msh` server identity.

On macOS, the same guide gives `/usr/local/mesh_services/meshagent/meshagent` for the binary installer and `/Library/LaunchAgents/meshagent.plist` for launch. Linux installations use `/usr/local/mesh_services/meshagent/` with an agent-name subdirectory possible; `meshagent` is the executable name, but the path is a context directory because a single fixed Linux image path was not established. Avoid treating the Node.js server process as an endpoint agent indicator.

## Operating system support

The [agent guide](https://docs.meshcentral.com/meshcentral/agents/) covers **Windows, macOS and Linux** (and BSD). The brief's endpoint indicators target those three OS families; version and installer type may change path layout.

## Network telemetry

The agent's `.msh` file stores the deployment's server address and settings; agents connect to an operator-managed MeshCentral server, frequently over TLS/WebSocket. The [project guide](https://docs.meshcentral.com/meshcentral/agents/) does not define one global agent destination. `meshcentral.com` is a project site, not a universal agent endpoint; no vendor-domain detection is generated. Resolve the observed remote endpoint from the signed local agent configuration and compare it with the approved tenant.

## Signing certificates

MeshCentral's [code-signing guide](https://docs.meshcentral.com/meshcentral/codesigning/) allows the operator to self-sign or externally sign generated agents and even customize file metadata. LOLRMM records a `MOONWHITE TECHNOLOGIES PRIVATE LIMITED` signer for one observed sample, but that is not a project-wide publisher identity or allowlist. No reusable leaf certificate for all MeshAgent deployments is established. Validate each local agent's Authenticode chain and server lock before relying on signer information.

## Company and iconography

MeshCentral is an open-source project led by Ylian Saint-Hilaire, rather than a single commercial RMM tenant. The [project architecture history](https://docs.meshcentral.com/design/) dates work on the current MeshCentral 2 design to late **2016**; this is a product-line start, not an incorporation date. An authoritative founding country for the independent project was not established. The [project site](https://meshcentral.com/) supplies current logo and branding, while operators can customize the agent's metadata and appearance.

## Analyst notes

MeshAgent presence is dual-use. [Huntress](https://www.huntress.com/blog/new-settra-ransomware-variant) observed Settra actors deploy a renamed `mvtcs.exe` agent in one intrusion; that filename is campaign-specific and is not a generic MeshCentral process rule. Confirm the installation ticket, tenant hostname, server certificate, service installation time, operator accounts and recent remote sessions. Server CVEs in the table require server-side version review; an endpoint agent detection does not prove server vulnerability.

## TPRM intake considerations

**Potential risk.** A compromised self-hosted console or privileged operator can reach many endpoints for shell, desktop and file actions. Agent enrollment and code signing are controlled per deployment, and server vulnerabilities can affect the whole managed fleet. The [project guide](https://docs.meshcentral.com/meshcentral/) describes server accounts, device groups, sessions and database storage.

**Request for intake.** Record who hosts the server, public exposure and certificate mode, tenant and device-group boundaries, SSO/MFA and technician roles, approval and consent for remote sessions, command/file-transfer controls, logs and retention, backup and disaster recovery, agent build/signing process, update cadence, vulnerability response and incident notice. Compare installed server versions with the two current product CVEs. Offboarding should revoke credentials and tokens, unenroll endpoints, remove services and agents, and preserve audit evidence.

## CVEs published in the past six months

**Verified NVD product mentions: at least 3.** These CVEs were published from 2026-06-25 through 2026-12-25 UTC and mention this product explicitly; checked 2026-12-25T16:29:28Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-159710](https://nvd.nist.gov/vuln/detail/CVE-2026-159710) | 2026-12-25 | An authorization bypass in the getNotes WebSocket command handler (meshuser.js) in MeshCentral before 1.3.3 allows a remote authenticated user who has the "Manage Users" permission and is restricted to specific user groups to read the notes of users outside those groups, including full administrators, by sending a getNotes request with the target user's… | 6.9 (v4.0, MEDIUM) |
| [CVE-2026-138308](https://nvd.nist.gov/vuln/detail/CVE-2026-138308) | 2026-11-29 | MeshCentral server through 1.3.1 may improperly apply device-user rights in serverCommandAddDeviceUser, allowing remote privilege-management abuse by an authenticated user. | 2.1 (v4.0, LOW) |
| [CVE-2026-66420](https://nvd.nist.gov/vuln/detail/CVE-2026-66420) | 2026-07-30 | MeshCentral server 1.1.21 can bypass WebSocket origin validation when self-signed certificates are used, permitting cross-site hijacking of an administrator session. | 8.6 (v4.0, HIGH) |

## Threat intelligence and security research

- [Ready, Settra, Go: New Settra Ransomware Variant Deploys MeshAgent RMM](https://www.huntress.com/blog/new-settra-ransomware-variant) — Huntress observed MeshAgent abuse in July and September 2026 Settra intrusions, including one renamed agent; it did not attribute a MeshCentral publisher compromise.
- [MeshCentral cross-site WebSocket hijacking via origin validation bypass](https://github.com/advisories/GHSA-fcvp-v754-r7rh) — CVE-2026-66420 is a server-side issue in the documented 1.1.21/self-signed-certificate scope.
- [The remote access blind spot: An analysis of RMM tool risk for SMBs](https://www.acronis.com/en/tru/posts/the-remote-access-blind-spot-an-analysis-of-rmm-tool-risk-for-smbs/) — Acronis TRU reported MeshAgent abuse in incident telemetry; the article was published in November 2026.

## Credits and sources

- [LOLRMM MeshCentral research record](https://lolrmm.io/tools/meshcentral/) (Third party; source lead and sample signer)
- [MeshCentral agent guide](https://docs.meshcentral.com/meshcentral/agents/) (First party; endpoint artifacts)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (Third party)
