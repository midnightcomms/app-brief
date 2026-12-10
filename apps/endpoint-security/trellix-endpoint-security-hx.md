---
title: Trellix Endpoint Security (HX)
slug: trellix-endpoint-security-hx
category: endpoint-security
summary: Trellix HX xAgent endpoint detection and response lineage inherited from FireEye, separate from Trellix
  ENS.
vendor: Trellix
website: https://www.trellix.com/en-us/products/endpoint-security.html
updated: '2026-12-10'
updated_utc: '2026-12-10T16:11:23Z'
supported_os:
- name: Windows
  scope: HX xAgent for Windows.
  source: https://docs.trellix.com/docs/the-endpoint-security-hx-platform-1
  source_party: first-party
- name: macOS
  scope: HX xAgent for supported Mac versions.
  source: https://docs.trellix.com/docs/before-you-install-or-upgrade-the-agent-software
  source_party: first-party
- name: Linux
  scope: HX xAgent for supported Linux distributions.
  source: https://docs.trellix.com/docs/installing-linux-agents-using-a-golden-image
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: xagt.exe
    role: Windows HX xAgent service.
    source: https://docs.trellix.com/docs/before-you-install-or-upgrade-the-agent-software
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files (x86)\FireEye\xagt\xagt.exe
    role: Trellix interoperability guide identifies HX image path.
    source: https://docs.trellix.com/docs/endpoint-forensics-bridge-product-guide
    source_party: first-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: xagt
      role: Mac HX xAgent process.
      source: https://docs.trellix.com/docs/uninstalling-macos-agent-software
      source_party: first-party
      detect: true
    paths:
    - value: /Library/FireEye/xagt/
      role: Mac HX xAgent application directory.
      source: https://docs.trellix.com/docs/before-you-install-or-upgrade-the-agent-software
      source_party: first-party
      detect: true
  Linux:
    processes:
    - value: xagt
      role: Linux HX xAgent binary.
      source: https://docs.trellix.com/docs/installing-linux-agents-using-a-golden-image
      source_party: first-party
      detect: true
    paths:
    - value: /opt/fireeye/bin/xagt
      role: Linux HX xAgent binary path.
      source: https://docs.trellix.com/docs/installing-linux-agents-using-a-golden-image
      source_party: first-party
      detect: true
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trellix%20Endpoint%20Security%20%28HX%29
  scope_note: No exact current Trellix HX xAgent CPE was established; FireEye historical records need version mapping.
cve_snapshot:
  checked_utc: '2026-12-10T16:11:23Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# Trellix Endpoint Security (HX)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trellix%20Endpoint%20Security%20%28HX%29). No exact current Trellix HX xAgent CPE was established; FireEye historical records need version mapping.


## Application brief

Endpoint Security (HX) is the FireEye-derived Trellix sensor that streams endpoint events and accepts investigation/containment actions from the HX server. The [Trellix architecture](https://docs.trellix.com/docs/the-endpoint-security-hx-platform-1) explicitly separates the HX xAgent from ENS malware-protection products; both can coexist.

## Endpoint footprint

The 2026 [Trellix agent guidance](https://docs.trellix.com/docs/before-you-install-or-upgrade-the-agent-software) names Windows `xagt.exe`, Mac `/Library/FireEye/xagt/`, and Linux `/opt/fireeye/`; a separate [Linux install guide](https://docs.trellix.com/docs/installing-linux-agents-using-a-golden-image) invokes `/opt/fireeye/bin/xagt`. The [Windows coexistence guide](https://docs.trellix.com/docs/endpoint-forensics-bridge-product-guide) gives the exact `C:\Program Files (x86)\FireEye\xagt\xagt.exe` path. FireEye strings remain normal in current installations. Reviewed 2026-12-10T16:11:23Z UTC.

## Operating system support

Windows: HX xAgent for Windows.; macOS: HX xAgent for supported Mac versions.; Linux: HX xAgent for supported Linux distributions.

## Network telemetry

HX agents communicate with a configured HX server for policy, IOC content, events, and response. Destination host depends on deployment; FireEye/Trellix public website DNS is not agent presence proof.

## Signing certificates

No current leaf signer or Mac Team ID was verified. The legacy FireEye directory is package lineage, not an instruction to trust any file with that path.

## Company and iconography

[Trellix](https://www.trellix.com/en-us/about.html) is a U.S. security company launched from the McAfee Enterprise and FireEye combination in 2022. Trellix uses a green/purple wordmark; HX packages may retain FireEye iconography and service names.

## Analyst notes

Do not merge HX with Trellix ENS or Trellix Forensics Bridge. Mac agent paths differ by major version; confirm package version before exact-file searches.

## TPRM intake considerations

**Potential risk.** HX can acquire files and isolate hosts through a central console. Access controls and telemetry retention govern impact.

**Questions and evidence to request.** Request HX agent/server builds, exact OS matrix, management mode and region, response roles/MFA/audit, telemetry and file acquisition policy, Mac permissions, Linux package support, signing chain, and offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:11:23Z. This is not a claim of zero vulnerabilities.


## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped threat or vulnerability research story in the six-month window passed this review.
