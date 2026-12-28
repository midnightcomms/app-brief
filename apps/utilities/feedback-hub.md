---
title: Feedback Hub
slug: feedback-hub
category: utilities
summary: Microsoft Windows application for submitting product feedback, diagnostics, and issue reports.
vendor: Microsoft Corporation
website: https://learn.microsoft.com/en-us/windows-insider/feedback-hub/feedback-hub-app
chart_aliases:
- source_type: windows
  source_id: 9NBLGGH4R32N
  name: Feedback Hub
  identity_source: https://www.microsoft.com/en-us/p/feedback-hub/9nblggh4r32n
  corroboration_source: https://learn.microsoft.com/en-us/windows-insider/feedback-hub/feedback-hub-app
  scope_note: Exact Windows Feedback Hub Store package family Microsoft.WindowsFeedbackHub_8wekyb3d8bbwe; default
    inbox installation and Store acquisition share this family, so image telemetry does not prove user-initiated
    Store installation.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Windows desktop Feedback Hub package; often provisioned with Windows and also listed in Microsoft
    Store.
  source: https://learn.microsoft.com/en-us/windows-insider/feedback-hub/feedback-hub-app
  source_party: first-party
indicators:
  binaries:
  - value: PilotshubApp.exe
    role: Observed Feedback Hub application image in the exact Microsoft.WindowsFeedbackHub package family;
      require full package path
    source: https://learn.microsoft.com/en-us/answers/questions/3269421/uwp-apps-crashing
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.WindowsFeedbackHub_*__8wekyb3d8bbwe\PilotshubApp.exe
    role: Version- and architecture-tolerant image derived from exact user-reported Windows launch event and
      Store package family
    source: https://learn.microsoft.com/en-us/answers/questions/3269421/uwp-apps-crashing
    source_party: third-party
  - value: C:\Users\<user>\AppData\Local\Packages\Microsoft.WindowsFeedbackHub_8wekyb3d8bbwe\LocalState
    role: Per-user package data root where feedback captures may be staged; context only, not proof a report
      was submitted
    source: https://learn.microsoft.com/en-us/answers/questions/4322119/random-screenshots-appearing-in-hidden-folders-on
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# Feedback Hub

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Feedback+Hub). NVD search did not establish an exact CPE for the reviewed Feedback Hub product. Similar names and other editions are excluded.

## Application brief

[Microsoft’s Feedback Hub guide](https://learn.microsoft.com/en-us/windows-insider/feedback-hub/feedback-hub-app) describes an app for reporting Windows problems, voting on feedback, viewing diagnostic information, and following Insider quests. Feedback may include typed descriptions, reproduction steps, selected categories, screenshots, and diagnostic attachments. The application can open through Start, search, or Win+F and may be preinstalled by Windows, so package presence need not represent a new user download.

## Operating system support

This card covers **Windows desktop** for the exact Microsoft Store/inbox package family. Microsoft does not describe a matching native macOS or Linux Feedback Hub client under this identity.

## Endpoint footprint

The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NBLGGH4R32N?market=US&languages=en-US) identifies the package as `Microsoft.WindowsFeedbackHub_8wekyb3d8bbwe` with a Microsoft Corporation package publisher subject. A [product-specific Windows launch record](https://learn.microsoft.com/en-us/answers/questions/3269421/uwp-apps-crashing) includes `C:\Program Files\WindowsApps\Microsoft.WindowsFeedbackHub_1.1907.3152.0_x64__8wekyb3d8bbwe\PilotshubApp.exe`. The generated detector tolerates version and architecture changes while requiring this package family and image basename. The launch record is historical, so confirm the currently installed image and package version. A [separate Windows support report](https://learn.microsoft.com/en-us/answers/questions/4322119/random-screenshots-appearing-in-hidden-folders-on) describes captures in this package’s per-user `LocalState`; that is a context path, not a reliable standalone installation indicator.

## Network telemetry

Submission sends feedback and optional diagnostic material to Microsoft services. The reviewed product documents no stable application-only hostname that proves local installation, and Windows diagnostic traffic shares broader Microsoft infrastructure. Correlate a report submission with user action, Feedback Hub image path, network flow, and data-handling approvals; do not promote a generic Microsoft domain to a presence rule.

## Signing certificates

The [catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NBLGGH4R32N?market=US&languages=en-US) lists package publisher name `CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US`. This is package-level metadata; no leaf signature fingerprint, issuer, serial, or expiry for the observed `PilotshubApp.exe` image was independently verified. Validate the installed image signature if that detail is needed for assurance.

## Company and iconography

[Microsoft’s company facts](https://news.microsoft.com/facts-about-microsoft/) identify the company’s 1975 founding in the United States. The [Store listing](https://www.microsoft.com/en-us/p/feedback-hub/9nblggh4r32n) uses Microsoft’s Feedback Hub speech/feedback iconography. Visual branding is a user-interface cue, not a trustworthy process or publisher selector.

## Analyst notes

Feedback Hub can be present on a managed device as an inbox Windows component. Its execution is a presence lead, while an actual submitted report is a separate event. Review report contents for secrets or internal screenshots before sharing, and distinguish routine diagnostic material from unauthorized disclosure.

## TPRM intake considerations

**Potential risk.** Feedback descriptions, screenshots, logs, and automatically included device information can disclose sensitive operational details to Microsoft. Windows Insider sign-in and report-sharing choices may change what is sent. An open network connection alone cannot show whether a report was submitted.

**Questions and evidence to request.** Is Feedback Hub enabled or restricted by endpoint policy? Who may submit reports, attach diagnostics, and sign in? What data classification, redaction, retention, residency, and support terms apply? Ask for a sample submission workflow, privacy notice, package ownership, audit evidence, deletion path, and incident contact. Separate inbox presence from a user request for a new vendor product.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:16:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No scoped six-month malware or security research story was established for this exact Feedback Hub package during this review. Reports about broader Windows telemetry are background context, not a finding about this executable.

## Sources

- [Exact Microsoft Store listing](https://www.microsoft.com/en-us/p/feedback-hub/9nblggh4r32n) (Store platform; ranked product identity and icon; reviewed 2026-12-28T16:14:02Z)
- [Exact Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9NBLGGH4R32N?market=US&languages=en-US) (Store platform; package family and publisher subject; reviewed 2026-12-28T16:14:02Z)
- [Microsoft Feedback Hub guide](https://learn.microsoft.com/en-us/windows-insider/feedback-hub/feedback-hub-app) (First party; functionality, Windows availability, sign-in and report workflow; reviewed 2026-12-28T16:14:02Z)
- [Feedback Hub process and package launch observation](https://learn.microsoft.com/en-us/answers/questions/3269421/uwp-apps-crashing) (Third-party user report hosted by Microsoft; exact process image path; reviewed 2026-12-28T16:14:02Z)
- [Feedback Hub local capture observation](https://learn.microsoft.com/en-us/answers/questions/4322119/random-screenshots-appearing-in-hidden-folders-on) (Third-party user report; per-user package data caveat; reviewed 2026-12-28T16:14:02Z)
- [Microsoft company facts](https://news.microsoft.com/facts-about-microsoft/) (First party; founding and country; reviewed 2026-12-28T16:14:02Z)
