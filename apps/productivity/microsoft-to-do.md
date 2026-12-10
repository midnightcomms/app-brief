---
title: Microsoft To Do
slug: microsoft-to-do
category: productivity
summary: Microsoft task planner that syncs lists, reminders, attachments, and Outlook-linked tasks through Microsoft 365.
vendor: Microsoft Corporation
website: https://to-do.microsoft.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 1274495053, bundle com.microsoft.to-do-mac; distinct from iPhone/iPad listing 1212616790.
  source: https://apps.apple.com/gb/app/microsoft-to-do/id1274495053
  source_party: third-party
- name: Windows
  scope: Publisher also offers Windows desktop access; this brief does not attribute a Windows image from Mac evidence.
  source: https://support.microsoft.com/en-us/todo
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Microsoft To Do
      role: Exact App Store Mac client process in a crash report identifying App Item ID 1274495053
      source: https://learn.microsoft.com/en-us/answers/questions/5276170/unable-to-install-the-microsoft-to-do-app-on-macbo
      source_party: third-party
    paths:
    - value: /Applications/Microsoft To Do.app/Contents/MacOS/Microsoft To Do
      role: Exact Mac client executable path tied to App Item ID 1274495053
      source: https://learn.microsoft.com/en-us/answers/questions/5276170/unable-to-install-the-microsoft-to-do-app-on-macbo
      source_party: third-party
recent_research: []
---

# Microsoft To Do

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20To%20Do). Exact Mac App Store Microsoft To Do client CPE not established; Office 365 and third-party importer CVEs excluded.

## Application brief

[Microsoft To Do](https://to-do.microsoft.com/) is a task and reminder client with My Day planning, shared lists, recurring due dates, notes, file attachments, and Microsoft 365/Outlook task synchronization. The [Mac App Store item 1274495053](https://apps.apple.com/gb/app/microsoft-to-do/id1274495053) is a Mac-only listing published by Microsoft Corporation. The same product has a distinct [iPhone/iPad item 1212616790](https://apps.apple.com/us/app/microsoft-to-do/id1212616790), which must not be used to infer Mac package telemetry. The Apple listing says task lists are hosted on Microsoft 365 and may include attachments up to 25 MB.

## Endpoint footprint

A [Mac crash report on Microsoft Learn Q&A](https://learn.microsoft.com/en-us/answers/questions/5276170/unable-to-install-the-microsoft-to-do-app-on-macbo) gives process `Microsoft To Do`, executable `/Applications/Microsoft To Do.app/Contents/MacOS/Microsoft To Do`, bundle ID `com.microsoft.to-do-mac`, and **App Item ID 1274495053 in the same report**. This is direct historical evidence for the exact ranked store item, not an inference from the display name. The report is from version 2.114 in 2024, so verify current installed bundle ID, path, version, and Team ID. [Microsoft support](https://support.microsoft.com/en-us/todo/error-messages-in-microsoft-to-do) documents local account data under `~/Library/Group Containers/UBF8T346G9.com.microsoft.to-do-mac/AccountData/userdatabase.db`; this path is data context, not a binary selector.

## Network telemetry

The product syncs tasks and attachments through Microsoft 365, but no stable client-only destination was verified. Microsoft 365 network traffic is shared with many applications and cannot prove To Do installation. Correlate the Mac image and bundle ID with authenticated Microsoft 365 account activity, tenant logs, sync events, and approved task sharing.

## Signing certificates

The App Store listing identifies Microsoft as developer, and the crash report identifies the bundle, but neither provides a current Apple code-signing Team ID, Developer ID subject, or certificate fingerprint for the installed build. Verify `codesign` output from the deployed bundle before signer-based hunting or allowlisting. A publisher display name is not a certificate observation.

## Company and iconography

**Microsoft Corporation** was founded in **1975** in the **United States**, per [Microsoft's corporate history](https://news.microsoft.com/about/). The [App Store listing](https://apps.apple.com/gb/app/microsoft-to-do/id1274495053) displays the current multicolored checkmark icon; its brand image can aid a user interview but is not endpoint proof. The task service is part of Microsoft's broader 365 identity and data-processing environment.

## Analyst notes

A Mac process hit does not show what lists were synced or shared. Check installed App Store receipt, bundle ID, tenant account, attachments, local account database, and audit records. The 2024 crash report is historical path evidence, not proof the current binary has the same signer or version.

## TPRM intake considerations

**Potential risk.** Task titles, notes, reminders, links, shared lists, and attachments can contain sensitive employee or customer information. Data syncs to Microsoft 365 and can be shared with other users; local caches can remain on the Mac. Integration with Outlook may copy task context from email.

**Questions and evidence to request.** Confirm tenant and account ownership, permitted task data and attachments, sharing policy, identity/MFA controls, DPA and residency, retention, export and deletion, audit-log access, endpoint cache protection, mobile and desktop access, incident notice, and offboarding. Verify current Mac package receipt, bundle signature, and patch cadence.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:57:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific Mac client malware or security research story in the reviewed six-month window was verified. Microsoft 365 service incidents require separate scope review.

## Sources

- [Mac App Store item 1274495053](https://apps.apple.com/gb/app/microsoft-to-do/id1274495053) (Third party; exact Mac product and features)
- [Microsoft Learn Q&A crash report](https://learn.microsoft.com/en-us/answers/questions/5276170/unable-to-install-the-microsoft-to-do-app-on-macbo) (Third party user report; exact App Item ID, process, executable path, bundle ID)
- [Microsoft support on Mac local data](https://support.microsoft.com/en-us/todo/error-messages-in-microsoft-to-do) (First party; data container)
- [Microsoft company background](https://news.microsoft.com/about/) (First party; company origin)
