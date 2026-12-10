---
title: G DATA Total Security
slug: g-data-total-security
category: endpoint-security
summary: Windows consumer protection suite with malware scanning, firewall, backup, encryption and password features.
vendor: G DATA CyberDefense AG
website: https://www.gdata-software.com/total-security
updated: '2026-12-10'
updated_utc: '2026-12-10T16:03:37Z'
supported_os:
- name: Windows
  scope: Total Security Windows desktop install; separate G DATA Mac and mobile solutions are not this package.
  source: https://www.gdata-software.com/downloads
  source_party: first-party
indicators:
  binaries:
  - value: GDSC.exe
    role: Total Security SecurityCenter UI in version 25.5.18.333 package.
    source: https://www.advanceduninstaller.com/G-DATA-TOTAL-SECURITY-af704521f922b3be6e5f0b32b4871f83-application.htm
    source_party: third-party
    detect: true
  - value: AVKWCtlx64.exe
    role: File-system protection service component in the same Total Security package; shared G DATA engine lineage.
    source: https://www.advanceduninstaller.com/G-DATA-TOTAL-SECURITY-af704521f922b3be6e5f0b32b4871f83-application.htm
    source_party: third-party
    detect: true
  paths:
  - value: C:\Program Files (x86)\G DATA\TotalSecurity\
    role: Observed consumer Total Security 25.5 installation root.
    source: https://www.advanceduninstaller.com/G-DATA-TOTAL-SECURITY-af704521f922b3be6e5f0b32b4871f83-application.htm
    source_party: third-party
    detect: true
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research:
- title: 'AV-Comparatives Real-World Protection Test: G DATA Total Security 25.5'
  url: https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/
  published_utc: '2026-11-16'
  scope_note: Independent Windows test confirms current 25.5 product lineage; package inventory is 25.5.18.333.
---

# G DATA Total Security

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=G%20DATA%20Total%20Security). NVD has older version-scoped Total Security CPEs such as 25.5.14.95; no exact current 25.5 patch mapping was verified.

## Application brief

[G DATA Total Security](https://www.gdata-software.com/total-security) combines anti-malware and behavioral defenses with a firewall, backup, encrypted storage, password management and family/device features. The current Windows download is explicitly listed in the publisher’s catalog. AV-Comparatives independently tested the 25.5 major series in 2026. The endpoint identifiers below derive from an observed 25.5.18.333 package, not a complete manifest of every later patch.

## Endpoint footprint

A [25.5.18.333 product package inventory](https://www.advanceduninstaller.com/G-DATA-TOTAL-SECURITY-af704521f922b3be6e5f0b32b4871f83-application.htm) locates GDSC.exe, AVKWCtlx64.exe, AVKTray.exe, GDFwSvcx64.exe and backup components under C:\Program Files (x86)\G DATA\TotalSecurity\. GDSC.exe is the UI; AVKWCtlx64.exe is associated with file-system protection. The latter may be shared with G DATA consumer editions, so the TotalSecurity root and installed package name are needed to identify this suite.

## Operating system support

The [publisher downloads catalog](https://www.gdata-software.com/downloads) names G DATA Total Security for Windows. Mac and mobile security offerings appear elsewhere in the portfolio; this card does not apply the Windows package identifiers to them.

## Network telemetry

Automatic signature/engine updates, cloud detection, optional backup and licensing may contact different services. No stable hostname unique to Total Security 25.5 was verified. Review module-specific process-to-network telemetry and distinguish backup uploads from reputation traffic.

## Signing certificates

A [historical GDSC.exe sample](https://www.herdprotect.com/gdsc.exe-33511970cc9ddbce16d107f10cbc26411c502121.aspx) was signed by G DATA Software AG, an earlier corporate name. The current 25.5.18 package names G DATA CyberDefense AG as publisher, but its executable signature subject and fingerprint were not confirmed. Revalidate the installed chain rather than assuming the old signer remains.

## Company and iconography

[G DATA corporate material](https://www.gdata-software.com/fileadmin/web/en/documents/whitepaper/G_DATA_PC_Malware_Report_Jul-Dec_2015_English.pdf) dates the company to 1985 in Bochum, Germany. Current corporate pages use G DATA CyberDefense AG, while older files may retain G DATA Software AG. The product interface and packaging use the red G DATA shield. Record the exact contracting entity and hosting region.

## Analyst notes

The SecurityCenter executable is a useful presence lead but may not run headlessly. File-system and firewall services are stronger resident checks, subject to product-root and version validation. Distinguish Total Security from G DATA Endpoint Protection Business and other consumer tiers.

## TPRM intake considerations

Potential risk includes full-disk scanning, firewall control, backup upload destinations, encrypted vault recovery and password-manager data. Request module inventory, encryption and key ownership, backup region and retention, sample sharing, update controls, signer manifest, privilege model, alert export, incident handling and managed EDR coexistence.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:03:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [AV-Comparatives Real-World Protection Test: G DATA Total Security 25.5](https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/) — 2026-11-16; Independent Windows test confirms current 25.5 product lineage; package inventory is 25.5.18.333.

## Sources

- [G DATA Total Security product page](https://www.gdata-software.com/total-security) (First Party)
- [G DATA Windows downloads](https://www.gdata-software.com/downloads) (First Party)
- [Total Security 25.5.18.333 package inventory](https://www.advanceduninstaller.com/G-DATA-TOTAL-SECURITY-af704521f922b3be6e5f0b32b4871f83-application.htm) (Third Party)
- [Historical GDSC signer sample](https://www.herdprotect.com/gdsc.exe-33511970cc9ddbce16d107f10cbc26411c502121.aspx) (Third Party)
- [G DATA company origin](https://www.gdata-software.com/fileadmin/web/en/documents/whitepaper/G_DATA_PC_Malware_Report_Jul-Dec_2015_English.pdf) (First Party)
- [AV-Comparatives 2026 Windows test](https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/) (Third Party)
