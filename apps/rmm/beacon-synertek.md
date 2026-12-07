---
title: Beacon (Synertek)
slug: beacon-synertek
category: rmm
summary: Self-hosted RMM server and cross-platform endpoint agent for inventory and remote actions.
vendor: Synertek Cloud Services project
website: https://github.com/synertek-cloud-services/beacon
supported_os:
- name: Windows
  scope: Windows service installs beacon-agent.exe in Program Files.
  source: https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_windows.go
  source_party: first-party
- name: Linux
  scope: systemd service installs a binary under /usr/local/bin.
  source: https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_unix.go
  source_party: first-party
- name: macOS
  scope: LaunchDaemon installs the agent under /usr/local/bin.
  source: https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_unix.go
  source_party: first-party
indicators:
  binaries:
  - value: beacon-agent.exe
    role: Windows Beacon RMM Agent service image.
    source: https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_windows.go
    source_party: first-party
  paths:
  - value: C:\Program Files\Beacon\beacon-agent.exe
    role: Default Windows service image path.
    source: https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_windows.go
    source_party: first-party
  - value: C:\ProgramData\Beacon\credential.json
    role: Enrollment state; context only.
    source: https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_windows.go
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  Linux:
    processes:
    - value: beacon-agent
      role: Linux Beacon RMM Agent.
      source: https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_unix.go
      source_party: first-party
    paths:
    - value: /usr/local/bin/beacon-agent
      role: Installed Linux agent image.
      source: https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_unix.go
      source_party: first-party
    - value: /etc/systemd/system/beacon-agent.service
      role: Service unit; context only.
      source: https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_unix.go
      source_party: first-party
      detect: false
  macOS:
    processes:
    - value: beacon-agent
      role: macOS Beacon RMM Agent.
      source: https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_unix.go
      source_party: first-party
    paths:
    - value: /usr/local/bin/beacon-agent
      role: Installed macOS agent image.
      source: https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_unix.go
      source_party: first-party
    - value: /Library/LaunchDaemons/com.beacon.agent.plist
      role: LaunchDaemon; context only.
      source: https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_unix.go
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:00:26Z'
---

# Beacon (Synertek)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Beacon+Synertek). No exact Synertek Beacon endpoint-agent CPE was established from the NVD Dictionary keyword review.

## Application brief

[Beacon](https://github.com/synertek-cloud-services/beacon) is a Synertek Cloud Services open-source RMM project. Its endpoint agent connects to a server supplied during installation; the server can coordinate inventory and remote management. The [Windows installer](https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_windows.go) and [Unix installer](https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_unix.go) verify three OS-specific service implementations. [LOLRMM](https://lolrmm.io/tools/beacon-synertek/) independently classifies the product as RMM.

## Endpoint footprint

The [Windows source](https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_windows.go) creates service `BeaconAgent` and installs `C:\Program Files\Beacon\beacon-agent.exe`; credentials are held under ProgramData. [Unix source](https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_unix.go) installs `/usr/local/bin/beacon-agent` on Linux and macOS, with `beacon-agent.service` and `com.beacon.agent.plist` respectively. The same process basename on two Unix platforms is expected; the corresponding absolute path makes the hunt product-specific.

## Operating system support

**Windows**, **Linux**, **macOS**. Deployment type and installer options may change paths.

## Network telemetry

Both [service installers](https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_unix.go) accept a `serverURL` parameter; systemd and launchd definitions carry `--server-url`. No shared vendor-hosted agent endpoint is established. Extract the configured URL from the local service or LaunchDaemon and compare its certificate, owner and network activity against the approved tenant.

## Signing certificates

The reviewed source does not establish a code-signing leaf certificate or common Windows signer for all releases. A GitHub commit signature is not an endpoint binary signing certificate; validate the deployed executable independently.

## Company and iconography

The [Synertek Cloud Services repository](https://github.com/synertek-cloud-services/beacon) is the source of Beacon naming and iconography. Its July 2026 creation date is not a verified legal founding date. Company country of origin and contractual publisher identity require intake confirmation.

## Analyst notes

Correlate Windows BeaconAgent service installation, ProgramData credential state and command-line server URL. On Linux/macOS inspect the service definition for operator-chosen destinations. The name Beacon is shared by unrelated security and software products, so path and repository provenance matter.

## TPRM intake considerations

Request the legal contracting entity, self-hosted deployment diagram, control-plane administrator roles, MFA, remote-action approvals, agent enrollment and credential rotation, update integrity, log retention, and uninstall behavior. Audit the serverURL supplied to every platform installer.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:00:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or malware-research story dated within the six-month window was verified in this review. Historical reporting and the LOLRMM classification remain useful context but are not listed as current findings.

## Credits and sources

- [https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_windows.go](https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_windows.go) (First party; Windows installer)
- [https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_unix.go](https://github.com/synertek-cloud-services/beacon/blob/e3b790b72d18ed6243cc18759839ee2059022f6a/agent/internal/service/install_unix.go) (First party; Linux/macOS installer)
- [https://github.com/synertek-cloud-services/beacon](https://github.com/synertek-cloud-services/beacon) (First party; project identity)
- [https://lolrmm.io/tools/beacon-synertek/](https://lolrmm.io/tools/beacon-synertek/) (Third party; RMM classification)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party; LOLRMM project credit)
