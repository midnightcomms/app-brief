---
title: HarfangLab EDR (Hurukai)
slug: harfanglab-edr
category: endpoint-security
summary: HarfangLab Hurukai endpoint detection and response agent with Windows, macOS, and Linux support.
vendor: HarfangLab
website: https://harfanglab.io/edr/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:14:14Z'
supported_os:
- name: Windows
  scope: Hurukai EDR agent for Windows.
  source: https://harfanglab.io/edr/
  source_party: first-party
- name: macOS
  scope: Hurukai EDR agent for macOS.
  source: https://harfanglab.io/edr/
  source_party: first-party
- name: Linux
  scope: Hurukai EDR agent for Linux.
  source: https://harfanglab.io/edr/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: hurukai.exe
    role: Windows Hurukai EDR service agent.
    source: https://harfanglab.io/medias/2026/04/harfanglab-secure-user-guidance-1.2.pdf#page=8
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\HarfangLab\hurukai.exe
    role: Vendor secure user guide default Hurukai binary.
    source: https://harfanglab.io/medias/2026/04/harfanglab-secure-user-guidance-1.2.pdf#page=8
    source_party: first-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /Applications/HarfangLab Hurukai.app/
      role: Mac Hurukai application bundle; exact resident process unverified.
      source: https://harfanglab.io/medias/2026/04/harfanglab-secure-user-guidance-1.2.pdf#page=8
      source_party: first-party
      detect: false
  Linux:
    processes: []
    paths: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HarfangLab%20EDR%20%28Hurukai%29
  scope_note: No exact current Hurukai EDR CPE was established.
cve_snapshot:
  checked_utc: '2026-12-10T16:11:23Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# HarfangLab EDR (Hurukai)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HarfangLab%20EDR%20%28Hurukai%29). No exact current Hurukai EDR CPE was established.


## Application brief

HarfangLab EDR collects endpoint events for detection, hunting, and incident response. The [publisher platform page](https://harfanglab.io/edr/) lists Windows, Linux, and macOS. An [ANSSI certification report](https://messervices.cyber.gouv.fr/visas/ANSSI-CSPN-2024-07-rapport.pdf#page=9) independently examined a Windows Hurukai 3.0.4 agent; this is product validation, not proof of current build coverage on every OS.

## Endpoint footprint

The 2025 [secure user guidance](https://harfanglab.io/medias/2026/04/harfanglab-secure-user-guidance-1.2.pdf#page=8) names `hurukai.exe` and its default `C:\Program Files\HarfangLab\` root; its Mac uninstall section names `/Applications/HarfangLab Hurukai.app`. A recent [5.x package inventory](https://www.advanceduninstaller.com/HarfangLab-Hurukai-agent-3029a3974242ea8bb7c9ce305b439383-application.htm) corroborates the Windows binary/root. Mac and Linux resident executable paths were not independently established, so only Windows process hunts are generated. Reviewed 2026-12-10T16:11:23Z UTC.

## Operating system support

Windows: Hurukai EDR agent for Windows.; macOS: Hurukai EDR agent for macOS.; Linux: Hurukai EDR agent for Linux.

## Network telemetry

Hurukai reports telemetry and receives policy from the configured HarfangLab manager, which can be cloud or on-prem. No universal public-domain beacon was established; verify organization manager and agent enrollment.

## Signing certificates

ANSSI report file details identify HarfangLab as publisher metadata but do not establish a current signer subject, Team ID, or leaf fingerprint. Check current deployed packages.

## Company and iconography

[HarfangLab’s company history](https://harfanglab.io/about/) dates its French founding to 2018, and its [careers page](https://harfanglab.io/career/) places operations in Paris. The brand uses a black/yellow owl and HarfangLab wordmark. Verify the contracting French entity and hosting choice.

## Analyst notes

The ANSSI result is scoped to Windows Hurukai 3.0.4; the current 5.x inventory establishes continuity of name/path, not a new certification. EPP and Guard modules require license confirmation.

## TPRM intake considerations

**Potential risk.** The agent can isolate endpoints and collect sensitive telemetry. Manager hosting and responder access determine third-party risk.

**Questions and evidence to request.** Request current agent/server builds, Mac/Linux package manifests, certification scope, cloud/on-prem region, telemetry/sample retention, response roles/MFA/audit, update signing, EPP module license, and removal controls.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:11:23Z. This is not a claim of zero vulnerabilities.


## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped threat or vulnerability research story in the six-month window passed this review.
