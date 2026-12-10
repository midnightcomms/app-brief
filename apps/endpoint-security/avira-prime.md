---
title: Avira Prime
slug: avira-prime
category: endpoint-security
summary: Consumer multi-device subscription deploying Avira Security and Antivirus components with optional VPN, password, and optimization modules.
vendor: Avira Operations GmbH (Gen Digital)
website: https://www.avira.com/en/prime
updated: '2026-12-10'
updated_utc: '2026-12-10T16:27:51Z'
supported_os:
- name: Windows
  scope: Avira Security/Antivirus and plan-selected Prime modules; a core engine hit cannot identify the licensed tier.
  source: https://support.avira.com/hc/en-us/articles/34186031789457-System-requirements-to-install-Avira-products
  source_party: first-party
- name: macOS
  scope: Avira Security for Mac under a Prime license, with Mac-specific scan service and helper.
  source: https://support.avira.com/hc/en-us/articles/360014000157-Avira-licenses-for-macOS
  source_party: first-party
- name: Android
  scope: Separate Android application available through the Prime bundle.
  source: https://support.avira.com/hc/en-us/articles/34186031789457-System-requirements-to-install-Avira-products
  source_party: first-party
- name: iOS
  scope: Separate iOS application available through the Prime bundle.
  source: https://support.avira.com/hc/en-us/articles/34186031789457-System-requirements-to-install-Avira-products
  source_party: first-party
indicators:
  binaries:
  - value: endpointprotection.exe
    role: Windows Avira Antivirus core service observed in 2026; also used as an engine by other brands, so require Avira install path.
    source: https://analysepc.malekal.com/en/software/avira/
    source_party: third-party
  - value: Avira.Spotlight.Service.exe
    role: Avira Security Windows service observed in current inventories and named in a publisher advisory; tier requires account confirmation.
    source: https://analysepc.malekal.com/en/software/avira/
    source_party: third-party
  paths:
  - value: 'C:\Program Files\Avira\Endpoint Protection SDK\'
    role: Observed Avira-branded antivirus engine directory; other vendors can bundle this engine under their own root.
    source: https://analysepc.malekal.com/en/software/avira/
    source_party: third-party
  - value: 'C:\Program Files (x86)\Avira\Security\'
    role: Observed Avira Security service directory; distinct from VPN and Fallback Updater modules.
    source: https://analysepc.malekal.com/en/software/avira/
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: Avira StatusMenu
      role: Avira Security Mac status menu observed in a 2025 crash report; historical component and Prime entitlement unverified.
      source: https://forum.portfolio-performance.info/uploads/short-url/tbXLaDgOo3YJEaaIdLPN3D0aEkd.pdf
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Avira Security.app/Contents/Helpers/Avira StatusMenu.app/Contents/MacOS/Avira StatusMenu
      role: Exact 2025 Avira Security path; current Mac 2.3.9 package path and Prime entitlement require confirmation.
      source: https://forum.portfolio-performance.info/uploads/short-url/tbXLaDgOo3YJEaaIdLPN3D0aEkd.pdf
      source_party: third-party
      detect: false
recent_research:
- title: AV-TEST 2026 endurance assessment includes Avira Security for Windows
  url: https://www.av-test.org/en/news/atp-endurance-test-in-2026-24-security-products-for-windows/
  published_utc: '2026-09-29'
  scope_note: Independent test concerns Avira Security's Windows protection engine; Prime is a larger subscription bundle.
---

# Avira Prime

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Avira%20Prime). Prime is a bundle of Avira Security, Antivirus and optional modules across platforms; no single current exact cross-platform Prime CPE was verified.

## Application brief

[Avira describes Prime](https://support.avira.com/hc/en-us/articles/360000786705-What-is-Avira-Prime) as a cross-platform subscription of separate security, privacy and performance applications managed through an Avira account. Its [module guide](https://support.avira.com/hc/en-us/articles/360007586297-What-does-the-new-user-interface-of-Avira-Prime-include) describes antivirus, web/browser protection, software updating, VPN and password functions that vary by device. Prime entitlement is not a distinct resident antivirus engine: a process can also occur with Avira Free Security or Internet Security. Enterprise Avira-powered OEM agents are outside this card.

## Endpoint footprint

**Windows:** A [2026 endpoint inventory](https://analysepc.malekal.com/en/software/avira/) records `endpointprotection.exe` in `C:\Program Files\Avira\Endpoint Protection SDK\` and `Avira.Spotlight.Service.exe` in `C:\Program Files (x86)\Avira\Security\`. The publisher's [security advisory archive](https://www.gendigital.com/us/en/contact-us/security-advisories/) explicitly identifies the former as an Avira Antivirus component and the latter as an Avira Prime service in historical vulnerability records. Both names need path, signer and installed-package context; `endpointprotection.exe` can appear inside F-Secure or other Avira-engine partner packages under a different root.

**macOS:** The [Mac installation guide](https://support.avira.com/hc/en-us/articles/360013744377-Download-and-install-Avira-Security-for-Mac) names Avira Security, Avira Scan Service and Avira Security Helper and describes system extension and Full Disk Access requirements. A [2025 crash report](https://forum.portfolio-performance.info/uploads/short-url/tbXLaDgOo3YJEaaIdLPN3D0aEkd.pdf#page=90) identifies `Avira StatusMenu` under `/Applications/Avira Security.app/Contents/Helpers/Avira StatusMenu.app/Contents/MacOS/`. This is a historical Avira Security component, not a current Prime-specific detector: the [publisher currently lists Mac Avira Security 2.3.9](https://support.avira.com/hc/en-us/articles/360010656158-Current-Avira-versions), while the report identifies StatusMenu 2.0.0. Confirm current process, path and subscription before emitting a Mac presence rule.

## Operating system support

The [current requirements table](https://support.avira.com/hc/en-us/articles/34186031789457-System-requirements-to-install-Avira-products) lists Windows, macOS, Android and iOS. The [Mac license guide](https://support.avira.com/hc/en-us/articles/360014000157-Avira-licenses-for-macOS) distinguishes the Mac app from the Prime license. No retail Linux desktop Prime product was verified; an Avira engine CVE naming Linux is not proof of Prime for Linux.

## Network telemetry

Avira's [Prime overview](https://support.avira.com/hc/en-us/articles/360000786705-What-is-Avira-Prime) requires Internet access for installation and antivirus updates. Account management, cloud reputation, optional VPN and browser protection can produce different destinations. No host was verified as unique to the installed Prime antivirus component, so this card omits fixed domain indicators. Join process-to-network events to the Avira directory, signature, package and enabled module.

## Signing certificates

The [2026 endpoint inventory](https://analysepc.malekal.com/en/software/avira/) reports a Windows signer name **Avira Operations GmbH** for observed Avira components. The signature certificate serial and SHA-256 fingerprint were not independently established for a current binary, and a Mac signing identity was not confirmed. Verify the local file chain and avoid treating shared-engine binaries as Prime-specific.

## Company and iconography

[Avira's corporate material](https://www.avira.com/en/adware-removal) dates its founding to **1986 in Germany**. [Gen Digital](https://newsroom.gendigital.com/2022-11-07-Introducing-Gen-The-Company-to-Power-Digital-Freedom) lists Avira among its consumer security brands. The official Prime page and support illustrations use Avira's red umbrella mark. The purchasing entity and module vendors should be identified per subscription and geography.

## Analyst notes

The core process/path combination establishes an Avira-branded Windows installation, not a paid Prime tier. Check installed display name, subscription account, protection service status, update health, exclusions and active VPN/password modules. The Mac helper labels require on-device validation before any process allowlist.

## TPRM intake considerations

**Potential risk:** antivirus inspection and sample submission, browser data, optional VPN traffic, password storage, software update actions and account-linked device inventory. **Intake evidence:** request the exact Prime modules enabled by OS, legal entity, administrator roles and MFA, sample and URL telemetry terms, VPN logging and region, password vault recovery, subprocessors, retention, incident notice, update cadence, exceptions, uninstall/deletion and coexistence with managed EDR.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:46:24Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [AV-TEST 2026 endurance assessment includes Avira Security for Windows](https://www.av-test.org/en/news/atp-endurance-test-in-2026-24-security-products-for-windows/) — 2026-09-29; independent engine efficacy assessment, not a Prime-specific exploit.

## Sources

- [Prime product family and account model](https://support.avira.com/hc/en-us/articles/360000786705-What-is-Avira-Prime) (First Party)
- [Current Avira system requirements](https://support.avira.com/hc/en-us/articles/34186031789457-System-requirements-to-install-Avira-products) (First Party)
- [Mac app licensing and installation](https://support.avira.com/hc/en-us/articles/360014000157-Avira-licenses-for-macOS) (First Party)
- [Avira Windows process, path and signer inventory](https://analysepc.malekal.com/en/software/avira/) (Third Party)
- [Gen Digital security advisory archive](https://www.gendigital.com/us/en/contact-us/security-advisories/) (First Party; historical component names)
- [AV-TEST 2026 ATP consumer cohort](https://www.av-test.org/en/news/atp-endurance-test-in-2026-24-security-products-for-windows/) (Third Party)
- [Historical Avira Mac StatusMenu crash report](https://forum.portfolio-performance.info/uploads/short-url/tbXLaDgOo3YJEaaIdLPN3D0aEkd.pdf#page=90) (Third Party)
- [Current Avira versions](https://support.avira.com/hc/en-us/articles/360010656158-Current-Avira-versions) (First Party)
