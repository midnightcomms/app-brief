---
title: Microsoft Outlook
slug: microsoft-outlook
category: collaboration
summary: Mac email, calendar, contact, and account client for Microsoft 365 and supported third-party mail
  services.
vendor: Microsoft
website: https://www.microsoft.com/microsoft-365/outlook/email-and-calendar-software-microsoft-outlook
updated: '2026-12-07'
updated_utc: '2026-12-07T01:03:00Z'
supported_os:
- name: macOS
  scope: This card covers Mac App Store ID 985367838; the current release notes specify macOS support by Office
    build.
  source: https://apps.apple.com/us/app/microsoft-outlook/id985367838
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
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
  scope_note: The October 2026 Microsoft release notes list CVE-2026-70291 under Outlook; verify affected Office
    for Mac build before attributing a particular endpoint.
---

# Microsoft Outlook

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Outlook+Mac). No standalone CPE for this Mac App Store item was verified; Office for Mac suite CPEs are broader than this application.

## Application brief

[Microsoft Outlook for Mac](https://apps.apple.com/us/app/microsoft-outlook/id985367838) combines email, calendaring, contacts, search, attachments, and multiple account types. Apple's listing names Microsoft Corporation as developer and describes Microsoft 365, Outlook.com, Gmail, Yahoo, iCloud, IMAP, and POP account support. This card covers Mac App Store ID `985367838`; Windows new Outlook, classic Win32 Outlook, web Outlook, and mobile clients have different footprints. The app can access local message caches and attachments and sync account data to Microsoft or configured third-party providers.

## Endpoint footprint

A [Microsoft Q&A crash report](https://learn.microsoft.com/en-us/answers/questions/4635662/microsoft-outlook-for-mac-version-16-84-fails-to-o) (Third party user content hosted by Microsoft, version 16.84) identifies process `Microsoft Outlook`, bundle `com.microsoft.Outlook`, Mac App Store item `985367838`, and `/Applications/Microsoft Outlook.app/Contents/MacOS/Microsoft Outlook`. These fields together tie the observation to this listing. A process name alone is insufficient if another application is renamed or the app is installed outside `/Applications`.

## Operating system support

The [Mac App Store listing](https://apps.apple.com/us/app/microsoft-outlook/id985367838) (Third party Store metadata) is Mac-only. [Microsoft's Office for Mac release notes](https://learn.microsoft.com/en-us/officeupdates/release-notes-office-for-mac) (First party) govern currently supported macOS versions and patch builds. This brief does not claim the Windows package shares this Mac bundle identity.

## Network telemetry

Account traffic depends on the configured provider: Microsoft 365 and Outlook.com are different from third-party IMAP/POP/SMTP accounts. The reviewed sources do not establish a stable, Outlook-only destination set. Pivot from the signed `Microsoft Outlook` process and bundle to destination, authentication, mailbox, and attachment telemetry; do not classify all Microsoft 365 traffic as Outlook activity.

## Signing certificates

Microsoft Corporation is the App Store developer. [Cisco Talos's `codesign` inspection](https://talos.talosintelligence.com/vulnerability_reports/TALOS-2024-1972) (Third party, 2024) reports Team ID `UBF8T346G9` for `com.microsoft.Outlook`; this is a product-specific signer identity but not a current certificate fingerprint for the exact App Store build. Check the installed app with `codesign -dv --verbose=4` and assess Team ID, designated requirement, notarization, and certificate chain before using a signer rule.

## Company and iconography

[Microsoft's company facts](https://news.microsoft.com/facts-about-microsoft/) (First party) place its founding in 1975 in the United States. The Outlook icon is Microsoft's blue envelope and “O” mark; use Microsoft brand assets for authoritative iconography. A business intake should distinguish Microsoft's service agreement from a separately configured mail provider's agreement.

## Analyst notes

A Mac Outlook process supports a presence hypothesis; account and mailbox use require identity and service logs. Confirm App Store item, bundle ID, path, signer, version, and managed account state. Review whether local cache and exported mail or attachments reside on managed storage.

## TPRM intake considerations

**Potential risk.** Mail and calendar content may include regulated data, attachments, contacts, meeting details, and credentials. Multiple account support can mix personal and business mail. CVE-2026-70291 requires affected-build verification and timely updates.

**Questions and evidence to request.** Document the tenant, account types and data regions; confirm encryption, retention, eDiscovery, DLP, external sharing, and conditional access; inventory delegated access and add-ins; verify patch cadence and the app version; and define incident notification, log access, and offboarding for cached mail and tokens.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-05 through 2026-12-05 UTC and mention this product explicitly; checked 2026-12-05T22:59:43Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-70291](https://nvd.nist.gov/vuln/detail/CVE-2026-70291) | 2026-10-13 | A heap-based buffer overflow in Microsoft Office Outlook can permit remote code execution; NVD lists Microsoft Office 365 for Mac before 16.114.26101123 among affected products. | 9.8 (v3.1, CRITICAL) |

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
