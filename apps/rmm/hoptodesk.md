---
title: HopToDesk
slug: hoptodesk
category: rmm
summary: Cross-platform remote desktop and file-transfer client with installed or portable modes.
vendor: Begonia Holdings LLC
website: https://www.hoptodesk.com/
supported_os:
- name: Windows
  scope: Installed or portable HopToDesk remote desktop client.
  source: https://help.hoptodesk.com/help
  source_party: first-party
- name: macOS
  scope: HopToDesk remote desktop client package; resident path not verified.
  source: https://help.hoptodesk.com/help
  source_party: first-party
- name: Linux
  scope: HopToDesk remote desktop client package; resident path not verified.
  source: https://help.hoptodesk.com/help
  source_party: first-party
indicators:
  binaries:
  - value: HopToDesk.exe
    role: Windows remote desktop client in installed form.
    source: https://www.advanceduninstaller.com/HopToDesk-52e44d83dab3c892a2ee62b48605dbad-application.htm
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\HopToDesk\HopToDesk.exe
    role: Observed Windows installation image.
    source: https://www.advanceduninstaller.com/HopToDesk-52e44d83dab3c892a2ee62b48605dbad-application.htm
    source_party: third-party
  domains:
  - value: signal.hoptodesk.com
    role: Product service, relay, or distribution host; pair with endpoint process and approved tenant.
    source: https://lolrmm.io/tools/hoptodesk/
    source_party: third-party
  - value: turn.hoptodesk.com
    role: Product service, relay, or distribution host; pair with endpoint process and approved tenant.
    source: https://lolrmm.io/tools/hoptodesk/
    source_party: third-party
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T12:59:08Z'
---

# HopToDesk

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HopToDesk). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

HopToDesk provides remote desktop, screen sharing and file transfer. Operators can run a standalone binary or install a persistent service, and deployments may use public relay infrastructure or a custom self-hosted server. It is an access tool; investigate persistence separately from a one-time attended session. [Begonia Holdings LLC](https://www.hoptodesk.com/) publishes the product; [LOLRMM](https://lolrmm.io/tools/hoptodesk/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `HopToDesk.exe` — Windows remote desktop client in installed form. ([third party](https://www.advanceduninstaller.com/HopToDesk-52e44d83dab3c892a2ee62b48605dbad-application.htm))

**Windows folders and paths**

- `C:\Program Files (x86)\HopToDesk\HopToDesk.exe` — Observed Windows installation image. ([third party](https://www.advanceduninstaller.com/HopToDesk-52e44d83dab3c892a2ee62b48605dbad-application.htm))

**macOS evidence gap.** The publisher supports macOS, but this review did not establish a stable, product-specific resident executable or folder path for that OS. No macOS process/path detection is generated.

**Linux evidence gap.** The publisher supports Linux, but this review did not establish a stable, product-specific resident executable or folder path for that OS. No Linux process/path detection is generated.

## Operating system support

**Windows**, **macOS**, **Linux** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

Public service deployments use HopToDesk signaling and relay hosts, while self-hosted deployments use operator-controlled endpoints. LOLRMM records signal.hoptodesk.com and turn.hoptodesk.com; these are leads, not universal destinations. Pair process and remote host and inspect custom server configuration.

**Reviewed hostname leads**

- `signal.hoptodesk.com` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/hoptodesk/))
- `turn.hoptodesk.com` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/hoptodesk/))

## Signing certificates

A reviewed source reports the signer name **Begonia Holdings LLC** for a product sample ([source](https://lolrmm.io/tools/hoptodesk/)). This is a sample-scoped publisher identity, not a reusable leaf certificate or permission to allow every signed binary. No full leaf certificate chain, serial, SHA-256 fingerprint and expiry were verified for this brief. Validate the installed file's signature before relying on the signer.

## Company and iconography

Begonia Holdings LLC presents HopToDesk as a United States remote-desktop product available since 2022. The official site and release pages carry its purple HopToDesk icon; downloaded or white-label builds may differ in appearance.

## Analyst notes

Vendor help describes Windows, macOS and Linux packaging. The Windows path is an observed installation; portable runs can use arbitrary paths. Current stable macOS and Linux resident executable paths were not independently established, so those operating systems remain support claims without process detectors here.

## TPRM intake considerations

Ask for relay versus self-hosted architecture, encryption and key ownership, technician authentication, unattended access and device passwords, consent, file-transfer controls, session recording, server logs, geography, update source and removal when access is no longer approved.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:59:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [LOLRMM HopToDesk record](https://lolrmm.io/tools/hoptodesk/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [HopToDesk help](https://help.hoptodesk.com/help) (first party)
- [HopToDesk company](https://www.hoptodesk.com/about) (first party)
- [Observed Windows install](https://www.advanceduninstaller.com/HopToDesk-52e44d83dab3c892a2ee62b48605dbad-application.htm) (third party)
