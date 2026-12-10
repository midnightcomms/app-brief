---
title: Cynet 360 AutoXDR
slug: cynet-360-autoxdr
category: endpoint-security
summary: Cynet 360 AutoXDR prevention and response agent for managed Windows, macOS, and Linux endpoints.
vendor: Cynet Security
website: https://www.cynet.com/platform/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:14:14Z'
supported_os:
- name: Windows
  scope: Cynet 360 Windows agent and optional modules.
  source: https://www.cynet.com/cynet-responsible-disclosure-policy/
  source_party: first-party
- name: macOS
  scope: Cynet 360 Mac agent; features vary.
  source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
  source_party: third-party
- name: Linux
  scope: Cynet 360 Linux agent; features vary.
  source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: CynetEPS.exe
    role: Primary Cynet Scanner agent process.
    source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
    source_party: third-party
    detect: true
  - value: CynetMS.exe
    role: Cynet monitoring module; feature-dependent.
    source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
    source_party: third-party
    detect: false
  paths:
  - value: C:\Windows\CynetEPS.exe
    role: Observed Cynet Scanner location across multiple Windows builds.
    source: https://processchecker.com/file/CynetEPS.exe.html
    source_party: third-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: CynetEPS
      role: Mac Cynet agent process in third-party exclusion inventory.
      source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
      source_party: third-party
      detect: true
    paths:
    - value: /opt/Cynet/CynetEPS
      role: Mac Cynet agent executable path in third-party inventory.
      source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
      source_party: third-party
      detect: true
  Linux:
    processes:
    - value: CynetEPS
      role: Linux Cynet agent process in third-party exclusion inventory.
      source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
      source_party: third-party
      detect: true
    paths:
    - value: /opt/Cynet/CynetEPS
      role: Linux Cynet agent executable path in third-party inventory.
      source: https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902
      source_party: third-party
      detect: true
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Cynet%20360%20AutoXDR
  scope_note: No exact current Cynet 360 AutoXDR endpoint-agent CPE was established.
cve_snapshot:
  checked_utc: '2026-12-10T16:11:23Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# Cynet 360 AutoXDR

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Cynet%20360%20AutoXDR). No exact current Cynet 360 AutoXDR endpoint-agent CPE was established.


## Application brief

Cynet 360 AutoXDR is an integrated prevention, EDR, and response platform. A [Fortinet interoperability inventory](https://community.fortinet.com/fortidlp-66/technical-tip-common-security-and-it-tool-exclusions-200902) lists Cynet endpoint components by OS; this is third-party operational evidence, not a vendor statement of identical module parity.

## Endpoint footprint

Windows `CynetEPS.exe` and optional `CynetMS.exe` are in the Fortinet exclusion table. An independent [file observation](https://processchecker.com/file/CynetEPS.exe.html) locates `C:\Windows\CynetEPS.exe` across multiple builds. The Fortinet table identifies Mac/Linux `/opt/Cynet/CynetEPS`. Validate the package signer and tenant enrollment; `CynetMS.exe` alone can reflect a partial module. Reviewed 2026-12-10T16:11:23Z UTC.

## Operating system support

Windows: Cynet 360 Windows agent and optional modules.; macOS: Cynet 360 Mac agent; features vary.; Linux: Cynet 360 Linux agent; features vary.

## Network telemetry

Cynet agents report to configured cloud or private management. No current tenant-independent FQDN was verified as an exclusive endpoint indicator; correlate process, destination, and known console.

## Signing certificates

Third-party metadata names Cynet Security Ltd for some Windows builds, but that is file vendor metadata, not a verified signing certificate. Obtain current leaf signatures per OS.

## Company and iconography

[Cynet’s 2016 company announcement](https://www.cynet.com/wp-content/uploads/2017/02/Press-Release-Cynet-Lazarus-Investment.pdf#page=1) says the company was founded in Israel in 2015 and identifies Cynet 360 as its flagship product at that time. Current 360 AutoXDR uses the turquoise Cynet symbol and wordmark; verify today’s contracting entity and hosting region.

## Analyst notes

Paths on Mac/Linux are third-party exclusion evidence and should be validated against current installer packages. Avoid using a generic Cynet cloud hostname as proof of installation.

## TPRM intake considerations

**Potential risk.** Endpoint prevention and remote response can quarantine or isolate hosts; management-plane compromise has estate-wide impact.

**Questions and evidence to request.** Request exact build and modules per OS, package manifest and signing, tenant region, sample/telemetry fields and retention, response permissions/MFA/audit, exclusions, update controls, and removal procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:11:23Z. This is not a claim of zero vulnerabilities.


## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped threat or vulnerability research story in the six-month window passed this review.
