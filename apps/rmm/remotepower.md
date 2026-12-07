---
title: RemotePower
slug: remotepower
vendor: RemotePower open-source project
website: https://github.com/tyxak/remotepower
summary: Self-hosted cross-platform RMM with inventory, remote commands, patching and host actions.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:02:47Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RemotePower
  scope_note: An exact product CPE mapping was not established during this review. The NVD API was inaccessible
    from this environment; this is not a claim that no product CVEs exist.
cve_snapshot:
  cves: []
  checked_utc: '2026-12-07T17:02:47Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
supported_os:
- name: Windows
  scope: Python Windows service or SYSTEM scheduled-task fallback.
  source: https://github.com/tyxak/remotepower/blob/main/docs/windows-client.md
  source_party: first-party
- name: Linux
  scope: Python agent installed as a systemd service.
  source: https://github.com/tyxak/remotepower/blob/main/client/remotepower-agent.service
  source_party: first-party
- name: macOS
  scope: Python agent installed as a LaunchDaemon.
  source: https://github.com/tyxak/remotepower/blob/main/client/install-macos.sh
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: python.exe
    role: Generic Python interpreter used by the Windows agent; cannot identify RemotePower alone.
    source: https://github.com/tyxak/remotepower/blob/main/docs/windows-client.md
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\RemotePower\remotepower-agent-win.py
    role: Vendor repository Windows agent script path; exact file creation is a better signal than python.exe.
    source: https://github.com/tyxak/remotepower/blob/main/docs/windows-client.md
    source_party: first-party
  - value: C:\ProgramData\RemotePower\agent.log
    role: Windows rotating log path; context for validation.
    source: https://github.com/tyxak/remotepower/blob/main/docs/windows-client.md
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: python3
      role: Python interpreter running the RemotePower agent script; command-line path required.
      source: https://github.com/tyxak/remotepower/blob/main/client/remotepower-agent.service
      source_party: first-party
      command_line_marker: /usr/local/bin/remotepower-agent
      require_marker: true
    paths:
    - value: /usr/local/bin/remotepower-agent
      role: Installed Linux agent script; already required in the process command line.
      source: https://github.com/tyxak/remotepower/blob/main/client/remotepower-agent.service
      source_party: first-party
      detect: false
  macOS:
    processes:
    - value: python3
      role: Python interpreter running the Mac agent script; default path required.
      source: https://github.com/tyxak/remotepower/blob/main/client/install-macos.sh
      source_party: first-party
      command_line_marker: /usr/local/bin/remotepower-agent-mac
      require_marker: true
    paths:
    - value: /usr/local/bin/remotepower-agent-mac
      role: Mac agent script when /usr/local/bin is root-owned; already required in the process command line.
      source: https://github.com/tyxak/remotepower/blob/main/client/install-macos.sh
      source_party: first-party
      detect: false
    - value: /Library/PrivilegedHelperTools/remotepower-agent-mac
      role: Alternative hardened Mac path if /usr/local/bin is writable.
      source: https://github.com/tyxak/remotepower/blob/main/client/install-macos.sh
      source_party: first-party
      detect: false
---

# RemotePower

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RemotePower). An exact product CPE mapping was not established during this review. The NVD API was inaccessible from this environment; this is not a claim that no product CVEs exist.

## Application brief

RemotePower is a self-hosted RMM server with Python agents on Windows, Linux and macOS. Agents collect inventory and telemetry, poll for queued commands and support patching, shell actions, service control and optional remote access features. Its controller is installed by the customer; no fixed vendor cloud destination can identify all deployments.

## Endpoint footprint

On Windows the installer places `remotepower-agent-win.py` under `C:\Program Files\RemotePower\` and registers `RemotePowerAgent` as a LocalSystem service; without pywin32 it uses a SYSTEM scheduled task. `python.exe` is contextual only because it is generic. Linux runs `/usr/local/bin/remotepower-agent` through Python 3 in systemd. macOS runs `/usr/local/bin/remotepower-agent-mac` or the safer `/Library/PrivilegedHelperTools/` alternative via LaunchDaemon; the process name `python3` requires the agent script path in its command line. The alternate Mac path is context only until a separate detector can safely cover both.

## Operating system support

- **Windows:** Python Windows service or SYSTEM scheduled-task fallback. ([source](https://github.com/tyxak/remotepower/blob/main/docs/windows-client.md), first party).
- **Linux:** Python agent installed as a systemd service. ([source](https://github.com/tyxak/remotepower/blob/main/client/remotepower-agent.service), first party).
- **macOS:** Python agent installed as a LaunchDaemon. ([source](https://github.com/tyxak/remotepower/blob/main/client/install-macos.sh), first party).

## Network telemetry

Agents initiate outbound HTTPS/TLS heartbeats to the customer-specified server or satellite; an optional push channel uses WebSocket only when enabled. The hostname, CA and port are tenant-configured. Review controller address and CA pinning, then correlate precise script path, service/launchd identity and connection timing.

## Signing certificates

The repository documents source/scripts and signed self-update support, but no universal Windows Authenticode signer or Apple Developer ID for an installed release was established. Inspect locally built or downloaded packages before relying on publisher identity.

## Company and iconography

RemotePower is a public open-source project under the `tyxak` GitHub account, with repository activity beginning in 2026. A commercial legal publisher, headquarters country and formal founding date were not established. Project iconography is repository-controlled and can vary in self-hosted forks.

## Analyst notes

This agent can execute privileged commands, install patches and transfer files. Validate the controller URL and enrollment token custody; a Python process without the script path is not enough. Treat self-hosted web terminal and optional RDP/VNC tunnels as separate exposure surfaces.

## TPRM intake considerations

Assign a controller owner and review TLS/CA setup, MFA, RBAC, command allowlists, audit retention, release-signing keys, backup recovery, satellite trust, agent privilege, patch approval and incident response. Verify how scripts and file transfers are authorized and how endpoint credentials are protected.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:02:47Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research article published in the past six months was verified in this review. This does not establish absence of abuse.

## Sources and credits

- [Product or indicator evidence](https://github.com/tyxak/remotepower) (first party)
- [Product or indicator evidence](https://github.com/tyxak/remotepower/blob/main/client/install-macos.sh) (first party)
- [Product or indicator evidence](https://github.com/tyxak/remotepower/blob/main/client/remotepower-agent.service) (first party)
- [Product or indicator evidence](https://github.com/tyxak/remotepower/blob/main/docs/architecture.md) (first party)
- [Product or indicator evidence](https://github.com/tyxak/remotepower/blob/main/docs/features.md) (first party)
- [Product or indicator evidence](https://github.com/tyxak/remotepower/blob/main/docs/windows-client.md) (first party)
