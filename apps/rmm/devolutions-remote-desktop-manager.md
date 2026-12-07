---
title: Devolutions Remote Desktop Manager
slug: devolutions-remote-desktop-manager
vendor: Devolutions Inc.
website: https://devolutions.net/remote-desktop-manager/
summary: Cross-platform operator console for remote connections and credential-backed sessions.
category: rmm
supported_os:
- name: Windows
  scope: Operator desktop client distributed as EXE/MSI.
  source: https://devolutions.net/remote-desktop-manager/download/
  source_party: first-party
- name: macOS
  scope: Operator desktop client distributed as a universal DMG.
  source: https://devolutions.net/remote-desktop-manager/download/
  source_party: first-party
- name: Linux
  scope: Operator desktop client distributed as DEB, RPM and tar packages.
  source: https://devolutions.net/remote-desktop-manager/download/
  source_party: first-party
indicators:
  binaries:
  - value: RemoteDesktopManager.exe
    role: Installed Windows operator console executable.
    source: https://forum.devolutions.net/topics/41741/rdm-agent-file-association-question
    source_party: first-party
  - value: RemoteDesktopManager_x64.exe
    role: Architecture wrapper installed alongside the primary executable in 2025.1.25.0.
    source: https://forum.devolutions.net/topics/44257/remotedesktopmanagerexe-wont-run--20251250-64bit
    source_party: first-party
    detect: false
  - value: RemoteDesktopManager_ARM64.exe
    role: ARM64 wrapper installed alongside primary executable in 2025.1.25.0.
    source: https://forum.devolutions.net/topics/44257/remotedesktopmanagerexe-wont-run--20251250-64bit
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Devolutions\Remote Desktop Manager\RemoteDesktopManager.exe
    role: Vendor forum default Windows program path, verified in current-era logs.
    source: https://forum.devolutions.net/topics/41741/rdm-agent-file-association-question
    source_party: first-party
  domains:
  - value: devolutions.net
    role: Publisher distribution domain, not the remote-session destination.
    source: https://devolutions.net/remote-desktop-manager/download/
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Devolutions%20Remote%20Desktop%20Manager
  scope_note: No exact current RDM CPE was confirmed during the rate-limited NVD review; do not assign
    CVEs from Devolutions Gateway or Server.
cve_snapshot:
  checked_utc: '2026-12-07T16:59:00Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T16:59:00Z'
platform_indicators:
  Linux:
    processes:
    - value: remotedesktopmanager
      role: Linux launcher name observed on publisher forum; process image may be `RemoteDesktopManager`
        in a package.
      source: https://forum.devolutions.net/topics/51970/crashing-upon-starting-rdp-session
      source_party: first-party
      detect: false
    paths:
    - value: /usr/bin/remotedesktopmanager
      role: Linux launcher path observed in publisher forum; package-specific.
      source: https://forum.devolutions.net/topics/51970/crashing-upon-starting-rdp-session
      source_party: first-party
      detect: false
---

# Devolutions Remote Desktop Manager

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Devolutions%20Remote%20Desktop%20Manager). No exact current RDM CPE was confirmed during the rate-limited NVD review; do not assign CVEs from Devolutions Gateway or Server.

## Application brief

Remote Desktop Manager (RDM) is an operator-side console that centralizes RDP, SSH, VNC, Telnet and many other connection types with credential and workspace integration. It is distinct from Devolutions Gateway, Devolutions Agent and Devolutions Server; installing RDM does not by itself place a remote-access service on the target computer. Native clients exist for Windows, macOS and Linux.

## Endpoint footprint

Windows installations use `RemoteDesktopManager.exe` under `C:\Program Files\Devolutions\Remote Desktop Manager\`; a vendor forum post also names architecture wrappers, which are context only. Linux evidence identifies the `/usr/bin/remotedesktopmanager` launcher, but not a stable underlying process name across package formats, so the Linux values are context only. The macOS DMG is verified, but no current exact app-bundle path or process basename was found; no Mac detection is generated.

## Operating system support

- **Windows:** Operator desktop client distributed as EXE/MSI. ([first-party](https://devolutions.net/remote-desktop-manager/download/)).
- **macOS:** Operator desktop client distributed as a universal DMG. ([first-party](https://devolutions.net/remote-desktop-manager/download/)).
- **Linux:** Operator desktop client distributed as DEB, RPM and tar packages. ([first-party](https://devolutions.net/remote-desktop-manager/download/)).

## Network telemetry

RDM connects to whatever RDP, SSH, VNC or other destinations the operator configures, potentially through Devolutions Gateway or a shared data source. There is no one global remote-session domain. The publisher domain is a download/update lead only. Attribute remote traffic by process, connection profile, configured workspace and user account.

## Signing certificates

A current Windows leaf certificate or exact macOS Team ID for the reviewed release was not verified. The product publisher is Devolutions Inc., but that company name is not asserted as an observed file signer. Check the installed package signatures locally.

## Company and iconography

Devolutions is based in Quebec, Canada. Its current corporate press materials date the company to 2010, while a careers page traces its founder’s initial product work to 2004; the distinction matters for vendor intake. The current RDM download uses blue Devolutions branding and a product-specific RDM icon.

## Analyst notes

RDM is a console rather than a managed-host agent. A detection hit says an operator may have access tools, not that this endpoint accepts unattended inbound sessions. Inspect connection configurations, vault linkage and administrative identity. Portable Windows installs and alternate Linux package formats can change paths.

## TPRM intake considerations

Ask whether RDM uses local, cloud or Devolutions Server data sources; where credentials are stored; vault encryption and access controls; SSO/MFA; privileged-session approval and recording; export and backup; update/signing controls; telemetry; subprocessors; support and breach notification. Scope Gateway, Agent and PAM separately if purchased.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T16:59:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific compromise story published in the six-month window was verified in this pass. Current vendor release notes should still be checked for security fixes before deployment.

## Sources and credits

- [Official RDM download and OS packages](https://devolutions.net/remote-desktop-manager/download/) (first-party)
- [Vendor forum executable path](https://forum.devolutions.net/topics/41741/rdm-agent-file-association-question) (first-party)
- [Vendor forum Windows wrapper names](https://forum.devolutions.net/topics/44257/remotedesktopmanagerexe-wont-run--20251250-64bit) (first-party)
- [Vendor forum Linux launcher](https://forum.devolutions.net/topics/51970/crashing-upon-starting-rdp-session) (first-party)
- [Devolutions corporate press fact](https://devolutions.net/company/press-release/devolutions-unveils-enterprise-ready-device-enrollment-and-centralized-software-management-for-it-teams/) (first-party)
