---
title: Sandpolis
slug: sandpolis
vendor: Sandpolis open-source project
website: https://github.com/cilki/sandpolis
summary: Self-hosted virtual estate manager with a Linux host agent and remote shell.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:04:11Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Sandpolis
  scope_note: An exact product CPE mapping was not established during this review. The NVD API was inaccessible
    from this environment; this is not a claim that no product CVEs exist.
cve_snapshot:
  cves: []
  checked_utc: '2026-12-07T17:04:11Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
supported_os:
- name: Linux
  scope: Installable headless agent managed as a systemd service.
  source: https://github.com/cilki/sandpolis/blob/master/sandpolis-agent/src/deploy/systemd.rs
  source_party: first-party
recent_research: []
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: sandpolis
      role: Linux Sandpolis host agent; same binary can also be a client or server, so require agent command-line
        marker.
      source: https://github.com/cilki/sandpolis/blob/master/sandpolis-agent/src/deploy/systemd.rs
      source_party: first-party
      command_line_marker: /opt/sandpolis/sandpolis
      require_marker: true
    paths:
    - value: /opt/sandpolis/sandpolis
      role: Linux host agent installed by Sandpolis deployment code.
      source: https://github.com/cilki/sandpolis/blob/master/sandpolis-agent/src/deploy/mod.rs
      source_party: first-party
      detect: false
    - value: /var/lib/sandpolis/default.realm.pem
      role: Agent realm certificate file; context, not a process detector.
      source: https://github.com/cilki/sandpolis/blob/master/sandpolis-agent/src/deploy/mod.rs
      source_party: first-party
      detect: false
---

# Sandpolis

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Sandpolis). An exact product CPE mapping was not established during this review. The NVD API was inaccessible from this environment; this is not a claim that no product CVEs exist.

## Application brief

Sandpolis manages a virtual estate through three components: a headless host Agent, an operator Client and a Server that relays requests and stores state. Its remote shell can target an enrolled Agent or an SSH probe. The project uses mutual TLS realm certificates between components and supports self-hosted server strata. This card covers the Linux host Agent created by its deployment code.

## Endpoint footprint

First-party deployment code defines `/opt/sandpolis/sandpolis` as the installed Linux binary and `/var/lib/sandpolis/default.realm.pem` as its realm certificate. The systemd unit starts that same binary with the `agent` subcommand. Because the `sandpolis` binary can also be built as client or server, an unqualified name alone does not prove endpoint agent presence; compare the path and `agent` invocation. The reviewed deployer currently installs systemd units on Linux. Windows/macOS endpoint installation was not established.

## Operating system support

- **Linux:** Installable headless agent managed as a systemd service. ([source](https://github.com/cilki/sandpolis/blob/master/sandpolis-agent/src/deploy/systemd.rs), first party).

## Network telemetry

The Agent connects to the organization-selected Sandpolis Server using mTLS and a realm certificate. There is no universal cloud hostname. Review the configured server URL, certificate realm, expected port and remote shell audit to determine whether a host is legitimately enrolled.

## Signing certificates

A Rust Cargo installation and source deployment are documented, but no OS code-signing certificate or stable binary signer was verified. The realm certificate authenticates the Agent to its Server and must not be confused with executable signing.

## Company and iconography

Sandpolis is a public software project that began repository activity in 2017. The project shows a Sandpolis logo in its README and is associated with the Fossable project site. A legal company publisher, headquarters country and incorporation date were not established.

## Analyst notes

The server’s SSH deployment capability can upload a binary and install a systemd unit; review who can approve target hosts and supply SSH credentials. A managed Agent can grant shell access across the estate. Check realm certificate storage and server trust against the approved deployment.

## TPRM intake considerations

For self-hosted use, assess server and realm CA custody, mTLS revocation, SSH deployment credential handling, least privilege, operator RBAC, remote shell logging, agent update provenance, backup/restore and incident response. Require a package and version inventory before treating a source-tree path as universal.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:04:11Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research article published in the past six months was verified in this review. This does not establish absence of abuse.

## Sources and credits

- [Product or indicator evidence](https://github.com/cilki/sandpolis) (first party)
- [Product or indicator evidence](https://github.com/cilki/sandpolis/blob/master/README.md) (first party)
- [Product or indicator evidence](https://github.com/cilki/sandpolis/blob/master/sandpolis-agent/README.md) (first party)
- [Product or indicator evidence](https://github.com/cilki/sandpolis/blob/master/sandpolis-agent/src/deploy/mod.rs) (first party)
- [Product or indicator evidence](https://github.com/cilki/sandpolis/blob/master/sandpolis-agent/src/deploy/systemd.rs) (first party)
- [Product or indicator evidence](https://www.fossable.org/projects/sandpolis) (first party)
