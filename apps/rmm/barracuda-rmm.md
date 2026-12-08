---
title: Barracuda RMM Device Manager
slug: barracuda-rmm
vendor: Barracuda Networks, Inc.
website: https://www.barracuda.com/products/msp/network-protection/rmm
summary: Windows and macOS monitoring agent for the Barracuda RMM service, formerly Managed Workplace.
category: rmm
supported_os:
- name: Windows
  scope: Device Manager agent with MWExpertSystem service on managed Windows device.
  source: https://documentation.campus.barracuda.com/wiki/spaces/BRMM20261/pages/670728308/Device%2BManager%2BArchitecture%2B-%2BHosted
  source_party: first-party
- name: macOS
  scope: Device Manager package for managed macOS devices; installed process path not yet verified.
  source: https://documentation.campus.barracuda.com/wiki/spaces/BRMM20261/pages/670728262/Installing%2BDevice%2BManager%2B-%2BOn%2BPremise
  source_party: first-party
indicators:
  binaries:
  - value: MWExpertSystem.exe
    role: Device Manager Windows service executable; observed under Barracuda RMM product directory.
    source: https://processchecker.com/file/MWExpertSystem.exe.html
    source_party: third-party
    detect: true
  - value: DMSetup.exe
    role: Windows Device Manager installer, not a persistent agent.
    source: https://documentation.campus.barracuda.com/wiki/spaces/BRMM20261/pages/670728262/Installing%2BDevice%2BManager%2B-%2BOn%2BPremise
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\Barracuda RMM\Device Manager\bin\MWExpertSystem.exe
    role: Observed Windows Device Manager service path.
    source: https://processchecker.com/file/MWExpertSystem.exe.html
    source_party: third-party
    detect: true
  - value: C:\Program Files (x86)\Barracuda RMM
    role: Vendor-documented Windows Device Manager installation root.
    source: https://documentation.campus.barracuda.com/wiki/spaces/BRMM20261/pages/670105603
    source_party: first-party
    detect: false
  domains:
  - value: barracuda.com
    role: Publisher domain, not a universal RMM Service Center endpoint.
    source: https://documentation.campus.barracuda.com/wiki/spaces/BRMM20261/pages/670728308/Device%2BManager%2BArchitecture%2B-%2BHosted
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:barracuda:rmm:*:*:*:*:*:*:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Barracuda%20RMM
  scope_note: NVD lists a versioned Barracuda RMM CPE; its CVE virtual-match query returns four December
    2025 Service Center advisories, outside this six-month window. They do not imply Device Manager
    impact.
cve_snapshot:
  checked_utc: '2026-12-08T22:02:19Z'
  window_start_utc: '2026-06-08'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:24Z'
windows_process_path_guard: true
---

# Barracuda RMM Device Manager

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:barracuda:rmm:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Barracuda%20RMM). NVD lists a versioned Barracuda RMM CPE; its CVE virtual-match query returns four December 2025 Service Center advisories, outside this six-month window. They do not imply Device Manager impact.

## Application brief

Barracuda RMM serves MSPs through Service Center, Onsite Manager and endpoint Device Managers. A Device Manager monitors one managed device and communicates with Service Center; Windows and macOS packages are documented separately. This card is scoped to the Device Manager installed on an endpoint, not all Barracuda security products or the server-side Service Center.

## Endpoint footprint

The 2026.1 vendor architecture names the Windows `MWExpertSystem` service, running as Local System. Vendor installation documentation places Device Manager under `C:\Program Files (x86)\Barracuda RMM`; a third-party version census shows `C:\Program Files (x86)\Barracuda RMM\Device Manager\bin\MWExpertSystem.exe`. `DMSetup.exe` is installation media only. The vendor confirms a macOS Device Manager but no current macOS process name or installed path was established, so macOS detection cannot be generated from a guessed package name.

## Operating system support

- **Windows:** Device Manager agent with MWExpertSystem service on managed Windows device. ([source](https://documentation.campus.barracuda.com/wiki/spaces/BRMM20261/pages/670728308/Device%2BManager%2BArchitecture%2B-%2BHosted); first-party).
- **macOS:** Device Manager package for managed macOS devices; installed process path not yet verified. ([source](https://documentation.campus.barracuda.com/wiki/spaces/BRMM20261/pages/670728262/Installing%2BDevice%2BManager%2B-%2BOn%2BPremise); first-party).

## Network telemetry

Device Manager communicates directly with the configured Barracuda RMM Service Center. The destination depends on hosted versus on-premises deployment and site configuration; resolve it from service configuration and correlate to `MWExpertSystem.exe`. Onsite Manager’s SNMP, syslog and remote-control activity has a different component scope.

## Signing certificates

The [third-party file census](https://processchecker.com/file/MWExpertSystem.exe.html) labels the observed Windows service file’s publisher as Barracuda Networks, Inc.; this is publisher metadata, not a verified certificate subject or fingerprint. No current leaf certificate was independently established. Validate Authenticode locally before signer-based detection.

## Company and iconography

[Barracuda’s company profile](https://trust.barracuda.com/company) states a 2003 California founding; Barracuda Networks is a United States publisher. Its blue Barracuda name/logo identifies the corporate portfolio, which contains unrelated email, network and data security products. Use the product-specific RMM path to avoid confusing them.

## Analyst notes

Historical Managed Workplace and Level Platforms installations may retain different paths. The detected path is a versioned third-party observation corroborated by the vendor’s current Device Manager root and service name. Apply product-path guards; a generic `MWExpertSystem.exe` name alone may cover older Onsite Manager deployments. macOS coverage remains a documented support claim without executable telemetry.

## TPRM intake considerations

Ask for Service Center hosting model, MSP subtenancy, tenant and site segregation, Device Manager privileges, unattended remote-control rights, operator MFA and role scope, automation script approval, patching controls, session recording, telemetry and log retention, data residency, subcontractors, local privilege boundaries, agent updates and offboarding.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-08 through 2026-12-08 UTC and associated with the mapped CPE family; checked 2026-12-08T22:02:19Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No Barracuda RMM-specific security story published in the past six months was verified in this pass. Older [Service Center RCE advisories](https://trust.barracuda.com/security) relate to the server component and fall outside the six-month publication window; they should inform current version and exposure review, not be presented as Device Manager CVEs.

## Sources and credits

- [Device Manager architecture](https://documentation.campus.barracuda.com/wiki/spaces/BRMM20261/pages/670728308/Device%2BManager%2BArchitecture%2B-%2BHosted) (first-party)
- [Device Manager installation paths](https://documentation.campus.barracuda.com/wiki/spaces/BRMM20261/pages/670105603) (first-party)
- [Windows and macOS installation](https://documentation.campus.barracuda.com/wiki/spaces/BRMM20261/pages/670728262/Installing%2BDevice%2BManager%2B-%2BOn%2BPremise) (first-party)
- [Observed service binary and publisher metadata](https://processchecker.com/file/MWExpertSystem.exe.html) (third-party)
- [Barracuda company profile](https://trust.barracuda.com/company) (first-party)
- [Barracuda security advisories](https://trust.barracuda.com/security) (first-party)
- [LOLRMM Barracuda record](https://lolrmm.io/tools/barracuda/) (third-party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (third-party)
