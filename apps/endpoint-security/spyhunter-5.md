---
title: SpyHunter 5
slug: spyhunter-5
category: endpoint-security
summary: Windows consumer anti-malware suite with a kernel service, resident monitoring and interactive remediation.
vendor: EnigmaSoft Limited
website: https://www.enigmasoftware.com/products/spyhunter/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:25:01Z'
supported_os:
- name: Windows
  scope: SpyHunter 5 desktop edition; the separately named SpyHunter for Mac is outside this package.
  source: https://www.enigmasoftware.com/products/spyhunter/
  source_party: first-party
indicators:
  binaries:
  - value: SpyHunter5.exe
    role: Primary version 5.23.4.407 UI executable; may be absent in an idle session.
    source: https://www.advanceduninstaller.com/SpyHunter-5-86512010e927cd69a5eb0ae8f8460a23-application.htm
    source_party: third-party
    detect: true
  - value: ShKernel.exe
    role: Version 5.23.4.407 kernel-service companion; verify service EsgShKernel.
    source: https://www.advanceduninstaller.com/SpyHunter-5-86512010e927cd69a5eb0ae8f8460a23-application.htm
    source_party: third-party
    detect: true
  - value: ShMonitor.exe
    role: Version 5.23.4.407 monitor component.
    source: https://www.advanceduninstaller.com/SpyHunter-5-86512010e927cd69a5eb0ae8f8460a23-application.htm
    source_party: third-party
    detect: true
  paths:
  - value: C:\Program Files\EnigmaSoft\SpyHunter\
    role: Observed version 5.23 product root; configurable at install.
    source: https://www.advanceduninstaller.com/SpyHunter-5-86512010e927cd69a5eb0ae8f8460a23-application.htm
    source_party: third-party
    detect: true
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research:
- title: AV-TEST Spyhunter 5.23 Windows 11 assessment
  url: https://www.av-test.org/en/antivirus/home-windows/windows-11/october-2026/enigmasoft-spyhunter-5.23-261507/
  published_utc: '2026-11-27'
  scope_note: Independent Sep–Oct 2026 home antivirus test; exact tested version is 5.23.
---

# SpyHunter 5

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SpyHunter%205). An exact NVD CPE for the current SpyHunter 5 branch was not confirmed; older SpyHunter 4 records must not be applied.


## Application brief

[SpyHunter 5](https://www.enigmasoftware.com/products/spyhunter/) combines malware scans, real-time monitoring and remediation on Windows. It is a distinct desktop product from SpyHunter for Mac. [AV-TEST evaluated version 5.23](https://www.av-test.org/en/antivirus/home-windows/windows-11/october-2026/enigmasoft-spyhunter-5.23-261507/) in its September–October 2026 Windows 11 cohort; testing confirms active product identity but not prevalence on an estate.

## Endpoint footprint

A [5.23.4.407 installed-file inventory](https://www.advanceduninstaller.com/SpyHunter-5-86512010e927cd69a5eb0ae8f8460a23-application.htm) places SpyHunter5.exe, ShKernel.exe and ShMonitor.exe under C:\Program Files\EnigmaSoft\SpyHunter\. It also records the EsgShKernel service and EnigmaFileMonDriver. The guarded process and folder identify a SpyHunter 5 lead; confirm installed-product registration, version and service state because the UI need not be resident and a leftover folder can survive uninstall.

## Operating system support

The [publisher product page](https://www.enigmasoftware.com/products/spyhunter/) scopes SpyHunter 5 to Windows. A separately branded SpyHunter for Mac has different binaries. No Linux SpyHunter 5 desktop build was verified.

## Network telemetry

Cloud definitions, registration and suspicious-file analysis can cause outbound HTTPS. The package inventory records definition files but does not establish a stable product-exclusive host. Join egress to the guarded installed executable and update activity; a visit to enigmasoftware.com is insufficient for presence.

## Signing certificates

The 5.23 installed-file inventory attributes the package to EnigmaSoft Limited but does not expose a verified current Authenticode leaf for SpyHunter5.exe or ShKernel.exe. Signer name, certificate serial, fingerprint and expiry remain unconfirmed; inspect the binaries before a trust rule.

## Company and iconography

[EnigmaSoft](https://www.enigmasoftware.com/about-us/) identifies an Irish software company behind SpyHunter. [Irish company registration 597114](https://companycheck.ie/company/597114) dates EnigmaSoft Limited to 2017. Current material uses a blue shield and white spider-like symbol; source the actual installed icon separately for visual matching.

## Analyst notes

ShKernel and ShMonitor suggest deeper endpoint access than the visible scanner. Check driver loading, tamper controls, update health, exclusions and whether the installation has a paid license. Do not infer a Mac installation from this Windows family.

## TPRM intake considerations

Potential risk includes kernel driver access, file quarantine, sample or telemetry submission and auto-update. Ask for driver and service manifest, Authenticode evidence, sample-consent policy, data region and retention, update signing, incident notice, admin roles, false-positive recovery and EDR coexistence.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:25:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [AV-TEST Spyhunter 5.23 Windows 11 assessment](https://www.av-test.org/en/antivirus/home-windows/windows-11/october-2026/enigmasoft-spyhunter-5.23-261507/) — 2026-11-27; Independent Sep–Oct 2026 home antivirus test; exact tested version is 5.23.

## Sources

- [SpyHunter product](https://www.enigmasoftware.com/products/spyhunter/) (First Party)
- [SpyHunter 5.23 installed inventory](https://www.advanceduninstaller.com/SpyHunter-5-86512010e927cd69a5eb0ae8f8460a23-application.htm) (Third Party)
- [AV-TEST 5.23 assessment](https://www.av-test.org/en/antivirus/home-windows/windows-11/october-2026/enigmasoft-spyhunter-5.23-261507/) (Third Party)
- [EnigmaSoft about](https://www.enigmasoftware.com/about-us/) (First Party)
- [Irish company registration](https://companycheck.ie/company/597114) (Third Party)
