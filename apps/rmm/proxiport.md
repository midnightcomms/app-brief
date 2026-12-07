---
title: ProxiPort
slug: proxiport
category: rmm
summary: Self-hosted remote management server and resident agent for commands, files, monitoring and reverse
  tunnels.
vendor: Proximile LLC
website: https://docs.proxiport.net/
supported_os:
- name: Windows
  scope: Resident service agent in the documented Program Files directory; server is a separate component.
  source: https://docs.proxiport.net/install/
  source_party: first-party
- name: macOS
  scope: Resident launchd agent is documented, but no stable installed binary path or label was verified.
  source: https://docs.proxiport.net/install/
  source_party: first-party
- name: Linux
  scope: Resident systemd agent from package, tarball or pairing installer; installation path differs
    by method.
  source: https://docs.proxiport.net/install/
  source_party: first-party
indicators:
  binaries:
  - value: proxiport.exe
    role: Windows endpoint agent service image, distinct from the proxiportd server.
    source: https://docs.proxiport.net/install/
    source_party: first-party
  paths:
  - value: C:\Program Files\proxiport\proxiport.exe
    role: Documented Windows manual and pairing-install agent image.
    source: https://docs.proxiport.net/install/
    source_party: first-party
  - value: C:\Program Files\proxiport\proxiport.conf
    role: Windows agent configuration with deployment server and host-key fingerprint; context only.
    source: https://docs.proxiport.net/install/
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: proxiport
      role: Documented macOS agent invoked and registered with launchd; path varies by manual installation.
      source: https://docs.proxiport.net/install/
      source_party: first-party
    paths: []
  Linux:
    processes:
    - value: proxiport
      role: Linux agent service process, separate from proxiportd server.
      source: https://docs.proxiport.net/operator-runbook/
      source_party: first-party
    paths:
    - value: /usr/bin/proxiport
      role: Linux package or tarball agent executable.
      source: https://docs.proxiport.net/operator-runbook/
      source_party: first-party
    - value: /usr/local/bin/proxiport
      role: Linux pairing-installer agent executable.
      source: https://docs.proxiport.net/operator-runbook/
      source_party: first-party
    - value: /etc/proxiport/proxiport.conf
      role: Linux agent configuration, context only.
      source: https://docs.proxiport.net/operator-runbook/
      source_party: first-party
      detect: false
    - value: /lib/systemd/system/proxiport.service
      role: Packaged Linux agent unit, context only; pairing installs its own unit.
      source: https://docs.proxiport.net/operator-runbook/
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T04:02:07Z'
---

# ProxiPort

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ProxiPort). No exact ProxiPort product-family CPE was established in reviewed NVD and public advisory searches. Do not inherit RPort, OpenRPort or RealVNC identities merely because ProxiPort continues that code lineage.

## Application brief

[ProxiPort](https://docs.proxiport.net/) is an AGPL-licensed, self-hosted remote-management platform maintained by Proximile LLC. An operator hosts `proxiportd` and its browser/API console; installed `proxiport` agents maintain outbound connections and can receive remote shell, script, file-transfer, monitoring and tunnel requests. The project [explains its RPort/OpenRPort lineage](https://docs.proxiport.net/origin/), but this is a distinct product and its endpoint identity should not be conflated with prior forks. [LOLRMM](https://lolrmm.io/tools/proxiport/) supplies a third-party RMM lead; the endpoint facts below are corroborated by the project installation and runbook documentation.

## Endpoint footprint

The [installation guide](https://docs.proxiport.net/install/) documents a Windows service agent at `C:\Program Files\proxiport\proxiport.exe`, with `proxiport.conf` beside it. The service manager registers the agent, and the paired installer runs it as LocalSystem. The generated Windows hunt pairs the executable name with the documented directory. A package installed in a custom directory or renamed by an operator requires service ImagePath and configuration review.

On Linux, the [runbook](https://docs.proxiport.net/operator-runbook/) distinguishes `/usr/bin/proxiport` for `.deb`, `.rpm` and tarball installs from `/usr/local/bin/proxiport` for the pairing installer. It lists `/etc/proxiport/proxiport.conf`, `/lib/systemd/system/proxiport.service`, `/var/lib/proxiport-agent/` and `/var/log/proxiport-agent/proxiport.log`; the agent runs under the dedicated `proxiport-agent` account in the documented package setup. The `proxiportd` server process and `/var/lib/proxiport/` server state are not endpoint agent indicators.

For macOS, the [guide](https://docs.proxiport.net/install/) ships a Darwin agent binary and uses its `--service` command to register with launchd. It establishes the process name `proxiport` but gives the administrator control of binary and config paths; no universal macOS install path or launchd label is asserted.

## Operating system support

The [agent release list](https://docs.proxiport.net/install/) covers **Windows, macOS and Linux**, plus FreeBSD, OpenBSD and NetBSD. Windows has a service and a documented Program Files image; Linux has systemd and two documented image paths; macOS is supported by manual installation with a path chosen by the operator.

## Network telemetry

Agents dial an operator-configured ProxiPort server by outbound WebSocket carrying an SSH session. The [seeded configuration](https://docs.proxiport.net/install/) uses TCP **80** for the agent listener; the server's HTTPS API commonly uses **443**, but ports and hostnames are configurable. The [architecture guide](https://docs.proxiport.net/architecture/) says the default agent listener is plain WebSocket with SSH encryption and server host-key pinning, with TLS available through a reverse proxy. `pairing.proxiport.net` is an optional installation-time pairing service, not a universal ongoing agent destination. No domain-only detection is generated. Read `client.server` and the pinned `fingerprint` from the local configuration, then compare the tenant with the approved deployment.

## Signing certificates

The reviewed [release/install documentation](https://docs.proxiport.net/install/) did not establish a product-wide Windows Authenticode signer, macOS Developer ID or certificate fingerprint for the agent. Do not use Proximile LLC's business name as an assumed code-signing subject, and do not transfer RealVNC or RPort signing metadata to this product. Validate the locally installed binary and its release provenance before recording a signer allowlist.

## Company and iconography

The [project site](https://docs.proxiport.net/) identifies **Proximile LLC** as the maintainer and provides the current ProxiPort wordmark and console imagery. Proximile's [about page](https://proximile.llc/about) says the company was established in **2024** and is based in **New Hampshire, United States**; this is an organization fact, not a ProxiPort launch date. LOLRMM's [entry](https://lolrmm.io/tools/proxiport/) was created in September 2026, but its catalog entry date is not proof of product founding. The project's [origin notes](https://docs.proxiport.net/origin/) describe the fork lineage and new frontend; verify the contracting entity, support commitment and licensing for a real deployment.

## Analyst notes

Presence of `proxiport` may be authorized administration or an unauthorized remote-control channel. Corroborate process, service, image path, installed package, agent configuration, enrolled server fingerprint, operator groups and session/audit records. A server on TCP 80 or a `proxiport` process alone is insufficient to attribute a specific tenant. No verified ProxiPort-specific malicious-use story was found in the six-month review; RPort incidents should not be silently relabeled as ProxiPort incidents.

## TPRM intake considerations

**Potential risk.** The self-hosted console can issue remote commands and scripts, receive or send files, open reverse tunnels and collect monitoring data across enrolled endpoints. The [runbook](https://docs.proxiport.net/operator-runbook/) says the server retains client, job, audit, API-token and session state in SQLite; `key_seed` controls the SSH host key agents pin and `jwt_secret` signs API sessions. Loss of these secrets can expose a managed fleet.

**Request for intake.** Record the legal operator, hosting location, public listener exposure, MFA and technician roles, command/script approvals, file-transfer restrictions, agent account privileges, log retention and export, secret storage and rotation, backups, patch and disclosure processes, support obligations and incident notice. Confirm whether optional pairing sends credentials through the default pairing service or a self-hosted replacement, and whether the agent listener has transport TLS in addition to SSH host-key pinning. Offboarding should revoke client credentials, disable the service, remove the agent and invalidate old server fingerprints.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:57:09Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No ProxiPort-specific malicious-use report, security advisory or malware-research story within the six-month window was verified at this review time. [LOLRMM's entry](https://lolrmm.io/tools/proxiport/) explicitly notes that no public malicious-use report was established; it provides product artifacts, not an incident attribution.

## Credits and sources

- [LOLRMM ProxiPort research record](https://lolrmm.io/tools/proxiport/) (Third party; source lead)
- [ProxiPort installation guide](https://docs.proxiport.net/install/) (First party; endpoint artifacts)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (Third party)
