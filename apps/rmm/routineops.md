---
title: RoutineOps
slug: routineops
vendor: RoutineOps open-source project
website: https://github.com/Floodww/RoutineOps
summary: Self-hosted MDM/RMM with Windows, macOS and Linux enrolled agents over gRPC/mTLS.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:02:47Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RoutineOps
  scope_note: An exact product CPE mapping was not established during this review. The NVD API was inaccessible
    from this environment; this is not a claim that no product CVEs exist.
cve_snapshot:
  cves: []
  checked_utc: '2026-12-07T17:02:47Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
supported_os:
- name: Windows
  scope: MSI-installed agent Windows service and tray mode.
  source: https://github.com/Floodww/RoutineOps/blob/main/build/msi/README.md
  source_party: first-party
- name: macOS
  scope: PKG or enrollment-script agent managed with launchd.
  source: https://github.com/Floodww/RoutineOps/blob/main/README.en.md
  source_party: first-party
- name: Linux
  scope: systemd agent and package installation.
  source: https://github.com/Floodww/RoutineOps/blob/main/internal/agent/service/layout_linux.go
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: RoutineOps-agent.exe
    role: Windows agent service/tray executable installed by MSI.
    source: https://github.com/Floodww/RoutineOps/blob/main/build/msi/README.md
    source_party: first-party
  paths:
  - value: C:\Program Files\RoutineOps\RoutineOps-agent.exe
    role: Vendor source MSI installation destination.
    source: https://github.com/Floodww/RoutineOps/blob/main/build/msi/README.md
    source_party: first-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: RoutineOps-agent
      role: Native macOS enrolled agent executable.
      source: https://github.com/Floodww/RoutineOps/blob/main/internal/agent/service/layout_darwin.go
      source_party: first-party
    paths:
    - value: /usr/local/bin/RoutineOps-agent
      role: macOS launchd agent executable path.
      source: https://github.com/Floodww/RoutineOps/blob/main/internal/agent/service/layout_darwin.go
      source_party: first-party
  Linux:
    processes:
    - value: RoutineOps-agent
      role: Native Linux enrolled agent executable.
      source: https://github.com/Floodww/RoutineOps/blob/main/internal/agent/service/layout_linux.go
      source_party: first-party
    paths:
    - value: /usr/local/bin/RoutineOps-agent
      role: Linux systemd agent executable path.
      source: https://github.com/Floodww/RoutineOps/blob/main/internal/agent/service/layout_linux.go
      source_party: first-party
---

# RoutineOps

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RoutineOps). An exact product CPE mapping was not established during this review. The NVD API was inaccessible from this environment; this is not a claim that no product CVEs exist.

## Application brief

RoutineOps is a self-hosted RMM/MDM platform. Its agents maintain a persistent gRPC connection to the organization’s server using mutual TLS, report software/hardware inventory and execute policy-driven scripts, software removals, reboots and lock commands. Release signing and canary channels are part of the project’s update design, but endpoint package signing needs separate verification.

## Endpoint footprint

The Windows MSI installs `C:\Program Files\RoutineOps\RoutineOps-agent.exe` and creates a service plus user-session tray startup. macOS and Linux service layout code places `RoutineOps-agent` at `/usr/local/bin/`; Mac uses launchd and Linux systemd. Linux state is under `/var/lib/RoutineOps-agent`, Mac logs under `/Library/Logs/RoutineOps`, and Windows protected state under ProgramData. The exact executable paths, rather than merely the generic brand string, support detection.

## Operating system support

- **Windows:** MSI-installed agent Windows service and tray mode. ([source](https://github.com/Floodww/RoutineOps/blob/main/build/msi/README.md), first party).
- **macOS:** PKG or enrollment-script agent managed with launchd. ([source](https://github.com/Floodww/RoutineOps/blob/main/README.en.md), first party).
- **Linux:** systemd agent and package installation. ([source](https://github.com/Floodww/RoutineOps/blob/main/internal/agent/service/layout_linux.go), first party).

## Network telemetry

Enrolled agents connect to the customer-configured gRPC/mTLS server, with the README’s example port 50051 and HTTPS enrollment on the same deployment. No vendor cloud hostname is inherent. Review the actual server certificate pin, client certificate identity, DNS destination and enrollment records.

## Signing certificates

The project documents Ed25519-signed agent update manifests, which are different from OS code-signing identities. Its README explicitly notes that the published macOS PKG example is unsigned. No stable Authenticode signer or Apple Developer ID certificate was verified for this card.

## Company and iconography

RoutineOps is a public open-source project with English and Russian documentation and original RoutineOps icon artwork in the repository. A corporate legal entity, country of origin and formal incorporation date were not established; the 2026 date refers only to project activity.

## Analyst notes

Monitor service installation and exact executable paths; review operator scripts, policy changes and release channel before classifying changes as malicious. Because the agent can grant admin rights and lock devices, its certificate/private key and server RBAC are critical control points.

## TPRM intake considerations

Ask who operates the server, signs agent releases, backs up CA and release keys, authorizes scripts and temporary admin grants, approves software removals, sets retention and receives security events. Require controls for unsigned macOS PKG distribution and device decommissioning.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:02:47Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research article published in the past six months was verified in this review. This does not establish absence of abuse.

## Sources and credits

- [Product or indicator evidence](https://github.com/Floodww/RoutineOps) (first party)
- [Product or indicator evidence](https://github.com/Floodww/RoutineOps/blob/main/README.en.md) (first party)
- [Product or indicator evidence](https://github.com/Floodww/RoutineOps/blob/main/build/msi/README.md) (first party)
- [Product or indicator evidence](https://github.com/Floodww/RoutineOps/blob/main/docs/security.md) (first party)
- [Product or indicator evidence](https://github.com/Floodww/RoutineOps/blob/main/internal/agent/service/layout_darwin.go) (first party)
- [Product or indicator evidence](https://github.com/Floodww/RoutineOps/blob/main/internal/agent/service/layout_linux.go) (first party)
