---
title: NetMaster
slug: netmaster
category: rmm
summary: Self-hosted Windows remote-management client installed as an automatic netmaster service.
vendor: f3di006 NetMaster project
website: https://github.com/f3di006/NetMaster
supported_os:
- name: Windows
  scope: Official batch installer creates a Windows service.
  source: https://github.com/f3di006/NetMaster/blob/b5dca5f2f11d8a76cda25122e82eb44cdcb07725/ClientInstaller/installer.bat
  source_party: first-party
indicators:
  binaries:
  - value: NetMaster_Client.exe
    role: Windows service executable copied from installer directory.
    source: https://github.com/f3di006/NetMaster/blob/b5dca5f2f11d8a76cda25122e82eb44cdcb07725/ClientInstaller/installer.bat
    source_party: first-party
  paths:
  - value: C:\ProgramData\NetMaster\NetMaster_Client.exe
    role: Installer destination and service image.
    source: https://github.com/f3di006/NetMaster/blob/b5dca5f2f11d8a76cda25122e82eb44cdcb07725/ClientInstaller/installer.bat
    source_party: first-party
  - value: C:\ProgramData\NetMaster\config.ini
    role: Client configuration copied alongside executable; context only.
    source: https://github.com/f3di006/NetMaster/blob/b5dca5f2f11d8a76cda25122e82eb44cdcb07725/ClientInstaller/installer.bat
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators: {}
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:00:26Z'
---

# NetMaster

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NetMaster+RMM). No exact NetMaster RMM client CPE was established from the NVD Dictionary keyword review.

## Application brief

[NetMaster](https://github.com/f3di006/NetMaster) is a self-hosted remote-management project with a Windows client and operator control panel. Its [installer](https://github.com/f3di006/NetMaster/blob/b5dca5f2f11d8a76cda25122e82eb44cdcb07725/ClientInstaller/installer.bat) requires elevation, copies a client binary and config to ProgramData, then starts an automatically launched service. [LOLRMM](https://lolrmm.io/tools/netmaster/) classifies the client as RMM; the first-party installer establishes the endpoint image.

## Endpoint footprint

The [first-party batch installer](https://github.com/f3di006/NetMaster/blob/b5dca5f2f11d8a76cda25122e82eb44cdcb07725/ClientInstaller/installer.bat) copies `NetMaster_Client.exe` and `config.ini` into `C:\ProgramData\NetMaster`, then runs `sc create netmaster` with the executable as service ImagePath. The agent and configuration should be reviewed together. No supported macOS or Linux endpoint package was established in the reviewed project.

## Operating system support

**Windows**. Deployment type and installer options may change paths.

## Network telemetry

The [client installer](https://github.com/f3di006/NetMaster/blob/b5dca5f2f11d8a76cda25122e82eb44cdcb07725/ClientInstaller/installer.bat) copies an operator-supplied `config.ini`; it does not define a single universal remote hostname. Extract network destinations from the installed configuration and confirm they correspond to the approved management server. Do not treat the GitHub project host as agent egress.

## Signing certificates

No verified publisher leaf certificate or signer was established for the Windows client. Confirm the local executable hash, Authenticode status and installer source during investigation.

## Company and iconography

The [NetMaster repository](https://github.com/f3di006/NetMaster) provides product identity and iconography. Its 2024 repository creation is not a corporate founding date. A legal company entity or country of origin was not established.

## Analyst notes

The service name `netmaster` and the ProgramData client/config pair provide stronger evidence than the executable name alone. Review service installation events, the `config.ini` server value, process ancestry and any remote command or file-transfer activity.

## TPRM intake considerations

Ask who operates the panel, where endpoint data is stored, whether operators have MFA and scoped rights, how client configuration is protected, how binaries and updates are authenticated, what commands can be issued, how logs are retained, and how a removed device is unenrolled.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:00:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or malware-research story dated within the six-month window was verified in this review. Historical reporting and the LOLRMM classification remain useful context but are not listed as current findings.

## Credits and sources

- [https://github.com/f3di006/NetMaster/blob/b5dca5f2f11d8a76cda25122e82eb44cdcb07725/ClientInstaller/installer.bat](https://github.com/f3di006/NetMaster/blob/b5dca5f2f11d8a76cda25122e82eb44cdcb07725/ClientInstaller/installer.bat) (First party; service and paths)
- [https://github.com/f3di006/NetMaster](https://github.com/f3di006/NetMaster) (First party; project and visual identity)
- [https://lolrmm.io/tools/netmaster/](https://lolrmm.io/tools/netmaster/) (Third party; RMM classification)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party; LOLRMM project credit)
