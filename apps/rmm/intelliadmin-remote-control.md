---
title: IntelliAdmin Remote Control
slug: intelliadmin-remote-control
vendor: IntelliAdmin, LLC
website: https://www.intelliadmin.com/index.php/remote-control-5/
summary: Windows remote-control viewer and optional managed host agent for network administration.
category: rmm
supported_os:
- name: Windows
  scope: Remote Control 5 viewer and agent for Windows hosts; current vendor page cites Windows compatibility.
  source: https://www.intelliadmin.com/index.php/remote-control-5/
  source_party: first-party
indicators:
  binaries:
  - value: intelliadmin.exe
    role: Remote Control 5 Windows viewer executable shown in vendor command-line guide.
    source: https://www.intelliadmin.com/ViewerGuide.pdf#page=44
    source_party: first-party
    detect: true
  - value: iadmin.exe
    role: Alternative viewer command-line name in vendor online manual; path was not established.
    source: https://www.intelliadmin.com/index.php/remote-control-5-viewer-manual/
    source_party: first-party
    detect: false
  - value: Agent64.exe
    role: Historical 64-bit server agent service named IntelliAdminRC5; distinguish from generic
      Agent64 names.
    source: https://www.shouldiremoveit.com/intelliadmin-remote-control-server-147219-program.aspx
    source_party: third-party
    detect: false
  - value: Agent32.exe
    role: Historical 32-bit server agent service named IntelliAdminRC5; distinguish from generic
      Agent32 names.
    source: https://www.shouldiremoveit.com/intelliadmin-remote-control-server-147219-program.aspx
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\IntelliAdmin5\Client5\intelliadmin.exe
    role: Version 5.6 vendor-documented viewer path.
    source: https://www.intelliadmin.com/ViewerGuide.pdf#page=44
    source_party: first-party
    detect: true
  domains: []
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=IntelliAdmin%20Remote%20Control
  scope_note: The exact-product NVD CPE dictionary search returned no entries during this review;
    no reliable CPE-mapped vulnerability count is available.
cve_snapshot:
  checked_utc: '2026-12-08T22:02:51Z'
  window_start_utc: '2026-06-08'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:24Z'
windows_process_path_guard: true
---

# IntelliAdmin Remote Control

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=IntelliAdmin%20Remote%20Control). The exact-product NVD CPE dictionary search returned no entries during this review; no reliable CPE-mapped vulnerability count is available.

## Application brief

[IntelliAdmin Remote Control 5](https://www.intelliadmin.com/index.php/remote-control-5/) is a Windows viewer and host-agent pair for administrator-driven remote sessions. The viewer can connect to a preinstalled host agent or push it over a LAN when file and printer sharing permits. The product supports permission prompts, view-only mode, remote desktop shadowing and optional agent removal after a session. This card covers the IntelliAdmin Remote Control product, not the publisher’s separate Network Administrator utility.

## Endpoint footprint

The vendor’s version 5.6 guide shows `C:\Program Files (x86)\IntelliAdmin5\Client5\intelliadmin.exe` as the viewer image. Its online manual also uses `iadmin.exe`, without a corroborated full path, so that spelling is context only. A third-party installation census of an older server package lists `Agent32.exe` and `Agent64.exe` as the `IntelliAdminRC5` Windows service. Those generic names are not suitable for process-only detection and are retained as historical host context. A current fixed server-agent installation path was not verified.

**Windows executable names:** `intelliadmin.exe` (viewer, detected); `iadmin.exe` (viewer context); `Agent32.exe` and `Agent64.exe` (historical server-agent context). **Windows path:** `C:\Program Files (x86)\IntelliAdmin5\Client5\intelliadmin.exe` (version 5.6).

## Operating system support

- **Windows:** Remote Control 5 viewer and agent. ([first-party product page](https://www.intelliadmin.com/index.php/remote-control-5/)). macOS and Linux native packages were not verified.

## Network telemetry

The [vendor’s client manual](https://www.intelliadmin.com/index.php/remote-control-client-manual/) gives TCP 2792 as the default direct connection port to a Remote Control server. Administrators may change the port, and enterprise relay usage is deployment-specific. Correlate a viewer process in the product path to intended hosts and approved administrator activity. Traffic to `intelliadmin.com` alone does not establish an installed remote-control host.

## Signing certificates

No current product-specific Authenticode subject, leaf certificate serial or fingerprint was verified for the Windows viewer or agent. Inspect the actual installed package before signer-based enforcement.

## Company and iconography

[Vendor support contact details](https://www.intelliadmin.com/index.php/support/) identify IntelliAdmin, LLC in Rochester, Michigan, United States. A verifiable organization founding year was not established. The Remote Control 5 product page uses a software-window graphic and IntelliAdmin branding; no icon shape is used as a detection indicator.

## Analyst notes

The viewer path is version-specific and may move in newer releases. `Agent32.exe` and `Agent64.exe` are generic enough to collide with unrelated products, so a host detection needs the `IntelliAdminRC5` service and product path/signature evidence. The vendor materials document old Windows versions; current support lifecycle and Windows 11 compatibility need a fresh vendor confirmation.

## TPRM intake considerations

Ask whether the deployment uses direct peer-to-peer or enterprise relay access, how operators authenticate, whether access requires user consent, how agent auto-push is restricted, whether unattended sessions and remote command execution are enabled, what audit and session records are retained, and which patch, encryption, support, data retention and offboarding commitments apply.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:02:51Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No IntelliAdmin Remote Control-specific security or malware research story published in this six-month window was verified in this pass.

## Sources and credits

- [Remote Control 5 product page](https://www.intelliadmin.com/index.php/remote-control-5/) (first-party)
- [Version 5.6 viewer command-line path](https://www.intelliadmin.com/ViewerGuide.pdf#page=44) (first-party)
- [Remote Control 5 viewer manual](https://www.intelliadmin.com/index.php/remote-control-5-viewer-manual/) (first-party)
- [Direct connection and TCP port guidance](https://www.intelliadmin.com/index.php/remote-control-client-manual/) (first-party)
- [Historical installed server-agent inventory](https://www.shouldiremoveit.com/intelliadmin-remote-control-server-147219-program.aspx) (third-party)
- [Publisher location](https://www.intelliadmin.com/index.php/support/) (first-party)
- [LOLRMM IntelliAdmin record](https://lolrmm.io/tools/intelliadmin-remote-control/) (third-party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (third-party)
