---
title: FortiClient
slug: forticlient
category: endpoint-security
summary: Fortinet managed endpoint security and zero trust client, including VPN, web filtering, and optional AV.
vendor: Fortinet
website: https://www.fortinet.com/products/endpoint-security/forticlient
supported_os:
- name: Windows
  scope: FortiClient endpoint agent; feature modules depend on EMS policy.
  source: https://community.fortinet.com/forticlient-4/technical-tip-paths-to-be-excluded-in-3rd-party-security-applications-when-running-forticlient-fortisase-agent-concurrently-208780
  source_party: first-party
- name: macOS
  scope: FortiClient Mac service and GUI components.
  source: https://docs.fortinet.com/document/forticlient/7.4.7/administration-guide/234949
  source_party: first-party
- name: Linux
  scope: FortiClient Linux package with /opt/forticlient installation.
  source: https://docs.fortinet.com/document/forticlient/7.4.7/administration-guide/41299/forticlient-linux-cli-commands
  source_party: first-party
indicators:
  binaries:
  - value: FortiESNAC.exe
    role: Endpoint control and EMS telemetry component
    source: https://community.fortinet.com/forticlient-4/technical-tip-paths-to-be-excluded-in-3rd-party-security-applications-when-running-forticlient-fortisase-agent-concurrently-208780
    source_party: first-party
  - value: FortiClient.exe
    role: Windows GUI
    source: https://community.fortinet.com/forticlient-4/technical-tip-paths-to-be-excluded-in-3rd-party-security-applications-when-running-forticlient-fortisase-agent-concurrently-208780
    source_party: first-party
    detect: false
  - value: FortiTray.exe
    role: Windows tray service
    source: https://community.fortinet.com/forticlient-4/technical-tip-paths-to-be-excluded-in-3rd-party-security-applications-when-running-forticlient-fortisase-agent-concurrently-208780
    source_party: first-party
    detect: false
  - value: FortiGuardAgent.exe
    role: Optional web filter service
    source: https://community.fortinet.com/forticlient-4/technical-tip-paths-to-be-excluded-in-3rd-party-security-applications-when-running-forticlient-fortisase-agent-concurrently-208780
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Fortinet\FortiClient\FortiESNAC.exe
    role: Endpoint control and EMS telemetry component
    source: https://community.fortinet.com/forticlient-4/technical-tip-paths-to-be-excluded-in-3rd-party-security-applications-when-running-forticlient-fortisase-agent-concurrently-208780
    source_party: first-party
  - value: C:\Program Files\Fortinet\FortiClient\FortiClient.exe
    role: Windows GUI
    source: https://community.fortinet.com/forticlient-4/technical-tip-paths-to-be-excluded-in-3rd-party-security-applications-when-running-forticlient-fortisase-agent-concurrently-208780
    source_party: first-party
    detect: false
  - value: C:\Program Files\Fortinet\FortiClient\FortiTray.exe
    role: Windows tray service
    source: https://community.fortinet.com/forticlient-4/technical-tip-paths-to-be-excluded-in-3rd-party-security-applications-when-running-forticlient-fortisase-agent-concurrently-208780
    source_party: first-party
    detect: false
  - value: C:\Program Files\Fortinet\FortiClient\FortiGuardAgent.exe
    role: Optional web filter service
    source: https://community.fortinet.com/forticlient-4/technical-tip-paths-to-be-excluded-in-3rd-party-security-applications-when-running-forticlient-fortisase-agent-concurrently-208780
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: fctservctl
      role: Mac service controller
      source: https://docs.fortinet.com/document/forticlient/7.4.7/administration-guide/234949
      source_party: first-party
    - value: epctrl
      role: Mac endpoint control
      source: https://docs.fortinet.com/document/forticlient/7.4.7/administration-guide/234949
      source_party: first-party
    - value: fmon
      role: Optional Mac AV scanner
      source: https://docs.fortinet.com/document/forticlient/7.4.7/administration-guide/234949
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Application Support/Fortinet/FortiClient/bin/fctservctl
      role: Mac service controller
      source: https://docs.fortinet.com/document/forticlient/7.4.7/administration-guide/234949
      source_party: first-party
    - value: /Library/Application Support/Fortinet/FortiClient/bin/epctrl
      role: Mac endpoint control
      source: https://docs.fortinet.com/document/forticlient/7.4.7/administration-guide/234949
      source_party: first-party
    - value: /Library/Application Support/Fortinet/FortiClient/bin/fmon
      role: Optional Mac AV scanner
      source: https://docs.fortinet.com/document/forticlient/7.4.7/administration-guide/234949
      source_party: first-party
      detect: false
  Linux:
    processes: []
    paths:
    - value: /opt/forticlient/
      role: Linux install folder; exact 7.4.7 process image not established
      source: https://docs.fortinet.com/document/forticlient/7.4.7/administration-guide/41299/forticlient-linux-cli-commands
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-22'
updated_utc: '2026-12-22T22:23:02Z'
---

# FortiClient

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:fortinet:forticlient:7.2.11:*:*:*:*:windows:*:*`, `cpe:2.3:a:fortinet:forticlient:7.4.4:*:*:*:*:macos:*:*`, `cpe:2.3:a:fortinet:forticlient:7.2.13:*:*:*:*:linux:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FortiClient). These are example version-and-OS-specific NVD FortiClient CPEs. They do not represent the separate FortiClient EMS server, FortiDLP Agent, FortiEDR Collector, or every current 7.4/8.0 client build.

## Application brief

FortiClient is a modular endpoint agent managed by FortiClient EMS or FortiClient Cloud. Depending on license and policy, it provides zero trust telemetry, VPN, web filtering, vulnerability scanning, and antivirus. This one card covers the shared FortiClient binaries; FortiDLP Agent and FortiEDR Collector are separate products.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files\Fortinet\FortiClient\FortiESNAC.exe` | Endpoint control and EMS telemetry component | [vendor](https://community.fortinet.com/forticlient-4/technical-tip-paths-to-be-excluded-in-3rd-party-security-applications-when-running-forticlient-fortisase-agent-concurrently-208780) |
| `C:\Program Files\Fortinet\FortiClient\FortiClient.exe` | Windows GUI (context only) | [vendor](https://community.fortinet.com/forticlient-4/technical-tip-paths-to-be-excluded-in-3rd-party-security-applications-when-running-forticlient-fortisase-agent-concurrently-208780) |
| `C:\Program Files\Fortinet\FortiClient\FortiTray.exe` | Windows tray service (context only) | [vendor](https://community.fortinet.com/forticlient-4/technical-tip-paths-to-be-excluded-in-3rd-party-security-applications-when-running-forticlient-fortisase-agent-concurrently-208780) |
| `C:\Program Files\Fortinet\FortiClient\FortiGuardAgent.exe` | Optional web filter service (context only) | [vendor](https://community.fortinet.com/forticlient-4/technical-tip-paths-to-be-excluded-in-3rd-party-security-applications-when-running-forticlient-fortisase-agent-concurrently-208780) |

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/Library/Application Support/Fortinet/FortiClient/bin/fctservctl` | Mac service controller | [vendor](https://docs.fortinet.com/document/forticlient/7.4.7/administration-guide/234949) |
| `/Library/Application Support/Fortinet/FortiClient/bin/epctrl` | Mac endpoint control | [vendor](https://docs.fortinet.com/document/forticlient/7.4.7/administration-guide/234949) |
| `/Library/Application Support/Fortinet/FortiClient/bin/fmon` | Optional Mac AV scanner (context only) | [vendor](https://docs.fortinet.com/document/forticlient/7.4.7/administration-guide/234949) |

### Linux endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/opt/forticlient/` | Linux install folder; exact 7.4.7 process image not established (context only) | [vendor](https://docs.fortinet.com/document/forticlient/7.4.7/administration-guide/41299/forticlient-linux-cli-commands) |

The [7.4.7 Linux CLI guide](https://docs.fortinet.com/document/forticlient/7.4.7/administration-guide/41299/forticlient-linux-cli-commands) names the `forticlient epctrl` management command and says EMS telemetry enables licensed features, but does not print a current running process image. This is an explicit Linux process research gap; the install folder is contextual only.

## Network telemetry

Endpoint control registers to EMS or FortiClient Cloud. VPN and web filtering introduce additional Fortinet or organization-specific connections. Join `FortiESNAC.exe` and Mac `epctrl` with the configured EMS tenant, client profile, module status, and VPN gateway. A FortiGuard update request alone does not establish EMS enrollment.

## Signing certificates

The Fortinet documentation reviewed here gives exact process paths but no current Authenticode subject, Apple Team ID, or Linux package certificate fingerprint. Validate deployed images and package signatures before signer-only hunting.

## Company and iconography

[Fortinet SEC filings](https://www.sec.gov/Archives/edgar/data/1262039/000126203923000010/ftnt-20221231.htm) record Delaware incorporation in 2000. The FortiClient tray icon uses Fortinet branding, but optional modules and EMS status require service and console checks.

## Analyst notes

The vendor documents the Linux installation tree but this review did not establish a current 7.4.7 running Linux executable name; no Linux process detector is emitted. `fmon` is optional AV, not a baseline on every package. A Standalone VPN-only package can share FortiClient process names but lacks enterprise protection enrollment.

## TPRM intake considerations

**Potential risk.** Modules can intercept traffic, scan files, and block access. Tenant and profile settings determine actual data collection and outage behavior, so binary presence alone cannot characterize risk.

**Questions and evidence to request.** Request FortiClient edition and license, EMS/Cloud tenant, enabled modules by OS, VPN/SWG routing, telemetry and file retention, region, policy exceptions, update/signing controls, administrator MFA, tamper protection, emergency access, and decommissioning.

## CVEs published in the past six months

**NVD count for mapped CPE: 1.** CVEs published from 2026-06-22 through 2026-12-22 UTC and associated with the mapped CPE family; checked 2026-12-22T22:10:05Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-70465](https://nvd.nist.gov/vuln/detail/CVE-2026-70465) | 2026-08-12 | A buffer copy without checking size of input ('classic buffer overflow') vulnerability in Fortinet FortiClientWindows 7.4.0 through 7.4.3, FortiClientWindows 7.2.0 through 7.2.11 may allow an unauthenticated attacker in a position to alter or craft DNS responses to the targeted host to execute arbitrary code via malicious packets. | 8.1 (v3.1, HIGH) |

## Threat intelligence and security research

No product-specific security or malware research story was verified in the six-month review window. Recheck current advisories and incident research before treating this as exhaustive.
