---
title: Remotely
slug: remotely
vendor: Remotely project
website: https://github.com/immense/Remotely
summary: Open-source self-hosted remote support server and resident agents for desktop access and scripting.
category: rmm
supported_os:
- name: Windows
  scope: Installed Remotely_Service agent.
  source: https://github.com/immense/Remotely/blob/master/Server/wwwroot/Content/Install-Remotely.ps1
  source_party: first-party
- name: Linux
  scope: Linux agent installation script in the upstream project.
  source: https://github.com/immense/Remotely/blob/master/Server/wwwroot/Content/Install-Ubuntu-x64.sh
  source_party: first-party
- name: macOS
  scope: macOS agent is listed by the project/LOLRMM; path requires a package-specific review.
  source: https://lolrmm.io/tools/remotely/
  source_party: third-party
indicators:
  binaries:
  - value: Remotely_Agent.exe
    role: Windows Remotely_Service image from upstream installer.
    source: https://github.com/immense/Remotely/blob/master/Server/wwwroot/Content/Install-Remotely.ps1
    source_party: first-party
  paths:
  - value: C:\Program Files\Remotely\Remotely_Agent.exe
    role: Default service image; installer uses ProgramFiles.
    source: https://github.com/immense/Remotely/blob/master/Server/wwwroot/Content/Install-Remotely.ps1
    source_party: first-party
  - value: C:\Program Files\Remotely\ConnectionInfo.json
    role: Device enrollment and server host configuration; context only.
    source: https://github.com/immense/Remotely/blob/master/Server/wwwroot/Content/Install-Remotely.ps1
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# Remotely

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=remotely). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

Remotely is a self-hosted ASP.NET-based remote support platform. The server publishes an agent package that enrolls a device for unattended support, desktop access, terminal and maintenance functions. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

The upstream Windows installer sets `$InstallPath` to `%ProgramFiles%\Remotely` and creates `Remotely_Service` with `Remotely_Agent.exe` as its image. `ConnectionInfo.json` stores host, organization and device ID. Linux agent installer exists upstream; macOS is source-listed, but resident process/path details for both need release-specific confirmation, so only the Windows image is detected here.

## Operating system support

Windows: Installed Remotely_Service agent.; Linux: Linux agent installation script in the upstream project.; macOS: macOS agent is listed by the project/LOLRMM; path requires a package-specific review.

## Network telemetry

The Windows script accepts a deployment-specific `ServerUrl` and downloads the package from that host. `ConnectionInfo.json` records the server. No single global Remotely destination is defensible for self-hosted deployments.

## Signing certificates

The project permits self-hosted distribution; a reusable vendor Authenticode signer for every deployed agent is not established. Verify the local image certificate and compare its server with the approved instance.

## Company and iconography

The public project repository began in 2019 under the `immense` namespace. This is an open-source project identity, not a verified company incorporation date or country. The repository provides the project logo and release assets; forked deployments may brand them differently.

## Analyst notes

A remote support agent is dual-use. Examine the service creation event, download source, `ConnectionInfo.json` host and organization, and remote support logs before deciding whether enrollment was authorized.

## TPRM intake considerations

Collect self-hosted server owner, internet exposure, technician MFA/RBAC, device enrollment controls, session consent, file and shell access, logging/retention, package signing, update provenance, backup, vulnerability response and revocation/offboarding.

**Intake evidence requests**

- Who owns the self-hosted Remotely server URL stored in ConnectionInfo.json?
- Show technician MFA, organization ID assignment and approval for unattended access.
- Provide desktop/file/terminal audit logs and any retained support data.
- How are Remotely_Service, enrollment tokens and server backups removed or revoked?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Credits and sources

- [Remotely installer source](https://github.com/immense/Remotely/blob/master/Server/wwwroot/Content/Install-Remotely.ps1) (First Party)
- [Remotely project](https://github.com/immense/Remotely) (First Party)
- [LOLRMM Remotely record](https://lolrmm.io/tools/remotely/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
