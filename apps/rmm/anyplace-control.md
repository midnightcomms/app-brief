---
title: Anyplace Control
slug: anyplace-control
summary: Windows remote-support Host and Admin modules with direct-IP and gateway connection modes.
vendor: Anyplace Control Software
website: https://www.anyplace-control.com/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:42:33Z'
supported_os:
- name: Windows
  scope: Host module on controlled PCs and Admin module on technician PCs; current Windows version compatibility
    is not established by the older documentation.
  source: https://www.anyplace-control.com/anyplace-control/help/beforeinstallation.htm
  source_party: first-party
indicators:
  binaries:
  - value: apc_host.exe
    role: Remote Host process, which can run as an automatic Windows service.
    source: https://www.anyplace-control.com/anyplace-control/help/corporate_version/corporate-edition.htm
    source_party: first-party
  - value: apc_admin.exe
    role: Operator Admin module; a portable copy may run outside the install directory.
    source: https://www.anyplace-control.com/anyplace-control/help/faq.htm
    source_party: first-party
  - value: apc_hostConfig.exe
    role: Host settings utility; presence alone does not prove an active session.
    source: https://www.anyplace-control.com/anyplace-control/help/corporate_version/corporate-edition.htm
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Anyplace Control 5\apc_host.exe
    role: Version 5 default Host image path in vendor firewall guidance.
    source: https://www.anyplace-control.com/anyplace-control/help/faq.htm
    source_party: first-party
  - value: C:\Program Files\Anyplace Control 5\apc_admin.exe
    role: Version 5 default Admin image path in vendor firewall guidance.
    source: https://www.anyplace-control.com/anyplace-control/help/faq.htm
    source_party: first-party
  - value: C:\Program Files (x86)\Anyplace Control\apc_host.exe
    role: Third-party observed alternate version 5.2 installation.
    source: https://processchecker.com/file/apc_host.exe.html
    source_party: third-party
  domains:
  - value: anyplace-control.com
    role: Vendor website and download/support context; it is not a universal session endpoint.
    source: https://www.anyplace-control.com/anyplace-control/help/faq.htm
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
windows_process_path_guard: true
---

# Anyplace Control

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Anyplace%20Control). An exact current product CPE and six-month CVE inventory were not established during this review; the public product documentation is for the legacy version 5 line.

## Application brief

Anyplace Control separates the Host that accepts remote control from the Admin used by a technician. Host can start as a Windows service for unattended access. It supports direct connections to a chosen IP address and a customer Gateway deployment; the vendor also documents preconfigured Host packages and remote installation over a LAN. This is a legacy product line, so current release and Windows compatibility should be verified before procurement.

## Operating system support

The reviewed product is Windows based. No first-party evidence established native macOS or Linux Host modules. The vendor guides reference version 5 and old Windows firewall layouts, so they do not prove current OS support.

## Endpoint footprint

Vendor documentation gives the version 5 installation tree C:\Program Files\Anyplace Control 5 with apc_host.exe and apc_admin.exe. A third-party sample inventory also lists C:\Program Files (x86)\Anyplace Control\apc_host.exe. The Admin module can run from a flash drive, so the directory guard intentionally targets known installs rather than all portable sessions. Host service registration and the configured access method are needed to confirm unattended capability.

## Network telemetry

For a direct IP session the vendor says the Host listens on TCP 5279 and 4279 and the Admin connects to those ports. In its corporate Gateway mode the Host makes an outbound connection to a customer-selected gateway on TCP 80 or fallback 5278. These ports are configuration context and are not unique process indicators. The public anyplace-control.com domain serves product content and is excluded from automatic endpoint detections.

## Signing certificates

LOLRMM records historical signer names Anyplace Control Software, Honcharuk Yuriy and Yurii Honcharuk across sampled builds. The named certificates include expired historical validity periods; no current leaf certificate was established. Inspect Authenticode signer, issuer, validity, timestamp and file hash on the deployed version.

## Company and iconography

A third-party company profile dates Anyplace Control Software to October 2002 and describes a Ukrainian founding research team. A later profile of founder Yurii Honcharuk dates the product work to 2003; those are different milestones. The company listing has a Canadian mailing address, which does not change the documented Ukrainian origin. The official site uses the Anyplace Control wordmark and remote desktop imagery; image rights should be checked with the publisher.

## Analyst notes

A Host process or service on an endpoint outside the approved support fleet is more significant than a technician Admin executable. Review service start mode, gateway address, direct-IP listener, remote-install logs, credential custody and session records. Version-specific path guards will miss renamed portable or repackaged Host binaries.

## TPRM intake considerations

Request evidence of a maintained release and supported Windows versions before intake. Ask whether Gateway is vendor or customer hosted, what transport and encryption the current build uses, how technician credentials and unattended passwords are protected, whether MFA and consent are available, and what audit and file-transfer records can be exported. Review code-signing continuity after the observed signer changes, privilege level of the Host service, patch policy, incident notification and offboarding removal.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, malware or security research article dated within the past six months was verified in this review. Older sandbox and generic RMM reports are not treated as current product findings.

## Sources and credits

LOLRMM is the lead catalog source for this profile. Endpoint, publisher and security claims are scoped to the linked evidence below.

- [LOLRMM Anyplace Control record](https://lolrmm.io/tools/anyplace-control/) (Third Party)
- [Anyplace Control module installation roles](https://www.anyplace-control.com/anyplace-control/help/beforeinstallation.htm) (First Party)
- [Anyplace Control Host installation and service](https://www.anyplace-control.com/anyplace-control/help/hostmoduleinstallationands.htm) (First Party)
- [Anyplace Control FAQ with paths and direct-IP ports](https://www.anyplace-control.com/anyplace-control/help/faq.htm) (First Party)
- [Anyplace Control corporate Gateway guide](https://www.anyplace-control.com/anyplace-control/help/corporate_version/corporate-edition.htm) (First Party)
- [Observed alternate Host path](https://processchecker.com/file/apc_host.exe.html) (Third Party)
- [Company founding profile](https://mcpressonline.com/buyers-guide/companies/a/2673) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third Party)
