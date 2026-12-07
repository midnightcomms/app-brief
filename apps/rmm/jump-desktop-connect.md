---
title: Jump Desktop Connect
slug: jump-desktop-connect
vendor: Phase Five Systems LLC
website: https://jumpdesktop.com/
summary: Host-side remote access component for Jump Desktop Fluid, RDP and VNC connections on Windows, macOS and
  Linux beta.
supported_os:
- name: Windows
  scope: Connect supports Windows 10 or later on x64 hosts.
  source: https://docs.jumpdesktop.com/connect/install/
  source_party: first-party
- name: macOS
  scope: Connect supports macOS 10.15 or later; screen-control permissions are required.
  source: https://docs.jumpdesktop.com/connect/install/
  source_party: first-party
- name: Linux
  scope: Connect is beta on x86-64 or ARM64 Linux with Wayland or X11 and supported package managers.
  source: https://docs.jumpdesktop.com/connect/install/
  source_party: first-party
indicators:
  binaries:
  - value: JumpConnect.exe
    role: Windows Connect host component
    source: https://docs.jumpdesktop.com/deployment/connect-mass-deployment/
    source_party: first-party
    detect: true
  - value: JumpConnectCli.exe
    role: Windows host enrollment utility
    source: https://docs.jumpdesktop.com/deployment/connect-mass-deployment/
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\Phase Five Systems\Jump Desktop Connect\
    role: Versioned Windows Connect installation tree
    source: https://www.advanceduninstaller.com/Jump-Desktop-Connect-556f96df75ed17ebc8b5473510992314-application.htm
    source_party: third-party
    detect: true
  - value: C:\Program Files\Phase Five Systems\Jump Desktop Connect\
    role: Alternate Windows installation tree
    source: https://www.systemlookup.com/O23/7644-JumpConnect_exe.html
    source_party: third-party
    detect: true
  domains:
  - value: neuron.jumpdesktop.com
    role: Required Connect cloud endpoint
    source: https://docs.jumpdesktop.com/deployment/network/requirements/
    source_party: first-party
    detect: true
  - value: api.jumpdesktop.com
    role: Required Connect API endpoint
    source: https://docs.jumpdesktop.com/deployment/network/requirements/
    source_party: first-party
    detect: true
  certificates: []
recent_research: []
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:07:35Z'
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: JumpConnect
      role: Mac Connect native process
      source: https://docs.jumpdesktop.com/deployment/connect-mass-deployment/
      source_party: first-party
      detect: true
    paths:
    - value: /Applications/Jump Desktop Connect.app/Contents/MacOS/JumpConnect
      role: Mac Connect executable
      source: https://docs.jumpdesktop.com/deployment/connect-mass-deployment/
      source_party: first-party
      detect: true
  Linux:
    processes:
    - value: jumpconnect
      role: Linux Connect native process
      source: https://docs.jumpdesktop.com/connect/install/
      source_party: first-party
      detect: true
    paths:
    - value: /usr/libexec/jump/jumpconnect
      role: Linux Connect executable
      source: https://docs.jumpdesktop.com/connect/install/
      source_party: first-party
      detect: true
---

# Jump Desktop Connect

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Jump+Desktop+Connect). The reviewed NVD search did not return an exact current CPE for the Jump Desktop Connect endpoint component. This is a mapping gap, not a verified zero-vulnerability claim; sibling products and server components are excluded.

## Application brief

Jump Desktop Connect is installed on a host that technicians or users will access from a Jump Desktop viewer. The [vendor installation guide](https://docs.jumpdesktop.com/connect/install/) documents Windows, macOS and a Linux beta, account or Connect Code enrollment, and package-manager updates on Linux. Fluid sessions can use direct UDP or cloud relays; RDP and VNC tunneling are optional deployment settings in the [mass-deployment guide](https://docs.jumpdesktop.com/deployment/connect-mass-deployment/). The host component is the relevant persistence signal; a viewer-only Jump Desktop installation does not imply the machine is remotely accessible.

## Endpoint footprint

The [vendor deployment guide](https://docs.jumpdesktop.com/deployment/connect-mass-deployment/) identifies `JumpConnect.exe` and `JumpConnectCli.exe` on Windows and says `HKLM\SOFTWARE\Jump Desktop\Connect\Shared\ConnectPath` resolves the installed location. Independent Windows installer inventory shows versioned `Phase Five Systems\Jump Desktop Connect` folders; these paths are a guard, not an assertion that every release uses them. The vendor gives exact native executables `/Applications/Jump Desktop Connect.app/Contents/MacOS/JumpConnect` on macOS and `/usr/libexec/jump/jumpconnect` on Linux beta. The [service-status guide](https://docs.jumpdesktop.com/troubleshooting/computer-offline/) documents the Windows Connect service, Mac launchd service and Linux `jump-connect` systemd service.

## Network telemetry

The [network requirements](https://docs.jumpdesktop.com/deployment/network/requirements/) list `neuron.jumpdesktop.com` and `api.jumpdesktop.com` on TCP 443 as required Connect cloud hosts. Sign-in and updates use additional hosts; a direct Fluid connection uses a host UDP range and may relay when direct reachability fails. The generated Windows network query requires the Connect process as initiator. Cloudless Fluid Enterprise deployments may not contact these cloud hosts, so absence of DNS is not absence of Connect.

## Signing certificates

A [third-party Windows sample record](https://www.herdprotect.com/jumpconnect.exe-1f59059e265b957fb6fa1ea2ffc4fad1151c84a2.aspx) reports `Phase Five Systems LLC` as the signer of a historical `JumpConnect.exe`. The sample does not establish the leaf certificate on a current installation. Inspect the locally installed image's certificate and trust state before an allow rule.

## Company and iconography

The [US trademark record](https://uspto.report/TM/77964579) identifies Phase Five Systems LLC and a Dubai, United Arab Emirates address. [Kompass](https://xk.kompass.com/c/phase-five-systems-llc/ae813453/) matches the company to `jumpdesktop.com` and lists 1998 as the establishment year; treat this third-party date as a company-level lead, not the Connect product launch. Official Jump Desktop pages are the source for current iconography and branding.

## Analyst notes

Determine whether this is a managed host or a viewer-only workstation. On Windows, inspect `ConnectPath` and the `JumpConnect` service; on Mac/Linux, check the exact host executable and service. Review enrolled Jump accounts, Connect Codes, direct-connection configuration and remote session logs before deciding whether the host was intentionally exposed.

## TPRM intake considerations

**Risk scenario.** An unauthorized Connect enrollment can create unattended remote access even when the executable and network endpoints are legitimate. Direct connections and cloud relays have different network and data-flow implications.

**Intake evidence to request.**

- Identify the Jump Teams or personal account, host enrollment method, user and admin roles, MFA, access-group rules, and whether unattended access is permitted.
- Confirm which of Fluid, RDP, VNC, relays and Cloudless Fluid are enabled, and define an approved host UDP range.
- Request session audit retention, device approval, host update policy, data residency, subprocessor and incident-notification terms.
- Verify offboarding by removing remote-access users and Connect Codes, revoking access groups and uninstalling host agents on every supported OS.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:58:20Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research article published in the past six calendar months was verified at review time. This is a research result, not evidence of no abuse.

## Sources and credits

[LOLRMM](https://lolrmm.io/tools/jump-desktop/) supplied the RMM catalog lead. Product-specific endpoint and business facts are linked in the sections above; first-party and third-party provenance is marked in the structured inventory.
