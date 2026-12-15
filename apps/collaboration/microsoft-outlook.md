---
title: Microsoft Outlook
slug: microsoft-outlook
category: collaboration
summary: Microsoft email, calendar, contacts, and accounts across the new Windows Store app and Mac App
  Store client.
vendor: Microsoft
website: https://www.microsoft.com/microsoft-365/outlook/email-and-calendar-software-microsoft-outlook
updated: '2026-12-15'
updated_utc: '2026-12-15T20:19:36Z'
supported_os:
- name: Windows
  scope: New Outlook Microsoft Store ID 9NRX63209R7B, package Microsoft.OutlookForWindows_8wekyb3d8bbwe;
    classic Win32 Outlook is distinct.
  source: https://learn.microsoft.com/en-us/microsoft-365-apps/outlook/get-started/deployment-new-outlook
  source_party: first-party
- name: macOS
  scope: This card covers Mac App Store ID 985367838; the current release notes specify macOS support
    by Office build.
  source: https://apps.apple.com/us/app/microsoft-outlook/id985367838
  source_party: third-party
indicators:
  binaries:
  - value: olk.exe
    role: New Outlook Windows Store main executable, distinct from classic outlook.exe
    source: https://support.microsoft.com/en-us/office/lifecycle/command-line-switches-for-microsoft-office-products
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.OutlookForWindows_
    role: Versioned new Outlook Store package root; confirm 8wekyb3d8bbwe family suffix
    source: https://support.microsoft.com/en-us/office/lifecycle/command-line-switches-for-microsoft-office-products
    source_party: first-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: Microsoft Outlook
      role: Main Mac application process in a version 16.84 crash report
      source: https://learn.microsoft.com/en-us/answers/questions/4635662/microsoft-outlook-for-mac-version-16-84-fails-to-o
      source_party: third-party
    paths:
    - value: /Applications/Microsoft Outlook.app/Contents/MacOS/Microsoft Outlook
      role: Main Mac executable path in a version 16.84 crash report
      source: https://learn.microsoft.com/en-us/answers/questions/4635662/microsoft-outlook-for-mac-version-16-84-fails-to-o
      source_party: third-party
recent_research:
- title: Release notes for Office for Mac
  url: https://learn.microsoft.com/en-us/officeupdates/release-notes-office-for-mac
  published_utc: '2026-10-14'
  scope_note: The October 2026 Microsoft release notes list CVE-2026-70291 under Outlook; verify affected
    Office for Mac build before attributing a particular endpoint.
chart_aliases:
- source_type: windows
  source_id: 9NRX63209R7B
  name: Outlook for Windows
  identity_source: https://www.microsoft.com/en-us/p/outlook-for-windows/9nrx63209r7b
  corroboration_source: https://www.microsoft.com/microsoft-365/outlook/email-and-calendar-software-microsoft-outlook
  scope_note: The chart listing uses Outlook for Windows; this brief uses Microsoft Outlook for the same
    exact Store product ID. Endpoint indicators below are scoped to this package.
---

# Microsoft Outlook

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Outlook+Mac). No standalone CPE was verified for both the Mac App Store item and the new Windows Store Microsoft.OutlookForWindows package; Office suite and classic Outlook CPEs require affected-build evidence before assignment. Additional NVD-analyzed macOS Microsoft 365 product configurations identify Office Outlook, but do not establish exposure in the new Outlook Windows Store package. The 2026-12-08 Office Outlook records lack affected-product configurations and are omitted pending edition review.

## Application brief

[Microsoft Outlook](https://www.microsoft.com/microsoft-365/outlook/email-and-calendar-software-microsoft-outlook) combines email, calendaring, contacts, search, attachments, and multiple account types. This single card covers **new Outlook for Windows**, Microsoft Store ID `9NRX63209R7B` and package `Microsoft.OutlookForWindows_8wekyb3d8bbwe`, and **Outlook for Mac**, Mac App Store ID `985367838` and bundle `com.microsoft.Outlook`. [Microsoft's deployment guide](https://learn.microsoft.com/en-us/microsoft-365-apps/outlook/get-started/deployment-new-outlook) ties the Store ID to the Windows package. Classic Windows `outlook.exe`, browser Outlook, and mobile clients have different installation footprints. Both native clients can hold local caches and attachments and sync account data to configured providers.

## Endpoint footprint

**Windows.** [Microsoft's command-line documentation](https://support.microsoft.com/en-us/office/lifecycle/command-line-switches-for-microsoft-office-products) identifies new Outlook's `olk.exe` at `C:\Program Files\WindowsApps\Microsoft.OutlookForWindows_<Version>_<Architecture>_8wekyb3d8bbwe\olk.exe`. The package prefix and family suffix distinguish it from classic `outlook.exe`. [Microsoft's deployment guide](https://learn.microsoft.com/en-us/microsoft-365-apps/outlook/get-started/deployment-new-outlook) ties that family to Store ID `9NRX63209R7B`. An installed package supports presence; a guarded process event supports launch.

**macOS.** A [Microsoft Q&A crash report](https://learn.microsoft.com/en-us/answers/questions/4635662/microsoft-outlook-for-mac-version-16-84-fails-to-o) (third-party user content, version 16.84) identifies process `Microsoft Outlook`, bundle `com.microsoft.Outlook`, Mac App Store item `985367838`, and `/Applications/Microsoft Outlook.app/Contents/MacOS/Microsoft Outlook`. Confirm receipt, bundle ID, path, version, and signer on the endpoint.

## Operating system support

[Microsoft's Windows deployment guide](https://learn.microsoft.com/en-us/microsoft-365-apps/outlook/get-started/deployment-new-outlook) supports Windows 10 build 19041 or later and Windows 11 for new Outlook, subject to its prerequisites. The [Mac App Store listing](https://apps.apple.com/us/app/microsoft-outlook/id985367838) establishes Mac client identity; [Office for Mac release notes](https://learn.microsoft.com/en-us/officeupdates/release-notes-office-for-mac) govern supported macOS builds. The two packages are distinct even when they connect to the same mailbox. Linux browser access is not a native Linux Outlook executable.

## Network telemetry

Account traffic depends on the configured provider: Microsoft 365 and Outlook.com differ from third-party accounts. The reviewed sources do not establish a stable, Outlook-only destination set. Pivot from the guarded Windows `olk.exe` or Mac `Microsoft Outlook` process to destination, authentication, mailbox, and attachment telemetry; do not classify all Microsoft 365 traffic as Outlook activity.

## Signing certificates

Microsoft Corporation is the Windows Store publisher and Mac App Store developer. No leaf certificate fingerprint for Windows `olk.exe` was verified. [Cisco Talos's `codesign` inspection](https://talos.talosintelligence.com/vulnerability_reports/TALOS-2024-1972) (third party, 2024) reports Team ID `UBF8T346G9` for Mac bundle `com.microsoft.Outlook`; this is product-specific signer identity, not a current certificate fingerprint. Verify the installed Windows Authenticode chain and Mac designated requirement before a signer allowlist.

## Company and iconography

[Microsoft's company facts](https://news.microsoft.com/facts-about-microsoft/) (First party) place its founding in 1975 in the United States. The Outlook icon is Microsoft's blue envelope and “O” mark; use Microsoft brand assets for authoritative iconography. A business intake should distinguish Microsoft's service agreement from a separately configured mail provider's agreement.

## Analyst notes

A guarded Windows `olk.exe` or Mac Outlook process supports a client presence hypothesis; account and mailbox use require identity and service logs. Confirm Store or App Store identity, package or bundle ID, path, signer, version, and managed account state. Review local caches and exported mail or attachments on managed storage.

## TPRM intake considerations

**Potential risk.** Mail and calendar content may include regulated data, attachments, contacts, meeting details, and credentials. Multiple account support can mix personal and business mail. CVE-2026-70291 requires affected-build verification for Office for Mac; it is not assigned to new Windows Outlook without matching evidence.

**Questions and evidence to request.** Document the tenant, account types and data regions; confirm encryption, retention, eDiscovery, DLP, external sharing, and conditional access; inventory delegated access and add-ins; verify patch cadence and the app version; and define incident notification, log access, and offboarding for cached mail and tokens.

## CVEs published in the past six months

**Verified NVD product mentions: at least 8.** These CVEs were published from 2026-06-15 through 2026-12-15 UTC and mention this product explicitly; checked 2026-12-15T20:18:06Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-110068](https://nvd.nist.gov/vuln/detail/CVE-2026-110068) | 2026-11-10 | Use after free in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-108448](https://nvd.nist.gov/vuln/detail/CVE-2026-108448) | 2026-10-15 | Heap-based buffer overflow in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-88156](https://nvd.nist.gov/vuln/detail/CVE-2026-88156) | 2026-10-13 | Stack-based buffer overflow in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. | 9.8 (v3.1, CRITICAL) |
| [CVE-2026-70291](https://nvd.nist.gov/vuln/detail/CVE-2026-70291) | 2026-10-13 | A heap-based buffer overflow in Microsoft Office Outlook can permit remote code execution; NVD lists Microsoft Office 365 for Mac before 16.114.26101123 among affected products. | 9.8 (v3.1, CRITICAL) |
| [CVE-2026-70281](https://nvd.nist.gov/vuln/detail/CVE-2026-70281) | 2026-10-13 | Out-of-bounds read in Microsoft Office Outlook allows an unauthorized attacker to disclose information over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-78525](https://nvd.nist.gov/vuln/detail/CVE-2026-78525) | 2026-09-08 | Use after free in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-78520](https://nvd.nist.gov/vuln/detail/CVE-2026-78520) | 2026-09-08 | Out-of-bounds read in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-78509](https://nvd.nist.gov/vuln/detail/CVE-2026-78509) | 2026-09-08 | Heap-based buffer overflow in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. | 9.8 (v3.1, CRITICAL) |

## Threat intelligence and security research

- [Release notes for Office for Mac](https://learn.microsoft.com/en-us/officeupdates/release-notes-office-for-mac) — October 2026 Microsoft security update. The Outlook section lists CVE-2026-70291; the NVD record names affected Office for Mac versions. This is a product vulnerability, not evidence of compromise on a particular Mac.

## Sources

- [Mac App Store product listing](https://apps.apple.com/us/app/microsoft-outlook/id985367838) (Third party)
- [Version 16.84 crash report with process, path, bundle, and item ID](https://learn.microsoft.com/en-us/answers/questions/4635662/microsoft-outlook-for-mac-version-16-84-fails-to-o) (Third party user content)
- [Cisco Talos Outlook signing inspection](https://talos.talosintelligence.com/vulnerability_reports/TALOS-2024-1972) (Third party)
- [Office for Mac release notes](https://learn.microsoft.com/en-us/officeupdates/release-notes-office-for-mac) (First party)
- [Microsoft company facts](https://news.microsoft.com/facts-about-microsoft/) (First party)
- [NVD CVE-2026-70291](https://nvd.nist.gov/vuln/detail/CVE-2026-70291) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Outlook+Mac) (Third party)
- [New Outlook Windows deployment and Store package identity](https://learn.microsoft.com/en-us/microsoft-365-apps/outlook/get-started/deployment-new-outlook) (First party)
- [New Outlook `olk.exe` executable path](https://support.microsoft.com/en-us/office/lifecycle/command-line-switches-for-microsoft-office-products) (First party)
- [Windows Store listing](https://www.microsoft.com/en-us/p/outlook-for-windows/9nrx63209r7b) (Third party)
