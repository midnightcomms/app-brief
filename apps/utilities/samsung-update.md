---
title: Samsung Update
slug: samsung-update
category: utilities
summary: Samsung PC utility for locating and installing device BIOS, driver, firmware, and approved app updates.
vendor: Samsung Electronics Co., Ltd.
website: https://www.samsung.com/us/support/answer/ANS10001472/
first_party_domains:
- samsungmobile.com
updated: '2026-12-30'
updated_utc: '2026-12-30T00:15:00Z'
supported_os:
- name: Windows
  scope: Samsung PC utility, preinstalled on some Galaxy Book models and available as Microsoft Store item 9NQ3HDB99VBF. Active service-path evidence is from a user system inventory, while the Store package executable was not measured.
  source: https://www.samsung.com/us/support/answer/ANS10001472/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: SUService.exe
    role: Samsung Update service image in a 2025 Windows system inventory; pair with its observed SamsungUpdate directory.
    source: https://www.bleepingcomputer.com/forums/t/811775/teams-taken-over-by-rouge-program/page-2
    source_party: third-party
  - value: SUUserModeWorker.exe
    role: Samsung Update scheduled user-mode worker in the same Windows inventory.
    source: https://www.bleepingcomputer.com/forums/t/811775/teams-taken-over-by-rouge-program/page-2
    source_party: third-party
  - value: SamsungUpdate.exe
    role: Older conventional Samsung Update image observed as an installed file in a sandbox; not an observed Store image or active process in that run.
    source: https://any.run/report/eb6cadab7275f2faf3c6386408de764c1a7b7ce6e9b09dbf56cc9accb5a8ebd6/e9756f37-5675-4c90-be58-f89964af5f1f
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Samsung\SamsungUpdate\
    role: Observed conventional service and worker installation root, distinct from the Store package.
    source: https://www.bleepingcomputer.com/forums/t/811775/teams-taken-over-by-rouge-program/page-2
    source_party: third-party
  - value: C:\Program Files (x86)\Samsung\Update\SamsungUpdate.exe
    role: Older installed image found in a sandbox's file activity, context only; distribution and current version unverified.
    source: https://any.run/report/eb6cadab7275f2faf3c6386408de764c1a7b7ce6e9b09dbf56cc9accb5a8ebd6/e9756f37-5675-4c90-be58-f89964af5f1f
    source_party: third-party
    detect: false
  - value: C:\Program Files\WindowsApps\SAMSUNGELECTRONICSCO.LTD.SamsungUpdate_
    role: Version-independent prefix of the exact Store package family, observed as installed version 3.0.110.0; the Store executable is not identified.
    source: https://www.bleepingcomputer.com/forums/t/811775/teams-taken-over-by-rouge-program/page-2
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research:
- title: Samsung Mobile Security November 2026 PC Updates — Samsung Update CVE-2026-21175
  url: https://security.samsungmobile.com/serviceWeb.smsb?year=2026&month=11
  published_utc: '2026-11-03'
  scope_note: Samsung's PC bulletin says Samsung Update before 3.0.111.0 permits local arbitrary code execution through incorrect permissions. The Store and conventional installed versions must be checked separately.
---

# Samsung Update

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Samsung%20Update). NVD's reviewed exact-name CPE search returned no Samsung Update product CPE. Samsung's directly scoped PC advisory establishes the listed CVE despite the unmapped CPE; Store and preinstalled build applicability requires installed-version review.
## Application brief

[Samsung Update](https://www.samsung.com/us/support/answer/ANS10001472/) is Samsung's Windows PC maintenance utility. Samsung says it can identify a supported PC model, find BIOS and driver updates, download update packages, and install Samsung applications. Those operations may change low-level device components and require restarts. Its output is specific to a Samsung model and installed hardware, so an operator should record model, BIOS/driver versions, update source, and chosen package before assessing an event.

The ranked [Microsoft Store item 9NQ3HDB99VBF](https://www.microsoft.com/en-us/p/samsung-update/9nq3hdb99vbf) lists **Samsung Electronics Co. Ltd.** and package family `SAMSUNGELECTRONICSCO.LTD.SamsungUpdate_3c1yjt4zspk6g` in the [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NQ3HDB99VBF?market=US&languages=en-US). A [2025 user system inventory](https://www.bleepingcomputer.com/forums/t/811775/teams-taken-over-by-rouge-program/page-2) records a version 3.0.110.0 Store package under that family, plus separately installed Samsung Update service files. It does not expose the Store app's executable path. This chart identity stays in progress until a Store image is observed.

## Operating system support

This brief covers **Windows on Samsung PCs**. The [Samsung PC guide](https://pcmanagement.biz.samsung.com/support-resources/samsung-update-app-guide/) and [current support page](https://www.samsung.com/us/support/answer/ANS10001472/) describe Windows 10 and 11 usage, with features varying by model. Samsung phones and tablets have different update mechanisms; this card does not assign these Windows indicators to Android or macOS.

## Endpoint footprint

A [third-party user system inventory](https://www.bleepingcomputer.com/forums/t/811775/teams-taken-over-by-rouge-program/page-2) records signed `SUService.exe` and `SUUserModeWorker.exe` under `C:\Program Files\Samsung\SamsungUpdate\`, plus a `SamsungUpdate\UserModeWorker` scheduled task. The active hunt combines those two image names with that folder. The same inventory separately lists Store package `SAMSUNGELECTRONICSCO.LTD.SamsungUpdate_3.0.110.0_x64__3c1yjt4zspk6g` under `C:\Program Files\WindowsApps\`; it does not tie a sampled executable to that package path. A separate [sandbox file listing](https://any.run/report/eb6cadab7275f2faf3c6386408de764c1a7b7ce6e9b09dbf56cc9accb5a8ebd6/e9756f37-5675-4c90-be58-f89964af5f1f) contains an older `C:\Program Files (x86)\Samsung\Update\SamsungUpdate.exe` image. That file was not the analyzed Samsung Internet updater process and is retained as context only. Samsung's [update guide](https://pcmanagement.biz.samsung.com/support-resources/samsung-update-app-guide/) also describes a `SamsungUpdate` folder in the user's download location after manual driver downloads; it is not a fixed executable location.

## Network telemetry

The utility must obtain product and update metadata and can download driver, BIOS, and application packages. Samsung's guide also describes redirects into Microsoft Store for some apps. No stable Samsung Update-exclusive hostname, port, or TLS identity was verified, so the generated network hunts pivot from the guarded service and worker images to observed connections. Correlate device model, vendor-signed package, download destination, update session, and resulting driver/BIOS change. Samsung Internet's updater domain is a different product and is not included here.

## Signing certificates

The [system inventory](https://www.bleepingcomputer.com/forums/t/811775/teams-taken-over-by-rouge-program/page-2) attributes `SUService.exe` and `SUUserModeWorker.exe` to **Samsung Electronics Co., Ltd.** in its signature/publisher notation. That is a third-party observation of historical files, not a current leaf certificate with serial, fingerprint, or validity dates. The Microsoft catalog publisher similarly does not establish the installed file signature. Validate both package publisher and PE signature locally before a signer-only hunt or trust decision.

## Company and iconography

[Samsung Electronics' own history](https://news.samsung.com/global/the-history-of-samsung-electronics-1-paving-a-new-path-19681970) dates its establishment to **1969** in **South Korea**. This is the named software publisher, distinct from the earlier Samsung trading group. The Samsung Update tile uses Samsung branding and a maintenance/update motif; icon recognition can assist inventory triage but does not authenticate a package or endpoint image.

## Analyst notes

Samsung Update is legitimate device-management software, but BIOS and driver changes can alter hardware behavior or interrupt service. Review update success, restart, rollback, and user authorization. The [Samsung PC advisory](https://security.samsungmobile.com/serviceWeb.smsb?year=2026&month=11) names a local code-execution issue before 3.0.111.0; the observed Store package version 3.0.110.0 predates that fix, but its 2025 observation does not establish the version on today's endpoint. Check the installed package and service versions before prioritizing remediation.

## TPRM intake considerations

**Potential risk.** The utility can install privileged drivers and firmware, fetch packages over a network, and enumerate model or hardware information. A failed BIOS or driver update can impair devices, while an outdated local service may expose a privilege-escalation path. Distribution through preinstallation, Microsoft Store, and manual downloads complicates version ownership.

**Questions and evidence to request.** Confirm supported Samsung models and Windows versions, update approval policy, driver and BIOS signing, package provenance, maintenance windows, forced-restart controls, rollback and recovery process, network destinations, telemetry fields and retention, administrator rights, service hardening, vulnerability notification, fix deployment for CVE-2026-21175, and whether application updates are managed by IT or individual users.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 1.** The publisher's linked advisories assign these CVE IDs in the 2026-06-30 through 2026-12-30 UTC publication window; checked 2026-12-30T00:14:20Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-21175](https://security.samsungmobile.com/serviceWeb.smsb?year=2026&month=11) | 2026-11-16 | Incorrect permissions on a critical resource allow a local attacker to execute arbitrary code in Samsung Update before 3.0.111.0. [Vendor confirmation](https://security.samsungmobile.com/serviceWeb.smsb?year=2026&month=11) | 8.6 (v4.0, HIGH) |
## Threat intelligence and security research

- [Samsung Mobile Security November 2026 PC Updates — Samsung Update CVE-2026-21175](https://security.samsungmobile.com/serviceWeb.smsb?year=2026&month=11) — published 2026-11-03 UTC. Samsung describes incorrect permission assignment in Samsung Update before 3.0.111.0 and a local arbitrary-code-execution impact. This advisory establishes product scope, not exploitation on any particular device.

## Sources

- [Samsung PC update guidance](https://www.samsung.com/us/support/answer/ANS10001472/) (First party; product function, model scope, Store availability; GET reviewed 2026-12-30 UTC)
- [Samsung Update app guide](https://pcmanagement.biz.samsung.com/support-resources/samsung-update-app-guide/) (First party; BIOS, driver, app workflow and download folder; GET reviewed 2026-12-30 UTC)
- [Microsoft catalog item 9NQ3HDB99VBF](https://displaycatalog.mp.microsoft.com/v7.0/products/9NQ3HDB99VBF?market=US&languages=en-US) (Third-party platform; exact Store title, publisher, package family; GET reviewed 2026-12-30 UTC)
- [Samsung PC user system inventory](https://www.bleepingcomputer.com/forums/t/811775/teams-taken-over-by-rouge-program/page-2) (Third party; historical Store package, service images, task, paths and signer observations; GET reviewed 2026-12-30 UTC)
- [Sandbox installed-file listing](https://any.run/report/eb6cadab7275f2faf3c6386408de764c1a7b7ce6e9b09dbf56cc9accb5a8ebd6/e9756f37-5675-4c90-be58-f89964af5f1f) (Third party; older conventional SamsungUpdate.exe image path only; GET reviewed 2026-12-30 UTC)
- [Samsung Electronics founding history](https://news.samsung.com/global/the-history-of-samsung-electronics-1-paving-a-new-path-19681970) (First party; 1969 South Korean company origin; GET reviewed 2026-12-30 UTC)
- [Samsung November 2026 PC security advisory](https://security.samsungmobile.com/serviceWeb.smsb?year=2026&month=11) (First party; product-specific CVE and fixed version; GET reviewed 2026-12-30 UTC)
- [NVD CVE-2026-21175](https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2026-21175) (Third party; publication date and CVSS 4.0 score; GET reviewed 2026-12-30 UTC)
- [NVD Samsung Update CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Samsung%20Update) (Third party; no exact product CPE; GET reviewed 2026-12-30 UTC)
