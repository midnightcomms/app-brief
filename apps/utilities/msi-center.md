---
title: MSI Center
slug: msi-center
category: utilities
summary: MSI Windows hardware control and update application with modular performance, device, and driver features.
vendor: Micro-Star International Co., Ltd.
website: https://www.msi.com/Landing/MSI-Center
updated: '2026-12-22'
updated_utc: '2026-12-22T22:31:03Z'
supported_os:
- name: Windows
  scope: Microsoft Store MSI Center product 9NVMNJCR03XV and 9426MICRO-STARINTERNATION.MSICenter package family; companion MSI Center services install outside WindowsApps.
  source: https://pl.msi.com/faq/faq-11322
  source_party: first-party
indicators:
  binaries:
  - value: DCv2.exe
    role: Main MSI Center Store UI process in the versioned 9426MICRO-STARINTERNATION.MSICenter WindowsApps package
    source: https://www.bleepingcomputer.com/forums/t/812659/i-may-be-infected-would-like-to-be-sure/page-2
    source_party: third-party
  - value: MSI.CentralServer.exe
    role: MSI Center companion server under Program Files (x86); contextual because it is outside the exact Store package
    source: https://www.bleepingcomputer.com/forums/t/812659/i-may-be-infected-would-like-to-be-sure/page-2
    source_party: third-party
    detect: false
  - value: MSI_Central_Service.exe
    role: MSI Center companion service under Program Files (x86); contextual service process
    source: https://www.bleepingcomputer.com/forums/t/812659/i-may-be-infected-would-like-to-be-sure/page-2
    source_party: third-party
    detect: false
  - value: CC_Engine_x64.exe
    role: MSI Center engine child process launched by CentralServer in one endpoint inventory
    source: https://www.bleepingcomputer.com/forums/t/812659/i-may-be-infected-would-like-to-be-sure/page-2
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\9426MICRO-STARINTERNATION.MSICenter_
    role: Version-independent prefix for observed MSI Center Store UI package
    source: https://www.bleepingcomputer.com/forums/t/812659/i-may-be-infected-would-like-to-be-sure/page-2
    source_party: third-party
  - value: C:\Program Files (x86)\MSI\MSI Center\
    role: Companion MSI Center services and engine folder; contextual, not the exact Store UI package
    source: https://www.bleepingcomputer.com/forums/t/812659/i-may-be-infected-would-like-to-be-sure/page-2
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research:
- title: MSI Center NTIOLib_X64 Origin Validation Error Local Privilege Escalation Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-430/
  published_utc: '2026-07-15'
  scope_note: ZDI reports CVE-2026-6102 in an MSI Center driver, fixed in 2.0.69.0; exact Store package and driver version must be checked.
windows_process_path_guard: true
---

# MSI Center

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:msi:center:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=MSI%20Center). NVD maps MSI Center under msi:center; Dragon Center and Center Pro are separate CPE families. NBFoundation Service and NTIOLib driver affectedness require installed component versions.

## Application brief

[MSI Center](https://www.msi.com/Landing/MSI-Center) is a modular control application for supported MSI laptops, desktops, motherboards, and other hardware. Modules can monitor hardware, select performance and fan scenarios, control display and lighting features, manage audio and network prioritization, run diagnostics, and download MSI features or drivers. MSI's [March 2026 support note](https://pl.msi.com/faq/faq-11322) links exact Microsoft Store product **9NVMNJCR03XV**. Module availability depends on the device model and region; a Store install does not imply that every feature is installed or enabled.

## Operating system support

This card covers the **Windows** MSI Center Store application and its observed companion services. The [MSI product page](https://www.msi.com/Landing/MSI-Center) describes Windows hardware management. No official macOS or Linux MSI Center desktop client is claimed. Dragon Center and MSI Center Pro are different product families and must not inherit this Store package ID.

## Endpoint footprint

An [independent January 2026 FRST endpoint report](https://www.bleepingcomputer.com/forums/t/812659/i-may-be-infected-would-like-to-be-sure/page-2) shows `DCv2.exe` running from `C:\Program Files\WindowsApps\9426MICRO-STARINTERNATION.MSICenter_2.0.64.0_x64__kzh8wxbdkxb8p\DCv2\`. The same report shows `MSI.CentralServer.exe`, `MSI_Central_Service.exe`, and `CC_Engine_x64.exe` in `C:\Program Files (x86)\MSI\MSI Center\`. The generated Store detection pairs `DCv2.exe` with the version-independent WindowsApps prefix; companion process names and the separate folder are displayed for investigation but are not promoted into the exact Store-package rule. Verify the current package version, module inventory, and MSI services on the endpoint.

## Network telemetry

The [MSI Center feature guide](https://www.msi.com/Landing/MSI-Center) describes Live Update, module downloads, and hardware or feature checks. These features may contact MSI infrastructure, but a stable MSI Center-exclusive hostname or URL pattern was not verified for this Store package. MSI's public support site and update domains can be used by other MSI products. Correlate package and service activity with the device model, module action, destination, downloaded file signature, and user or admin initiation.

## Signing certificates

The [FRST report](https://www.bleepingcomputer.com/forums/t/812659/i-may-be-infected-would-like-to-be-sure/page-2) attributes the `DCv2.exe` image to **Micro-Star INT'L CO., LTD.** and companion services to **MICRO-STAR INTERNATIONAL CO., LTD.** These are signer-name observations from one endpoint, not a verified current certificate serial or fingerprint. Confirm the installed package manifest and Authenticode signature before enforcing a signer filter.

## Company and iconography

[MSI](https://www.msi.com/about/brandStory) was founded on **4 August 1986** in **Taiwan**; the [Taiwan company register](https://findbiz.nat.gov.tw/fts/company/22178368?fhl=en) corroborates the registration date. The [MSI Center product page](https://www.msi.com/Landing/MSI-Center) and [Store listing](https://www.microsoft.com/en-us/p/msi-center/9nvmnjcr03xv) show current red MSI branding and application iconography. Visual appearance is a weak signal; use Store ID, package family, process path, and signature for attribution.

## Analyst notes

MSI Center has legitimate reasons to alter device settings, update software and drivers, and run privileged companion services. Those capabilities make its presence relevant to endpoint governance and make old vulnerable builds a local attack surface. A Store app identity alone does not identify the installed NBFoundation Service or `NTIOLib_X64.sys` version. Compare both before treating any listed CVE as applicable.

## TPRM intake considerations

**Potential risk.** MSI Center can update drivers or firmware-facing components, change performance and network behavior, and operate services with elevated privileges. [ZDI's July 2026 advisory](https://www.zerodayinitiative.com/advisories/ZDI-26-430/) describes a local privilege escalation in the `NTIOLib_X64.sys` driver, fixed in MSI Center 2.0.69.0. [NBFoundation Service research](https://github.com/LittleSuRii/CVE-2026-MSIAPService) describes a permissive named pipe and a fix in MSI Center 2.0.70.0. The component version must be checked separately from the Store UI.

**Questions and evidence to request.** Record supported models, Store and companion service deployment owners, exact UI/service/driver versions, automatic update policy, privilege boundaries, module allowlisting, firmware or driver change approval, outbound update destinations, signing verification, audit logs, rollback, vulnerability notification, and whether users can install additional modules without admin approval.

## CVEs published in the past six months

**Verified NVD product mentions: at least 5.** These CVEs were published from 2026-06-22 through 2026-12-22 UTC and mention this product explicitly; checked 2026-12-22T22:30:57Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-157961](https://nvd.nist.gov/vuln/detail/CVE-2026-157961) | 2026-12-22 | MSI Center 2.0.74.0 exposes an unauthenticated loopback command interface in MSI.CentralServer.exe; a local attacker can traverse out of the intended directory and escalate privileges. | 8.4 (v3.1, HIGH) |
| [CVE-2026-6102](https://nvd.nist.gov/vuln/detail/CVE-2026-6102) | 2026-07-29 | Insufficient origin validation in the MSI Center NTIOLib_X64.sys driver can allow local privilege escalation to SYSTEM. | 7.8 (v3.0, HIGH) |
| [CVE-2026-37454](https://nvd.nist.gov/vuln/detail/CVE-2026-37454) | 2026-06-25 | An MSI NBFoundation Service named-pipe command exposes privileged registry operations to an authenticated low-privilege user. | 7.5 (v3.1, HIGH) |
| [CVE-2026-37453](https://nvd.nist.gov/vuln/detail/CVE-2026-37453) | 2026-06-25 | An MSI NBFoundation Service named-pipe command exposes physical-memory and I/O-port operations to an authenticated low-privilege user. | 7.5 (v3.1, HIGH) |
| [CVE-2026-37452](https://nvd.nist.gov/vuln/detail/CVE-2026-37452) | 2026-06-25 | MSI NBFoundation Service named-pipe commands can let an authenticated low-privilege user run a process with SYSTEM privileges in affected MSI Center installations. | 7.5 (v3.1, HIGH) |

## Threat intelligence and security research

- [MSI Center NTIOLib_X64 Origin Validation Error Local Privilege Escalation Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-430/) (15 July 2026). ZDI identifies CVE-2026-6102, a local SYSTEM escalation through a driver command-origin check, and states the fix is MSI Center 2.0.69.0.
- [MSI Center — How to gain SYSTEM privileges in seconds](https://mrbruh.com/msicenter/) (research published after the 1 July 2026 embargo). The researcher describes the NBFoundation Service named pipe, local privilege boundary, and MSI Center 2.0.70.0 fix. The account also discusses authenticated access to the pipe over SMB on a LAN.

## Sources

- [MSI Center product and modules](https://www.msi.com/Landing/MSI-Center) (First party; capabilities, iconography; reviewed 2026-12-10 UTC)
- [MSI support note linking exact Store ID](https://pl.msi.com/faq/faq-11322) (First party; exact Windows product identity; reviewed 2026-12-10 UTC)
- [Observed MSI Center Store and companion processes](https://www.bleepingcomputer.com/forums/t/812659/i-may-be-infected-would-like-to-be-sure/page-2) (Third party endpoint report; binaries, paths, signer names; reviewed 2026-12-10 UTC)
- [MSI company history](https://www.msi.com/about/brandStory) (First party; founding year; reviewed 2026-12-10 UTC)
- [Taiwan company registration](https://findbiz.nat.gov.tw/fts/company/22178368?fhl=en) (Third party government register; founding location and date; reviewed 2026-12-10 UTC)
- [NVD MSI Center CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=MSI%20Center) (Third party; product mapping and adjacent product boundaries; reviewed 2026-12-10 UTC)
- [NVD CVE-2026-37452](https://nvd.nist.gov/vuln/detail/CVE-2026-37452), [CVE-2026-37453](https://nvd.nist.gov/vuln/detail/CVE-2026-37453), [CVE-2026-37454](https://nvd.nist.gov/vuln/detail/CVE-2026-37454), and [CVE-2026-6102](https://nvd.nist.gov/vuln/detail/CVE-2026-6102) (Third party; publication dates and CVSS; reviewed 2026-12-10 UTC)
- [NBFoundation Service disclosure](https://github.com/LittleSuRii/CVE-2026-MSIAPService) (Third party researcher; MSI Center product scope and fixed version; reviewed 2026-12-10 UTC)
- [ZDI driver advisory](https://www.zerodayinitiative.com/advisories/ZDI-26-430/) (Third party research; affected product and fixed version; reviewed 2026-12-10 UTC)
