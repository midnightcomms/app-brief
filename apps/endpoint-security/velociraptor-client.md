---
title: Velociraptor Client
slug: velociraptor-client
category: endpoint-security
summary: Endpoint forensic collection and live-response client for the Velociraptor platform.
vendor: Rapid7
website: https://docs.velociraptor.app/
supported_os:
- name: Windows
  scope: Velociraptor client installed as a Windows service, commonly through MSI.
  source: https://docs.velociraptor.app/docs/deployment/clients/
  source_party: first-party
- name: macOS
  scope: Velociraptor self-installed client daemon; organizations may package it differently.
  source: https://docs.velociraptor.app/docs/deployment/clients/
  source_party: first-party
- name: Linux
  scope: DEB/RPM client package or custom deployment.
  source: https://docs.velociraptor.app/docs/deployment/clients/
  source_party: first-party
indicators:
  binaries:
  - value: Velociraptor.exe
    role: Default Windows service image; package can rename it
    source: https://docs.velociraptor.app/docs/troubleshooting/deployment/client/
    source_party: first-party
  paths:
  - value: C:\Program Files\Velociraptor\
    role: Default Windows client service directory
    source: https://docs.velociraptor.app/docs/troubleshooting/deployment/client/
    source_party: first-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: velociraptor
      role: Default self-installed macOS client daemon
      source: https://docs.velociraptor.app/docs/deployment/clients/
      source_party: first-party
    paths:
    - value: /usr/local/sbin/velociraptor
      role: Default self-installed macOS client binary
      source: https://docs.velociraptor.app/docs/deployment/clients/
      source_party: first-party
    - value: /usr/local/sbin/velociraptor.config.yaml
      role: Client configuration, context only
      source: https://docs.velociraptor.app/docs/deployment/clients/
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: velociraptor_client
      role: DEB/RPM Linux client service image
      source: https://docs.velociraptor.app/docs/deployment/clients/
      source_party: first-party
    paths:
    - value: /usr/local/bin/velociraptor_client
      role: DEB/RPM Linux client image
      source: https://docs.velociraptor.app/docs/deployment/clients/
      source_party: first-party
    - value: /etc/velociraptor/client.config.yaml
      role: Client configuration, context only
      source: https://docs.velociraptor.app/docs/deployment/clients/
      source_party: first-party
      detect: false
recent_research:
- title: 'CVE-2026-77797: Velociraptor Prefetch parser out of bounds'
  url: https://docs.velociraptor.app/announcements/advisories/cve-2026-77797/
  published_utc: '2026-09-21'
  scope_note: Malformed Prefetch parsing can crash Windows clients or offline collectors; fixed in 0.77.3.
updated: '2026-12-10'
updated_utc: '2026-12-10T15:37:11Z'
---

# Velociraptor Client

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:rapid7:velociraptor:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Velociraptor). The Rapid7 Velociraptor CPE is a platform family covering server and client functionality. The listed CVE is selected for explicit client scope; do not transfer unrelated server CVEs to the client.

## Application brief

[Velociraptor Client](https://docs.velociraptor.app/docs/deployment/clients/) is the endpoint half of Rapid7's open-source digital forensics and incident response platform. It executes approved VQL artifacts for collection, live monitoring, and response, then reports to the organization's server. The same codebase can run server and offline collector roles; this brief scopes only the managed endpoint client.

## Endpoint footprint

The [publisher's deployment guide](https://docs.velociraptor.app/docs/deployment/clients/) and [troubleshooting examples](https://docs.velociraptor.app/docs/troubleshooting/deployment/client/) show default Windows `Velociraptor.exe` under `C:\Program Files\Velociraptor\`, macOS `velociraptor` at `/usr/local/sbin/velociraptor`, and Linux DEB/RPM `velociraptor_client` at `/usr/local/bin/velociraptor_client`. The corresponding default services are `velociraptor`, `com.velocidex.velociraptor`, and `velociraptor_client.service`. Client configuration can change the Windows executable/service name and macOS install path; a custom package may not match these defaults.

## Network telemetry

The client connects to the configured Velociraptor server or frontend. The [deployment guide](https://docs.velociraptor.app/docs/deployment/clients/) describes per-organization client configuration and certificate trust. No fixed Rapid7 public hostname is a safe client indicator. Review the installed client config, frontend TLS identity, network proxy, and queued collection uploads to distinguish authorized operation from a rogue deployment.

## Signing certificates

The [publisher's macOS deployment guide](https://docs.velociraptor.app/docs/deployment/clients/) says official macOS releases are Apple Developer code signed, and its [Windows signing article](https://docs.velociraptor.app/blog/2021/2021-06-09-verifying-executables-on-windows-1b3518122d3c/) demonstrates a signed Velociraptor binary. Neither source establishes a current signer subject, certificate serial, or fingerprint for the deployed client. Custom-built binaries can have different or no signatures; verify the actual package.

## Company and iconography

[Rapid7 announced its acquisition of Velociraptor in 2021](https://www.rapid7.com/about/press-releases/rapid7-acquires-digital-forensics-and-incident-response-open-source-project-velociraptor/). Rapid7 is the commercial steward, while the code remains open source. The [official documentation and release page](https://docs.velociraptor.app/) supply current project identity and graphics. A client service commonly has no desktop icon, and user-created MSI branding can vary.

## Analyst notes

Confirm client role, server enrollment, package customization, privileges, running artifacts, and who can schedule collections. A `velociraptor` filename can belong to a server, offline collector, or renamed client, so path and process alone are a presence lead.

## TPRM intake considerations

**Potential risk.** Authorized responders can collect files, memory-derived artifacts, and sensitive host data, and may run VQL with elevated rights. The server's role model and artifact permissions govern practical endpoint reach.

**Questions and evidence to request.** Document self-hosted versus Rapid7-hosted control, administrative roles, MFA, client enrollment and certificate rotation, allowed artifacts, command-execution restrictions, case data retention and region, audit logs, update cadence, IR approval workflow, and uninstall procedure. Require explicit boundaries for third-party responders and subcontractors.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T15:37:11Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-77797](https://nvd.nist.gov/vuln/detail/CVE-2026-77797) | 2026-09-24 | Malformed Prefetch content can trigger out-of-bounds parsing and a crash on Windows clients or offline collectors; fixed in 0.77.3. | 3.6 (v3.1, Low) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

- [CVE-2026-77797: Velociraptor Prefetch parser out of bounds](https://docs.velociraptor.app/announcements/advisories/cve-2026-77797/) — 2026-09-21 UTC. Malformed Prefetch parsing can crash Windows clients or offline collectors; fixed in 0.77.3.
