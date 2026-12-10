---
title: eScan Endpoint Security
slug: escan-endpoint-security
category: endpoint-security
summary: MicroWorld centrally managed eScan corporate endpoint security with Windows, Mac, and Linux client modules.
vendor: MicroWorld Technologies
website: https://www.escanav.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:14:14Z'
supported_os:
- name: Windows
  scope: eScan Endpoint Security Windows client, version-dependent modules.
  source: https://download1.mwti.net/marketing/New_Artworks/eScan14/QRG/PDF/eScan-Endpoint-Security-Hybrid.pdf#page=12
  source_party: first-party
- name: macOS
  scope: eScan Mac managed client; vendor guide covers this OS.
  source: https://download1.mwti.net/marketing/New_Artworks/eScan14/QRG/PDF/eScan-Endpoint-Security-Hybrid.pdf#page=12
  source_party: first-party
- name: Linux
  scope: eScan Linux managed client; module parity differs.
  source: https://download1.mwti.net/marketing/New_Artworks/eScan14/QRG/PDF/eScan-Endpoint-Security-Hybrid.pdf#page=12
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: avpmapp.exe
    role: eScan file-monitoring process, shared across eScan corporate editions.
    source: https://wiki.escanav.com/wiki/index.php/Escan/english/eScan-Troubleshooting/General
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files (x86)\eScan\
    role: Vendor default 64-bit eScan Endpoint Security installation directory.
    source: https://download1.mwti.net/marketing/New_Artworks/eScan14/UserGuide/eScan-Endpoint-Security-UG.pdf#page=7
    source_party: first-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths: []
  Linux:
    processes: []
    paths: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=eScan%20Endpoint%20Security
  scope_note: No exact current eScan Endpoint Security CPE was established; eScan consumer and Corporate 360 records
    require separate product/version review.
cve_snapshot:
  checked_utc: '2026-12-10T16:11:23Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# eScan Endpoint Security

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=eScan%20Endpoint%20Security). No exact current eScan Endpoint Security CPE was established; eScan consumer and Corporate 360 records require separate product/version review.


## Application brief

MicroWorld eScan Endpoint Security provides centrally managed anti-malware and endpoint policies. The [corporate quick reference](https://download1.mwti.net/marketing/New_Artworks/eScan14/QRG/PDF/eScan-Endpoint-Security-Hybrid.pdf#page=12) separates Windows modules from Linux and Mac client modules; feature parity should be checked by agent build and license.

## Endpoint footprint

[eScan troubleshooting](https://wiki.escanav.com/wiki/index.php/Escan/english/eScan-Troubleshooting/General) associates `avpmapp.exe` with eScan Endpoint Security, and the [vendor endpoint guide](https://download1.mwti.net/marketing/New_Artworks/eScan14/UserGuide/eScan-Endpoint-Security-UG.pdf#page=7) gives `C:\Program Files (x86)\eScan\` as the 64-bit default. This is a shared eScan engine fingerprint: check installed display name and management policy before identifying the Endpoint Security edition. The reviewed Mac/Linux material confirms clients but does not establish native process images, so no Mac/Linux detector is generated. Reviewed 2026-12-10T16:11:23Z UTC.

## Operating system support

Windows: eScan Endpoint Security Windows client, version-dependent modules.; macOS: eScan Mac managed client; vendor guide covers this OS.; Linux: eScan Linux managed client; module parity differs.

## Network telemetry

Endpoints can receive updates through an eScan management server or configured update source. The management host is deployment-specific. Do not treat all `escanav.com` traffic as installation evidence.

## Signing certificates

No current eScan Endpoint Security package-specific signer or certificate fingerprint was established; verify each OS package on-host.

## Company and iconography

[MicroWorld’s company history](https://escanav.com/en/about-us/escan-aboutus.asp) says it began operations in 1993 and was incorporated in the United States, with global offices and significant India operations. The red eScan shield is a product mark under MicroWorld. Verify the contracting MicroWorld entity for a specific deployment.

## Analyst notes

The Windows `avpmapp.exe` detector is a product-family lead, not proof of Endpoint Security license. Product versions and platform modules differ; require management-console inventory for edition attribution.

## TPRM intake considerations

**Potential risk.** Protection, remote policy, and update distribution affect file integrity and data flow. Shared consumer/corporate binaries can cause false edition attribution.

**Questions and evidence to request.** Request exact edition/build, Mac/Linux binary manifests, management server and update chain, cloud/sample destinations, admin roles, data retention, signer chain, quarantine policy, and uninstall process.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:11:23Z. This is not a claim of zero vulnerabilities.


## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped threat or vulnerability research story in the six-month window passed this review.
