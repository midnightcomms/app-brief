---
title: Carbon Black App Control
slug: carbon-black-app-control
category: endpoint-security
summary: Bit9/Parity lineage application allowlisting and file integrity agent, separate from Carbon Black Cloud
  EDR.
vendor: Broadcom
website: https://www.broadcom.com/products/cybersecurity/endpoint/application-control
supported_os:
- name: Windows
  scope: App Control/Parity Agent Windows service.
  source: https://knowledge.broadcom.com/external/article/286729/
  source_party: first-party
- name: macOS
  scope: Bit9 App Control macOS daemon and CLI.
  source: https://knowledge.broadcom.com/external/article/288438/
  source_party: first-party
- name: Linux
  scope: App Control Linux b9daemon.
  source: https://knowledge.broadcom.com/external/article/286529/
  source_party: first-party
indicators:
  binaries:
  - value: Parity.exe
    role: Core App Control/Parity service
    source: https://knowledge.broadcom.com/external/article/286729/
    source_party: first-party
  paths:
  - value: C:\Program Files (x86)\Bit9\Parity Agent\Parity.exe
    role: Core App Control/Parity service
    source: https://knowledge.broadcom.com/external/article/286729/
    source_party: first-party
  - value: C:\Program Files (x86)\Bit9\Parity Agent\Parity.sys
    role: Kernel driver context
    source: https://knowledge.broadcom.com/external/article/286729/
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: b9cli
      role: Mac App Control administrative CLI; on-demand presence clue
      source: https://knowledge.broadcom.com/external/article/285034/
      source_party: first-party
      detect: false
    - value: b9daemon
      role: Mac App Control daemon; full image path not established
      source: https://knowledge.broadcom.com/external/article/288438/
      source_party: first-party
    paths:
    - value: /Applications/Bit9/Tools/b9cli
      role: Mac App Control administrative CLI; on-demand presence clue
      source: https://knowledge.broadcom.com/external/article/285034/
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: b9daemon
      role: Linux App Control daemon
      source: https://knowledge.broadcom.com/external/article/286529/
      source_party: first-party
    paths:
    - value: /opt/bit9/bin/b9daemon
      role: Linux App Control daemon
      source: https://knowledge.broadcom.com/external/article/286529/
      source_party: first-party
recent_research: []
updated: '2026-12-22'
updated_utc: '2026-12-22T22:23:02Z'
---

# Carbon Black App Control

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:vmware:carbon_black_app_control:8.7.0:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Carbon%20Black%20App%20Control). This historical NVD App Control CPE is not an agent-only identifier and does not cover the current Broadcom release without version review.

## Application brief

App Control applies trust, approval, and execution policy to files; its agent reports file and device state to the App Control server. The package retains Bit9 and Parity names. It is a different endpoint control plane from Carbon Black Cloud Sensor, so similar Carbon Black branding does not merge their binaries or CPEs.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files (x86)\Bit9\Parity Agent\Parity.exe` | Core App Control/Parity service | [vendor](https://knowledge.broadcom.com/external/article/286729/) |
| `C:\Program Files (x86)\Bit9\Parity Agent\Parity.sys` | Kernel driver context (context only) | [vendor](https://knowledge.broadcom.com/external/article/286729/) |

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/Applications/Bit9/Tools/b9cli` | Mac App Control administrative CLI; on-demand presence clue (context only) | [vendor](https://knowledge.broadcom.com/external/article/285034/) |

The [publisher Mac process guide](https://knowledge.broadcom.com/external/article/288438/) names `b9daemon` as the running App Control daemon, but does not print its full current image path. The path-qualified CLI above is an on-demand install clue.

### Linux endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/opt/bit9/bin/b9daemon` | Linux App Control daemon | [vendor](https://knowledge.broadcom.com/external/article/286529/) |

## Network telemetry

The agent exchanges policy, file reputation, and event updates with the organization App Control server. Broadcom documents agent/server communication on TCP 41002. Resolve the configured management FQDN from deployment settings; `b9daemon` or `Parity.exe` plus their package path is stronger evidence than a generic Carbon Black domain.

## Signing certificates

The reviewed current material does not establish an exact Windows Authenticode subject, Mac Developer ID fingerprint, or Linux package signature. The Bit9 folder and Broadcom ownership are not certificate evidence.

## Company and iconography

[Broadcom product material](https://www.broadcom.com/products/cybersecurity/endpoint/application-control) identifies the current publisher. [Carbon Black/Bit9 company history](https://static.carahsoft.com/concrete/files/7115/9354/1867/Transforming_Endpoint_Security_with_VMware_Carbon_Black.pdf) dates Bit9 to 2002 in the U.S.; the product logo can vary between Bit9, Carbon Black, VMware, and Broadcom eras.

## Analyst notes

The vendor names macOS `b9daemon`, but the reviewed public page did not give a full current Mac daemon image path. The Mac b9cli path is an on-demand installation clue and is not emitted as a running-process detector. An older App Control CPE can cover server as well as agent issues; do not infer endpoint exposure from name alone.

## TPRM intake considerations

**Potential risk.** Execution control can stop legitimate software during policy rollout; file inventory and approval data can reveal sensitive workflows. Agent tamper controls and policy signing affect availability.

**Questions and evidence to request.** Request policy mode, approval/change workflow, publisher trust rules, server region, file metadata collection, event retention, admin MFA, agent version by OS, update and rollback controls, outage behavior, and signature evidence.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-22 through 2026-12-22 UTC and associated with the mapped CPE family; checked 2026-12-22T22:10:05Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific security or malware research story was verified in the six-month review window. Recheck current advisories and incident research before treating this as exhaustive.
