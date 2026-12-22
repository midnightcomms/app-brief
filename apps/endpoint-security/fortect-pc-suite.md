---
title: Fortect PC Suite
slug: fortect-pc-suite
category: endpoint-security
summary: Windows security and system-health suite with malware protection, web protection, repair and optional VPN modules.
vendor: Fortect Ltd.
website: https://www.fortect.com/
updated: '2026-12-22'
updated_utc: '2026-12-22T22:23:02Z'
supported_os:
- name: Windows
  scope: Fortect PC Suite for Windows 10/11; mobile and browser companions are separate products.
  source: https://www.fortect.com/support/knowledge/pc-suite/system-requirements-for-fortect-pc-suite/
  source_party: first-party
indicators:
  binaries:
  - value: FortectMain.exe
    role: Primary Windows PC Suite program in current 8.0.1.3 package.
    source: https://www.advanceduninstaller.com/Fortect-23b0c5eda0ac0c6953e768e6e9bf5a3c-application.htm
    source_party: third-party
    detect: true
  - value: MainProtection.exe
    role: Protection component in the same versioned package; generic name requires Fortect root.
    source: https://www.advanceduninstaller.com/Fortect-23b0c5eda0ac0c6953e768e6e9bf5a3c-application.htm
    source_party: third-party
    detect: true
  paths:
  - value: C:\Program Files\Fortect\
    role: Current 8.0.1.3 Windows package root.
    source: https://www.advanceduninstaller.com/Fortect-23b0c5eda0ac0c6953e768e6e9bf5a3c-application.htm
    source_party: third-party
    detect: true
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research:
- title: 'AV-Comparatives Real-World Protection Test: Fortect PC Suite'
  url: https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/
  published_utc: '2026-11-16'
  scope_note: Independent Windows run covered 7.3 to 7.5; the endpoint package evidence is 8.0.1.3.
---

# Fortect PC Suite

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:fortect:fortect:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Fortect). The generic Fortect CPE occurs in an older 5.x vulnerability record. Current PC Suite 8.x applicability must be checked by affected-version statements.

## Application brief

[Fortect PC Suite](https://www.fortect.com/support/knowledge/pc-suite/understanding-fortects-purpose-and-benefits/) combines malware scanning, web protection, system repair/optimization, driver updating and optional VPN. The current desktop PC Suite is Windows-specific. AV-Comparatives tested the 7.3–7.5 series in 2026; the separately observed 8.0.1.3 package establishes a more recent endpoint footprint, not a test result for that build.

## Endpoint footprint

A [version 8.0.1.3 inventory](https://www.advanceduninstaller.com/Fortect-23b0c5eda0ac0c6953e768e6e9bf5a3c-application.htm) lists FortectMain.exe, MainProtection.exe, MainNetShield.exe, MainService.exe, FortectTray.exe and AMSAgent.exe under C:\Program Files\Fortect\. The generated detections use the primary program and protection component with the root path. The free install may not have paid real-time modules active; confirm entitlement and protection state rather than assuming every component runs.

## Operating system support

The [PC Suite requirements](https://www.fortect.com/support/knowledge/pc-suite/system-requirements-for-fortect-pc-suite/) specify Windows 10 and 11. Fortect markets companion mobile and Mac offerings, but these are not the Windows PC Suite agent described here.

## Network telemetry

Cloud protection, browser reputation, update distribution, optional VPN and subscription services can generate separate network flows. No stable Fortect PC Suite-only domain was verified; use process-to-network correlation and module/plan status, especially when VPN is enabled.

## Signing certificates

An [independent October 2026 install review](https://www.pcsystemfix.com/reviews/fortect/) reports the installer as validly signed by Fortect LTD. This is an installer signer lead, not a current certificate record for FortectMain.exe. No endpoint certificate serial or fingerprint was independently confirmed.

## Company and iconography

[Fortect’s own about page](https://www.fortect.com/company/about/) lists offices in Israel, Germany and the Philippines. A [third-party Israeli company registry mirror](https://israeli-companies.com/hevra/%D7%9E%D7%99%D7%93%D7%A2-%D7%A2%D7%9C-%D7%A4%D7%95%D7%A8%D7%98%D7%A7%D7%98-%D7%91%D7%A2%D7%9E/) records Fortect Ltd. incorporation in 2022 in Tel Aviv; verify the legal entity during intake. The product page uses a blue shield/repair style mark.

## Analyst notes

The name Fortect.exe on the vendor quick-start page refers to a downloaded installer, whereas the current installed package has FortectMain.exe. Treat installer execution separately from installed presence. Check update version, subscription and actual protection module state.

## TPRM intake considerations

Potential risk includes privileged repair changes, driver updates, malware scanning, browser protection and VPN egress. Request detailed system-change inventory, rollback/restore behavior, update signing and supply chain, vulnerability disclosure, cloud sample policy, VPN logs/region, billing entity, cancellation terms, data retention, administrator control and EDR coexistence results.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-22 through 2026-12-22 UTC and associated with the mapped CPE family; checked 2026-12-22T22:10:05Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

- [AV-Comparatives Real-World Protection Test: Fortect PC Suite](https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/) — 2026-11-16; Independent Windows run covered 7.3 to 7.5; the endpoint package evidence is 8.0.1.3.

## Sources

- [PC Suite overview](https://www.fortect.com/support/knowledge/pc-suite/understanding-fortects-purpose-and-benefits/) (First Party)
- [PC Suite Windows requirements](https://www.fortect.com/support/knowledge/pc-suite/system-requirements-for-fortect-pc-suite/) (First Party)
- [Fortect 8.0.1.3 Windows package inventory](https://www.advanceduninstaller.com/Fortect-23b0c5eda0ac0c6953e768e6e9bf5a3c-application.htm) (Third Party)
- [Independent Fortect install and signature review](https://www.pcsystemfix.com/reviews/fortect/) (Third Party)
- [Fortect company page](https://www.fortect.com/company/about/) (First Party)
- [Fortect incorporation registry mirror](https://israeli-companies.com/hevra/%D7%9E%D7%99%D7%93%D7%A2-%D7%A2%D7%9C-%D7%A4%D7%95%D7%A8%D7%98%D7%A7%D7%98-%D7%91%D7%A2%D7%9E/) (Third Party)
- [AV-Comparatives 2026 Windows test](https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/) (Third Party)
