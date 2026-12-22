---
title: Microsoft PC Manager
slug: microsoft-pc-manager
category: utilities
summary: Windows maintenance utility for cleanup, startup management, and device performance checks.
vendor: Microsoft
website: https://pcmanager.microsoft.com/
updated: '2026-12-22'
updated_utc: '2026-12-22T22:23:02Z'
supported_os:
- name: Windows
  scope: Windows 10 and 11 Microsoft.MicrosoftPCManager Store package; direct installer is a separate distribution channel.
  source: https://apps.microsoft.com/detail/9pm860492szd
  source_party: first-party
indicators:
  binaries:
  - value: MSPCManager.exe
    role: Main PC Manager user interface process in the Microsoft Store package
    source: https://analysepc.malekal.com/en/executables/mspcmanager-exe/
    source_party: third-party
  - value: MSPCManagerService.exe
    role: Background PC Manager service process in observed Store package builds
    source: https://www.file.net/process/mspcmanagerservice.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.MicrosoftPCManager_
    role: Version-independent Store package prefix for the two reviewed PC Manager processes
    source: https://analysepc.malekal.com/en/executables/mspcmanager-exe/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
windows_process_path_guard: true
---

# Microsoft PC Manager

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:microsoft:pc_manager:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20PC%20Manager). NVD PC Manager application family explicitly links to Store ID 9PM860492SZD; affected versions still require per-CVE review.

## Application brief

[Microsoft PC Manager](https://apps.microsoft.com/detail/9pm860492szd) is a Windows utility for storage cleanup, process and startup management, and device performance checks. Microsoft's [privacy statement](https://learn.microsoft.com/en-us/windows/privacy/copilot-supplemental-terms) says it can scan the device on request, delete unneeded files, optimize cache, stop or recover from unauthorized changes, and block selected pop-ups. Region availability and features vary. The ranked Store identity is **9PM860492SZD**; a separate direct installer may have a different path and update channel.

## Operating system support

This brief covers the **Windows** PC Manager Store package. No macOS or Linux agent is claimed. Confirm the installed package family and architecture before using these paths for inventory.

## Endpoint footprint

[AnalysePC observations](https://analysepc.malekal.com/en/executables/mspcmanager-exe/) record `MSPCManager.exe` under `C:\Program Files\WindowsApps\Microsoft.MicrosoftPCManager_3.23.0.0_x64__8wekyb3d8bbwe\PCManager\`, with other versioned Store builds and a separate direct-install `C:\Program Files\Microsoft PC Manager\` path. [File.net](https://www.file.net/process/mspcmanagerservice.exe.html) records `MSPCManagerService.exe` in the same Store package family and names the `PCManager Service Store` service. The detection uses the Store package prefix with each process name; the direct-install variant is context for investigation, not an exact Store-chart match.

## Network telemetry

No host uniquely attributable to this PC Manager package was verified. Updates, feedback, and Microsoft services can create traffic that is not evidence of a PC Manager session. Correlate process activity with package inventory, service start, user action, and local cleanup events.

## Signing certificates

[File.net](https://www.file.net/process/mspcmanagerservice.exe.html) reports a Microsoft-signed `MSPCManagerService.exe`, but gives no product-scoped leaf certificate serial or fingerprint. Treat **Microsoft** as a sourced signer observation for that service only, then verify the current UI and service binaries locally.

## Company and iconography

[Microsoft](https://news.microsoft.com/facts-about-microsoft/) was founded in **1975** in the **United States**. Its [Store listing](https://apps.microsoft.com/detail/9pm860492szd) and [product page](https://pcmanager.microsoft.com/) show current PC Manager iconography; visual similarity is not a trust signal.

## Analyst notes

The utility can legitimately alter startup settings and delete files, so those actions require user and policy context. The package path and signer help distinguish a supported installation from a renamed executable. Prior [PC Manager local elevation issues](https://nvd.nist.gov/vuln/detail/CVE-2025-29975) affect older versions; the cited CVE was published outside this page's six-month window.

## TPRM intake considerations

**Potential risk.** PC Manager can change device configuration, remove files, monitor processes, and collect diagnostics. Microsoft's [privacy statement](https://learn.microsoft.com/en-us/windows/privacy/copilot-supplemental-terms) says an opt-in pop-up feature can send screenshots to Microsoft, so organizations should review data handling and opt-in policy before deployment.

**Questions and evidence to request.** Confirm regional availability, managed deployment and update path, least-privilege service behavior, cleanup and rollback policy, diagnostic data settings, screenshot opt-in controls, change logging, version inventory, and incident response for unintended file removal.

## CVEs published in the past six months

**NVD count for mapped CPE: 2.** CVEs published from 2026-06-22 through 2026-12-22 UTC and associated with the mapped CPE family; checked 2026-12-22T22:10:05Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-58636](https://nvd.nist.gov/vuln/detail/CVE-2026-58636) | 2026-07-14 | Improper link resolution before file access ('link following') in Window PC Manager allows an authorized attacker to elevate privileges locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-50438](https://nvd.nist.gov/vuln/detail/CVE-2026-50438) | 2026-07-14 | Improper link resolution before file access ('link following') in Microsoft PC Manager allows an authorized attacker to elevate privileges locally. | 8.8 (v3.1, HIGH) |

## Threat intelligence and security research

No PC Manager-specific malware or security research story in the reviewed six-month window was verified. Historic elevation advisories are discussed above, with publication dates kept separate from their later modifications.

## Sources

- [Microsoft Store PC Manager](https://apps.microsoft.com/detail/9pm860492szd) (First party; exact product identity)
- [Microsoft PC Manager privacy terms](https://learn.microsoft.com/en-us/windows/privacy/copilot-supplemental-terms) (First party; capabilities and data handling)
- [AnalysePC MSPCManager.exe observations](https://analysepc.malekal.com/en/executables/mspcmanager-exe/) (Third party; process and path)
- [File.net service process review](https://www.file.net/process/mspcmanagerservice.exe.html) (Third party; service, path, signing observation)
- [NVD PC Manager CPE](https://nvd.nist.gov/products/cpe/detail/1688207) (Third party; exact product family)
