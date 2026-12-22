---
title: Zscaler Client Connector
slug: zscaler-client-connector
category: endpoint-security
summary: Zero trust traffic and DNS forwarding client for Windows, macOS, and Linux.
vendor: Zscaler
website: https://www.zscaler.com/products/zscaler-client-connector
supported_os:
- name: Windows
  scope: Current 64-bit Client Connector service and tunnel.
  source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
  source_party: first-party
- name: macOS
  scope: Client Connector app bundle and tunnel service.
  source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
  source_party: first-party
- name: Linux
  scope: Client Connector daemon and tunnel under /opt/zscaler.
  source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
  source_party: first-party
indicators:
  binaries:
  - value: ZSAService.exe
    role: Core service and watchdog; typical Program Files drive
    source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
    source_party: first-party
  - value: ZSATunnel.exe
    role: Traffic tunnel
    source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
    source_party: first-party
  - value: ZSATray.exe
    role: User interface
    source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
    source_party: first-party
    detect: false
  - value: ZSAUpdater.exe
    role: Auto updater
    source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
    source_party: first-party
    detect: false
  - value: ZDPService.exe
    role: Optional data protection service
    source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Zscaler\ZSAService\ZSAService.exe
    role: Core service and watchdog; typical Program Files drive
    source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
    source_party: first-party
  - value: C:\Program Files\Zscaler\ZSATunnel\ZSATunnel.exe
    role: Traffic tunnel
    source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
    source_party: first-party
  - value: C:\Program Files\Zscaler\ZSATray\ZSATray.exe
    role: User interface
    source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
    source_party: first-party
    detect: false
  - value: C:\Program Files\Zscaler\ZSAUpdater\ZSAUpdater.exe
    role: Auto updater
    source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
    source_party: first-party
    detect: false
  - value: C:\Program Files\Zscaler\ZDP\ZDPService.exe
    role: Optional data protection service
    source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: UPMServiceController
      role: Optional Digital Experience controller
      source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
      source_party: first-party
      detect: false
    - value: ZscalerService
      role: Mac background service
      source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
      source_party: first-party
    - value: ZscalerTunnel
      role: Mac traffic tunnel
      source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
      source_party: first-party
    - value: ZscalerUpdater
      role: Mac updater
      source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/Zscaler/Zscaler.app/
      role: Client Connector application bundle
      source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
      source_party: first-party
    - value: /Library/Application Support/Zscaler/UPM/UPMServiceController
      role: Optional Digital Experience controller
      source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: zsaservice
      role: Core Linux service
      source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
      source_party: first-party
    - value: zstunnel
      role: Linux traffic tunnel
      source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
      source_party: first-party
    - value: ZSTray
      role: Linux UI
      source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
      source_party: first-party
      detect: false
    - value: zsupdater
      role: Linux updater
      source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
      source_party: first-party
      detect: false
    paths:
    - value: /opt/zscaler/bin/zsaservice
      role: Core Linux service
      source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
      source_party: first-party
    - value: /opt/zscaler/bin/zstunnel
      role: Linux traffic tunnel
      source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
      source_party: first-party
    - value: /opt/zscaler/bin/ZSTray
      role: Linux UI
      source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
      source_party: first-party
      detect: false
    - value: /opt/zscaler/bin/zsupdater
      role: Linux updater
      source: https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-22'
updated_utc: '2026-12-22T22:23:02Z'
---

# Zscaler Client Connector

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:zscaler:client_connector:-:*:*:*:*:windows:*:*`, `cpe:2.3:a:zscaler:client_connector:-:*:*:*:*:macos:*:*`, `cpe:2.3:a:zscaler:client_connector:-:*:*:*:*:linux:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Zscaler%20Client%20Connector). NVD has OS-specific Client Connector families; match the installed OS and version. These are not CPEs for the ZIA or ZPA cloud service.

## Application brief

The Client Connector steers device traffic to Zscaler Internet Access and Private Access policies. It can run a tunnel, DNS interception, machine tunnel, or tenant-specific forwarding profile. Presence of a Zscaler browser visit alone does not establish this agent.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files\Zscaler\ZSAService\ZSAService.exe` | Core service and watchdog; typical Program Files drive | [vendor](https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist) |
| `C:\Program Files\Zscaler\ZSATunnel\ZSATunnel.exe` | Traffic tunnel | [vendor](https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist) |
| `C:\Program Files\Zscaler\ZSATray\ZSATray.exe` | User interface (context only) | [vendor](https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist) |
| `C:\Program Files\Zscaler\ZSAUpdater\ZSAUpdater.exe` | Auto updater (context only) | [vendor](https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist) |
| `C:\Program Files\Zscaler\ZDP\ZDPService.exe` | Optional data protection service (context only) | [vendor](https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist) |

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/Applications/Zscaler/Zscaler.app/` | Client Connector application bundle | [vendor](https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist) |
| `/Library/Application Support/Zscaler/UPM/UPMServiceController` | Optional Digital Experience controller (context only) | [vendor](https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist) |

The [publisher process inventory](https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist) separately names `ZscalerService`, `ZscalerTunnel`, and `ZscalerUpdater` as macOS processes. The app bundle is a path clue, while the exact image location for those processes is not printed.

### Linux endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/opt/zscaler/bin/zsaservice` | Core Linux service | [vendor](https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist) |
| `/opt/zscaler/bin/zstunnel` | Linux traffic tunnel | [vendor](https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist) |
| `/opt/zscaler/bin/ZSTray` | Linux UI (context only) | [vendor](https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist) |
| `/opt/zscaler/bin/zsupdater` | Linux updater (context only) | [vendor](https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-processes-allowlist) |

## Network telemetry

The publisher identifies `ZSATunnel` as the traffic-forwarding component and `ZSAService` as its watchdog. Correlate their outbound TLS sessions and policy heartbeat with the enrolled ZIA or ZPA tenant. Zscaler describes an internal carrier-grade NAT range that may move from 100.64.0.0/16 through 100.83.0.0/16; this is local tunnel context, not an external destination or a universal detector.

## Signing certificates

No current Authenticode subject, Mac Developer ID certificate fingerprint, or Linux package-signing key was verified. The macOS bundle identifier `com.zscaler.zscaler` is product identity, not a signing certificate.

## Company and iconography

[Zscaler company history](https://www.zscaler.com/learn/company-faq) dates the publisher to 2007; [its SEC filing](https://ir.zscaler.com/node/15206/ixbrl-viewer) identifies Delaware incorporation and San Jose offices. The desktop icon uses Zscaler branding; derive current art from the product page and use process/image evidence for installation.

## Analyst notes

The Windows 32-bit package uses `%ProgramFiles(x86)%`, and Program Files can be on a non-C drive. The listed C-drive paths are typical 64-bit defaults. ZDX and DLP components are optional. Do not interpret an optional ZDP process as required on every deployment.

## TPRM intake considerations

**Potential risk.** The client can intercept or redirect DNS and web traffic, affect private application access, and inspect traffic according to tenant policy. A policy or tunnel outage can disrupt network availability.

**Questions and evidence to request.** Request tenant and region, enabled ZIA/ZPA/ZDX/DLP features, split-tunnel policy, TLS inspection scope, privileged deployment method, identity integration, administrator roles, logs and retention, update controls, failover behavior, and uninstallation controls.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-22 through 2026-12-22 UTC and associated with the mapped CPE family; checked 2026-12-22T22:10:05Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific security or malware research story was verified in the six-month review window. Recheck current advisories and incident research before treating this as exhaustive.
