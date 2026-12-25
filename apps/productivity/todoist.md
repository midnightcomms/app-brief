---
title: Todoist
slug: todoist
category: productivity
summary: Cross-platform task and project manager with shared workspaces, reminders, calendar views, and cloud synchronization.
vendor: Todoist Inc.
website: https://www.todoist.com/
updated: '2026-12-25'
updated_utc: '2026-12-25T16:46:39Z'
chart_aliases:
- source_type: macos
  source_id: '585829637'
  name: 'Todoist: To-Do List & Calendar'
  identity_source: https://apps.apple.com/be/app/todoist-to-do-list-calendar/id585829637
  corroboration_source: https://foxdata.com/en/app-marketing-analytics/585829637/as/SE/todoist-to-do-och-planering/
  scope_note: The exact Mac App Store item and bundle com.todoist.mac.Todoist identify the same product as the observed Todoist process and full Mac image; the process observation does not include a Store receipt.
- source_type: macos
  source_id: '585829637'
  name: 'Todoist: To-do-list, Kalender'
  identity_source: https://apps.apple.com/at/app/todoist-to-do-list-kalender/id585829637
  corroboration_source: https://foxdata.com/en/app-marketing-analytics/585829637/as/SE/todoist-to-do-och-planering/
  scope_note: Localized Austrian Store title for the same exact item ID and bundle. The observed process path lacks a Store receipt, so confirm the installed distribution before exact channel attribution.
supported_os:
- name: macOS
  scope: Exact Mac App Store item 585829637 and bundle com.todoist.mac.Todoist; main image observed on a Mac in October 2026, but its installation channel was not recorded.
  source: https://apps.apple.com/us/app/todoist-to-do-list-calendar/id585829637
  source_party: third-party
- name: Windows
  scope: Vendor links Microsoft Store item 9MWF2DWS5Z9N for its Windows MSIX edition; no package-specific executable image has been verified, so the Windows chart remains in progress.
  source: https://www.todoist.com/help/todoist/troubleshooting/install-todoist-for-windows-as-an-msix-app-VHhgnNqiV
  source_party: first-party
- name: Linux
  scope: Vendor desktop download exists; its package image is outside this Mac Store research scope.
  source: https://www.todoist.com/downloads/mac
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Todoist
      role: Main image observed in an October 2026 Mac user report with matching bundle ID; require the full image path and Mac Store receipt.
      image_path_guard: /Applications/Todoist.app/Contents/MacOS/Todoist
      source: https://github.com/streetwriters/notesnook/issues/10558
      source_party: third-party
    paths:
    - value: /Applications/Todoist.app/Contents/MacOS/Todoist
      role: Main image observed on macOS; channel is not stated in the source, so pair with item ID 585829637 or bundle identity.
      source: https://github.com/streetwriters/notesnook/issues/10558
      source_party: third-party
      detect: false
recent_research:
- title: Security incident in November 2026
  url: https://www.todoist.com/help/todoist/get-started/security-incident-in-november-2026-cG0EIACNU
  published_utc: '2026-11-30'
  source_party: first-party
  scope_note: Vendor account and cloud infrastructure incident, with a report updated 2026-12-21; no evidence that the Mac App Store binary was compromised.
---

# Todoist

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:doist:todoist:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Todoist). NVD has two versioned Doist Todoist application names. The family identifies the product, but the old versioned entries do not establish the current Mac App Store build or cloud service as vulnerable.

## Application brief

[Todoist](https://apps.apple.com/us/app/todoist-to-do-list-calendar/id585829637) organizes personal and team tasks with projects, due dates, recurring reminders, comments, file attachments, and calendar or board views. The Mac application synchronizes account content with Todoist's cloud service and can invoke global Quick Add. The exact Mac chart identity is App Store item **585829637**; browser use and other platform packages are separate presence cases.

## Operating system support

The [Mac App Store](https://apps.apple.com/us/app/todoist-to-do-list-calendar/id585829637) marks this item Mac only. [Todoist's desktop download page](https://www.todoist.com/downloads/mac) also lists Windows and Linux releases. A [vendor MSIX guide](https://www.todoist.com/help/todoist/troubleshooting/install-todoist-for-windows-as-an-msix-app-VHhgnNqiV) links Windows Store identity **9MWF2DWS5Z9N**. This brief provides Mac endpoint evidence; the Windows Store and Linux packages still need executable review.

## Endpoint footprint

A [third-party Mac Store inventory](https://foxdata.com/en/app-marketing-analytics/585829637/as/SE/todoist-to-do-och-planering/) ties item **585829637** to bundle ID `com.todoist.mac.Todoist`. An [October 2026 Mac user report](https://github.com/streetwriters/notesnook/issues/10558) lists the `Todoist.app/Contents/MacOS/Todoist` image and macOS log entries for that same bundle ID. This establishes a product-specific main image, but the report does not record an App Store receipt; confirm that receipt, installed bundle ID, version, and code signature before treating a detection hit as the chart package. User-local application locations may differ from `/Applications`.

The [vendor Windows MSIX guide](https://www.todoist.com/help/todoist/troubleshooting/install-todoist-for-windows-as-an-msix-app-VHhgnNqiV) identifies the exact Store item, and [Microsoft package metadata](https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9MWF2DWS5Z9N?market=US&locale=en-US&deviceFamily=Windows.Desktop) identifies family `88449BC3.TodoistPlannerCalendarMSIX_71ef4824z52ta`. A Store-specific executable name was not established. Older direct-installer `Todoist.exe` observations are not transferred to this MSIX package.

## Network telemetry

Todoist synchronizes tasks, comments, and files with its account service. Its [security policy](https://www.todoist.com/security) describes TLS for transmitted data; endpoint attribution should pair process identity with observed destinations and activity, not treat a visit to `todoist.com` as installation. Third-party integrations and browser extensions can contact the same service. No fixed, app-exclusive domain or IP set was verified for a presence selector.

## Signing certificates

Apple lists **Todoist Inc.** as developer for item 585829637, while the third-party inventory ties that item to the Mac bundle ID. Neither source exposes a current installed leaf signing certificate, serial, or fingerprint. Capture a known-good App Store receipt and `codesign` output before adding signer detection.

## Company and iconography

[Todoist's Trust Center](https://trustcenter.todoist.net/faq?s=8xrohdtrltu7ddzfx92eu) says the business dates to **2007**, is registered in **Delaware, United States**, has about 100 employees, and operates without physical offices. Its [company history](https://handbook.todoist.net/s/a772e0a3-2196-4568-b08d-c5b939653b7c/doc/our-history-5X74kRZbMT) attributes the original product to Amir Salihefendić. The red checkmark icon shown in the [Mac App Store](https://apps.apple.com/us/app/todoist-to-do-list-calendar/id585829637) is useful for analyst orientation but is not a package identity control.

## Analyst notes

Task text, attachments, comments, and links may contain business-sensitive information. Correlate the image with bundle identity, receipt, signature, user session, version, and sync activity. A running process shows client presence, not that any particular team workspace or document was accessed.

## TPRM intake considerations

**Potential risk.** Cloud synchronization and sharing can move internal work plans, attachments, credentials accidentally stored in tasks, and customer data outside the tenant. The [vendor's November 2026 incident report](https://www.todoist.com/help/todoist/get-started/security-incident-in-november-2026-cG0EIACNU) describes unauthorized access to production systems and some customer information after a stolen development credential was used; it does not claim the Mac binary was compromised.

**Questions and evidence to request.** Confirm data residency, account ownership, SSO and MFA, sharing controls, retention and export, subprocessors, SOC 2 evidence, API token controls, incident notifications, mobile and desktop update channels, and offboarding. For the 2026 incident, request tenant-specific impact and remediation evidence, including token rotation and review of sensitive task content where applicable.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-25 through 2026-12-25 UTC and associated with the mapped CPE family; checked 2026-12-25T16:29:28Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

- [Security incident in November 2026](https://www.todoist.com/help/todoist/get-started/security-incident-in-november-2026-cG0EIACNU) — vendor incident report, updated 21 December 2026. It describes account and cloud access, affected data, response, and customer actions; it does not establish malicious or vulnerable Mac binaries.
- [Todoist confirms data breach — says 6% of customers' details were stolen](https://www.techradar.com/pro/security/todoist-confirms-data-breach-says-6-percent-of-customers-details-were-stolen-including-email-ids-and-account-info) — third-party coverage, 26 November 2026. Use the vendor report for current affected-account scope.

## Sources

- [Mac App Store item 585829637](https://apps.apple.com/us/app/todoist-to-do-list-calendar/id585829637) (Third-party platform; exact Mac identity, features, publisher, icon; GET reviewed 2026-12-25 UTC)
- [Mac Store bundle inventory](https://foxdata.com/en/app-marketing-analytics/585829637/as/SE/todoist-to-do-och-planering/) (Third party; item ID and `com.todoist.mac.Todoist` bundle association, historical version; GET reviewed 2026-12-25 UTC)
- [Mac user process and bundle observation](https://github.com/streetwriters/notesnook/issues/10558) (Third-party observation; main executable and bundle ID in October 2026; GET reviewed 2026-12-25 UTC)
- [Todoist desktop download page](https://www.todoist.com/downloads/mac) (First party; supported desktop OS; GET reviewed 2026-12-25 UTC)
- [Todoist Windows MSIX install guide](https://www.todoist.com/help/todoist/troubleshooting/install-todoist-for-windows-as-an-msix-app-VHhgnNqiV) (First party; exact Windows Store product link; GET reviewed 2026-12-25 UTC)
- [Microsoft Store product metadata](https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9MWF2DWS5Z9N?market=US&locale=en-US&deviceFamily=Windows.Desktop) (Third party platform; exact Windows package family; GET reviewed 2026-12-25 UTC)
- [Todoist security policy](https://www.todoist.com/security) (First party; transmitted and stored data controls; GET reviewed 2026-12-25 UTC)
- [Todoist Trust Center](https://trustcenter.todoist.net/faq?s=8xrohdtrltu7ddzfx92eu) (First party; company facts, compliance and cloud location; GET reviewed 2026-12-25 UTC)
- [Vendor November 2026 incident report](https://www.todoist.com/help/todoist/get-started/security-incident-in-november-2026-cG0EIACNU) (First party; incident and response, last updated 2026-12-21; GET reviewed 2026-12-25 UTC)
