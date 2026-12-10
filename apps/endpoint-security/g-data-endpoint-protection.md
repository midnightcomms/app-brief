---
title: G DATA Endpoint Protection Business
slug: g-data-endpoint-protection
category: endpoint-security
summary: G DATA's centrally managed business endpoint suite using Security Client packages on Windows, macOS, and
  Linux.
vendor: G DATA
website: https://www.gdata-software.com/business/endpoint-security
updated: '2026-12-10'
updated_utc: '2026-12-10T15:50:53Z'
supported_os:
- name: Windows
  scope: G DATA Security Client for Windows; optional suite modules depend on license and policy.
  source: https://www.gdata-software.com/business/system-requirements
  source_party: first-party
- name: macOS
  scope: G DATA Security Client for Mac; vendor matrix lists up to macOS Ventura 13, so verify support for newer
    macOS before deploying.
  source: https://www.gdata-software.com/business/system-requirements
  source_party: first-party
- name: Linux
  scope: G DATA Security Client for supported Linux distributions; vendor matrix includes Debian/RHEL/Ubuntu variants.
  source: https://www.gdata-software.com/business/system-requirements
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: GdAgentSrv.exe
    role: Windows G DATA Security Client service in a 2024 host log; verify current package.
    source: https://www.trojaner-board.de/209517-trojan-generickd-72880600-engine-a-lokalen-benutzerdaten-gefunden-windows-server-2016-a.html
    source_party: third-party
    detect: true
  - value: AVKWCtlx64.exe
    role: Windows Security Client control service in the same 2024 host log; x64 build only.
    source: https://www.trojaner-board.de/209517-trojan-generickd-72880600-engine-a-lokalen-benutzerdaten-gefunden-windows-server-2016-a.html
    source_party: third-party
    detect: false
  - value: AVKProxy.exe
    role: Windows proxy/security component under Common Files; optional module, context only.
    source: https://www.trojaner-board.de/209517-trojan-generickd-72880600-engine-a-lokalen-benutzerdaten-gefunden-windows-server-2016-a.html
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\G Data\AVKClient\
    role: Windows Security Client installation root in a 2024 third-party host log and package inventory.
    source: https://www.trojaner-board.de/209517-trojan-generickd-72880600-engine-a-lokalen-benutzerdaten-gefunden-windows-server-2016-a.html
    source_party: third-party
    detect: true
  - value: C:\Program Files (x86)\Common Files\G Data\AVKProxy\
    role: Windows proxy module root, not universal to every Endpoint Protection install.
    source: https://www.trojaner-board.de/209517-trojan-generickd-72880600-engine-a-lokalen-benutzerdaten-gefunden-windows-server-2016-a.html
    source_party: third-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: gdavclientd
      role: Mac G DATA client daemon observed in a 2022 Mac service listing; current macOS 14+ support not established.
      source: https://www.macfix.de/entries/view/1045156
      source_party: third-party
      detect: true
    paths:
    - value: /Library/LaunchDaemons/de.gdata.gdavclientd.plist
      role: Mac launch daemon identity observed in 2022; verify installed package path and supported OS.
      source: https://www.macfix.de/entries/view/1045156
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: gdavclientd
      role: G DATA Linux Security Client control daemon in vendor logs guide.
      source: https://www.gdata.de/help-en/business/ProblemSolving/LogfilesAndDebugging/logfilesClient/
      source_party: first-party
      detect: true
    - value: gdb2bclientd
      role: Linux client-to-ManagementServer communication daemon in vendor logs guide.
      source: https://www.gdata.de/help-en/business/ProblemSolving/LogfilesAndDebugging/logfilesClient/
      source_party: first-party
      detect: true
    - value: gdavserver
      role: Linux scan daemon in vendor logs guide.
      source: https://www.gdata.de/help-en/business/ProblemSolving/LogfilesAndDebugging/logfilesClient/
      source_party: first-party
      detect: true
    paths:
    - value: /var/log/gdata/
      role: Vendor-documented Linux client log root; use with process/package confirmation.
      source: https://www.gdata.de/help-en/business/ProblemSolving/LogfilesAndDebugging/logfilesClient/
      source_party: first-party
      detect: false
    - value: /usr/local/sbin/gdavclientd
      role: Historical vendor business manual Linux daemon executable path; confirm current 15.x layout.
      source: https://www.gdata-software.com/fileadmin/web/en/documents/manuals/G_DATA_Reference_Guide_Business_Solutions_14_1.pdf#page=125
      source_party: first-party
      detect: false
recent_research: []
---

# G DATA Endpoint Protection Business

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=G%20DATA%20Endpoint%20Protection). The NVD CPE search returned no exact Endpoint Protection Business CPE. G DATA consumer antivirus and unrelated 'data protection' results must not be substituted for this enterprise suite.

## Application brief

[G DATA Endpoint Protection Business](https://www.gdata-software.com/business/endpoint-security) is the G DATA business suite with centrally managed Security Client packages and optional protection modules. The [current vendor system requirements](https://www.gdata-software.com/business/system-requirements) explicitly list Windows, macOS, and Linux Security Clients. Its macOS table ends at Ventura 13, so current macOS 14+ support must be confirmed with G DATA. A [third-party product review](https://www.techradar.com/pro/g-data-endpoint-protection-business-review) exercised Endpoint Protection Business in 2023; do not treat that older test as proof of present feature parity.

## Endpoint footprint

A [2024 third-party Windows service log](https://www.trojaner-board.de/209517-trojan-generickd-72880600-engine-a-lokalen-benutzerdaten-gefunden-windows-server-2016-a.html) names `GdAgentSrv.exe` under `C:\Program Files (x86)\G Data\AVKClient\`, along with `AVKWCtlx64.exe` and optional `AVKProxy.exe`. A [package inventory of G DATA Security Client 15.3](https://www.advanceduninstaller.com/G-DATA-SECURITY-CLIENT-1f58e9ccb74a3b9063be32b7f6efb7e9-application.htm) corroborates the client path and names. These are observed version-specific Windows indicators, not exhaustive current binaries.

For Linux, G DATA's [client log guide](https://www.gdata.de/help-en/business/ProblemSolving/LogfilesAndDebugging/logfilesClient/) attributes local control to `gdavclientd`, ManagementServer communication to `gdb2bclientd`, and scanning to `gdavserver`, with logs under `/var/log/gdata/`. A [historical Mac service listing](https://www.macfix.de/entries/view/1045156) observes `gdavclientd` and the `de.gdata.gdavclientd` launch daemon. Mac executable path and modern-version support remain unverified; inspect the installed package.

Reviewed 2026-12-10T15:50:53Z UTC. Do not infer a Mac daemon from the Linux documentation alone.

## Network telemetry

The Linux [vendor guide](https://www.gdata.de/help-en/business/ProblemSolving/LogfilesAndDebugging/logfilesClient/) identifies `gdb2bclientd` as the ManagementServer communication component. The configured management server and update path are deployment-dependent; no fixed universal domain was established. Correlate the client process with the approved local ManagementServer and update configuration.

## Signing certificates

The [2024 Windows host log](https://www.trojaner-board.de/209517-trojan-generickd-72880600-engine-a-lokalen-benutzerdaten-gefunden-windows-server-2016-a.html) reports **G DATA CyberDefense AG** for `GdAgentSrv.exe`; older modules may report **G DATA Software AG**. This is a historical third-party signature observation, not a current leaf certificate. Validate signer, certificate chain, and digest on the actual installed file.

## Company and iconography

[G DATA's company history](https://www.gdata.de/en/who-we-are) dates founding to **1985** in **Bochum, Germany** and identifies the current entity as **G DATA CyberDefense AG**. The [business product page](https://www.gdata-software.com/business/endpoint-security) shows the current G DATA shield/wordmark and suite naming. Verify regional reseller and contracting terms.

## Analyst notes

The Windows path and Mac process observations are version-specific third-party evidence; confirm them during deployment. Linux daemon names are vendor documented. Require the Endpoint Protection Business license and management enrollment to distinguish it from G DATA Antivirus Business and Client Security Business, which share the Security Client.

## TPRM intake considerations

**Potential risk.** Security Client can inspect files and enforce policy; optional modules and central ManagementServer privileges increase endpoint control. Unsupported Mac versions and stale agents can create coverage gaps.

**Questions and evidence to request.** Confirm client build and supported macOS release, Linux distribution and Windows server coverage, licensed modules, management-server location and admin access, MFA/audit, sample submission and telemetry handling, data retention, update path, exclusion approvals, signer verification, and uninstall/offboarding procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:50:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped threat or vulnerability research story within the six-month window passed the review. Generic 'data protection' CVE keyword hits were unrelated and excluded.
