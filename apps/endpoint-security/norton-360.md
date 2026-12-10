---
title: Norton 360
slug: norton-360
category: endpoint-security
summary: Consumer device-security suite with antivirus, web protection and plan-dependent privacy and identity services.
vendor: Gen Digital Inc. (Norton)
website: https://us.norton.com/products/norton-360
updated: '2026-12-10'
updated_utc: '2026-12-10T16:12:34Z'
supported_os:
- name: Windows
  scope: Norton 360 desktop protection; feature availability differs by plan and processor architecture.
  source: https://us.norton.com/products/norton-360
  source_party: first-party
- name: macOS
  scope: Norton 360 Mac application; Norton lists its current compatible macOS releases separately.
  source: https://support.norton.com/sp/en/me/home/current/solutions/kb20080515115252EN
  source_party: first-party
- name: Android
  scope: Norton mobile device-security application; no Windows image implication.
  source: https://us.norton.com/products/norton-360
  source_party: first-party
- name: iOS
  scope: Norton mobile device-security application; no Windows image implication.
  source: https://us.norton.com/products/norton-360
  source_party: first-party
indicators:
  binaries:
  - value: NortonSvc.exe
    role: Windows Norton 360 core service observed in current 26.x file and 2026 endpoint reports.
    source: https://www.freefixer.com/library/file/NortonSvc.exe-323668/
    source_party: third-party
  paths:
  - value: 'C:\Program Files\Norton\Suite\'
    role: Product-scoped Norton 360 26.x installation folder containing NortonSvc.exe.
    source: https://www.freefixer.com/library/file/NortonSvc.exe-323668/
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: com.norton.daemon
      role: Norton Mac background daemon observed in a 2026 EtreCheck process snapshot; check installed subscription before attributing to 360.
      source: https://discussions-apple.com/thread/256381595/
      source_party: third-party
    - value: com.norton.mes.networkextension
      role: Norton Mac network extension process observed in the same 2026 endpoint report; suite features may vary.
      source: https://discussions-apple.com/thread/256381595/
      source_party: third-party
    paths:
    - value: /Applications/Norton.app/
      role: Norton Mac app bundle in the 2026 endpoint report; this establishes Norton installation, not the 360 subscription tier.
      source: https://discussions-apple.com/thread/256381595/
      source_party: third-party
      detect: false
recent_research:
- title: Security Evaluation — Gen Digital Norton 360, September 2026
  url: https://selabs.uk/wp-content/uploads/2026/09/security-evaluation-test-report-gen-digital-norton-360-2026-09-factsheet_v.1.pdf
  published_utc: '2026-09-01'
  scope_note: Independent home endpoint protection evaluation of Norton 360; it is a product test, not evidence of an exploit.
---

# Norton 360

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Norton%20360). Historical Symantec norton_360 identifiers do not establish a current Gen Digital 26.x suite-wide CPE.

## Application brief

[Norton 360](https://us.norton.com/products/norton-360) bundles consumer device security with plan-dependent VPN, browser/privacy, cloud-backup, dark-web or identity services. [AV-TEST](https://av-test.org/en/antivirus/home-windows/windows-11/october-2026/norton-norton-360-26.8--26.9-261517/) tested the 26.8/26.9 Windows product in 2026. The family includes several subscriptions and regional LifeLock combinations; those plans do not merit duplicate endpoint cards unless they install materially different agents. Norton 360 is a consumer product and should not be confused with former Symantec enterprise endpoint agents.

## Endpoint footprint

**Windows:** A [current 26.11.11250 `NortonSvc.exe` file observation](https://www.freefixer.com/library/file/NortonSvc.exe-323668/) identifies the file as Norton 360's service under `C:\Program Files\Norton\Suite\`. A [2026 endpoint log](https://www.bleepingcomputer.com/forums/t/816617/i-have-it-allvirus-trojan-spyware-and-malware/page-2) independently records the same service path and Norton Antivirus service label; additional firewall and tools services may exist by edition. The detection uses the service plus its folder. The product's visible UI and optional VPN or firewall should be checked in installed-product inventory, not inferred from `NortonSvc.exe` alone.

**macOS:** [Norton's September 2026 compatibility matrix](https://support.norton.com/sp/en/me/home/current/solutions/kb20080515115252EN) lists Norton 360 for Mac. A [2026 EtreCheck endpoint report](https://discussions-apple.com/thread/256381595/) records `com.norton.daemon` and `com.norton.mes.networkextension` as running Norton processes, plus `/Applications/Norton.app/` and NortonLifeLock signature attribution. These establish Norton Mac software presence, but the report does not expose its subscription tier; confirm Norton 360 in the account or installed-app details. The app bundle is context-only for process hunting because the exact daemon executable path was not recorded.

## Operating system support

The [Norton 360 product page](https://us.norton.com/products/norton-360) covers **Windows, macOS, Android and iOS**, with feature differences by OS and subscription. [Norton's Mac compatibility matrix](https://support.norton.com/sp/en/me/home/current/solutions/kb20080515115252EN) should be used for supported macOS versions. No consumer Linux Norton 360 desktop app was confirmed.

## Network telemetry

The suite can contact update, cloud reputation, account, backup, VPN, and identity-monitoring services, depending on active features in the [product offering](https://us.norton.com/products/norton-360). No endpoint hostname was verified as unique to `NortonSvc.exe` or the Mac app. Pair process-to-network events with path, signature, account/tenant, feature and proxy context; a visit to a Norton website is not installation evidence.

## Signing certificates

The [current 26.11 file sample](https://www.freefixer.com/library/file/NortonSvc.exe-323668/) reports `NortonSvc.exe` digitally signed by **Gen Digital Inc.**; a [2026 endpoint log](https://www.bleepingcomputer.com/forums/t/816617/i-have-it-allvirus-trojan-spyware-and-malware/page-2) also shows Gen Digital signer attribution. No current certificate serial, validity dates, issuer chain and SHA-256 certificate fingerprint were verified. Inspect the local file signature and chain before signer policy; historical NortonLifeLock names may appear on older builds.

## Company and iconography

[Gen's company fact sheet](https://filecache.mediaroom.com/mr5mr_nortonlifelock/178867/download/Gen-Digital-Fact-Sheet-Final.pdf) traces the **Norton brand to 1982 in the United States** and the Gen Digital launch to **2022**, with dual headquarters in Tempe, Arizona and Prague. [Gen's announcement](https://newsroom.gendigital.com/2022-11-07-Introducing-Gen-The-Company-to-Power-Digital-Freedom) lists Norton among its consumer brands. The official product page displays Norton's yellow checkmark branding; this visual mark is not a substitute for signature validation.

## Analyst notes

Confirm subscription SKU, installed version, active protection, exclusions, backup/VPN features, and account owner. A valid `NortonSvc.exe` signature plus expected folder supports application presence but not policy compliance or health. Norton AntiVirus security advisories may affect shared components, but this brief does not count them against 360 until product-specific scope is established.

## TPRM intake considerations

**Potential risk:** antivirus and browser monitoring, optional cloud backup of user files, VPN routing, identity data collection, and family/consumer accounts on managed endpoints. **Intake evidence:** determine the purchased edition and legal entity; verify account MFA, admin and family sharing, sample submission, identity-data categories, backup region/retention, VPN logs, subprocessors, incident notice, update cadence, exceptions, coexistence with enterprise EDR, export and deletion. Review optional feature terms before assigning a single risk rating to all Norton 360 plans.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:34:47Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Security Evaluation — Gen Digital Norton 360, September 2026](https://selabs.uk/wp-content/uploads/2026/09/security-evaluation-test-report-gen-digital-norton-360-2026-09-factsheet_v.1.pdf) — September 2026; independent security effectiveness assessment, not exploit reporting.

## Sources

- [Norton 360 product description](https://us.norton.com/products/norton-360) (First Party; feature and OS scope)
- [Norton 360 Mac compatibility](https://support.norton.com/sp/en/me/home/current/solutions/kb20080515115252EN) (First Party)
- [Current NortonSvc.exe product and signing sample](https://www.freefixer.com/library/file/NortonSvc.exe-323668/) (Third Party)
- [2026 Norton service observation](https://www.bleepingcomputer.com/forums/t/816617/i-have-it-allvirus-trojan-spyware-and-malware/page-2) (Third Party)
- [2026 Norton Mac process and app observation](https://discussions-apple.com/thread/256381595/) (Third Party)
- [AV-TEST Norton 360 October 2026](https://av-test.org/en/antivirus/home-windows/windows-11/october-2026/norton-norton-360-26.8--26.9-261517/) (Third Party)
