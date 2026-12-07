---
title: Microsoft OneNote
slug: microsoft-onenote
category: productivity
summary: Mac note-taking client for notebooks synchronized through Microsoft 365 or personal Microsoft accounts.
vendor: Microsoft
website: https://www.microsoft.com/en-us/microsoft-365/onenote/digital-note-taking-app
updated: '2026-12-07'
updated_utc: '2026-12-07T03:02:20Z'
supported_os:
- name: macOS
  scope: Mac App Store app ID 784801555; Office CDN deployment has the same bundle ID but a different acquisition and update channel.
  source: https://learn.microsoft.com/en-us/microsoft-365-apps/mac/deploy-mac-app-store
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Microsoft OneNote
      role: Main macOS note-taking client process
      source: https://github.com/SafeExamBrowser/seb-mac/issues/615
      source_party: third-party
    paths:
    - value: /Applications/Microsoft OneNote.app/Contents/MacOS/Microsoft OneNote
      role: Observed macOS executable; inspect _MASReceipt to identify an App Store acquisition
      source: https://github.com/SafeExamBrowser/seb-mac/issues/615
      source_party: third-party
recent_research: []
---

# Microsoft OneNote

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20OneNote%20macOS). NVD has version-specific macOS OneNote CPEs for older builds, including 16.83. No current wildcard CPE was verified for this Mac App Store package. iOS, Android, Windows, and Microsoft Office suite CVEs are not transferred.

## Application brief

[OneNote](https://www.microsoft.com/en-us/microsoft-365/onenote/digital-note-taking-app) is a digital notebook for typed and handwritten notes, images, attachments, search, and sharing. The macOS client opens local application state and synchronizes notebooks associated with a Microsoft account or Microsoft 365 organization; the storage and collaboration boundary depends on the account and notebook location. [Microsoft's deployment guidance](https://learn.microsoft.com/en-us/microsoft-365-apps/mac/deploy-mac-app-store) confirms a Mac App Store channel for OneNote, with app ID **784801555**. A Microsoft 365 suite or CDN-installed OneNote may expose the same bundle and process, so the executable alone cannot prove the acquisition channel.

## Endpoint footprint

A [2026 macOS application log](https://github.com/SafeExamBrowser/seb-mac/issues/615) records process `Microsoft OneNote`, bundle ID `com.microsoft.onenote.mac`, and executable `/Applications/Microsoft OneNote.app/Contents/MacOS/Microsoft OneNote`. [Cisco Talos' direct binary inspection](https://talosintelligence.com/vulnerability_reports/TALOS-2024-1975) independently observes the same executable and bundle in an older build. Microsoft says the presence of `Contents/_MASReceipt` distinguishes the Mac App Store distribution from the CDN channel; verify that receipt, installed version, bundle signature, and account context before assigning this Store chart identity. The listed path is a default observation, not a guarantee if the app bundle has been moved.

## Operating system support

This card profiles the **macOS** OneNote app. OneNote has Windows, web, and mobile experiences, but their package identities and telemetry differ. Mac App Store and Microsoft CDN distributions share functionality and bundle ID according to Microsoft; deployment and update control still differ.

## Network telemetry

Notebook sync and authentication use Microsoft 365 or consumer Microsoft services, but no OneNote-process-specific fixed hostname was verified for this profile. Avoid treating a broad Microsoft domain as an application-presence indicator. Correlate `Microsoft OneNote` network activity with tenant sign-in, the notebook's SharePoint/OneDrive location, proxy records, and account/MDM logs. An installed app can be present without a current sync session.

## Signing certificates

[Talos' 2024 `codesign` output](https://talosintelligence.com/vulnerability_reports/TALOS-2024-1975) records Microsoft Team ID **UBF8T346G9** for a OneNote macOS build. This is a historic binary observation, not a current leaf certificate fingerprint. Verify the app and helper signatures locally and match the Team ID and bundle ID before trust policy use.

## Company and iconography

[Microsoft's company history](https://news.microsoft.com/2015/04/06/microsoft-founded/) dates founding to **1975** in the **United States**. The [OneNote product page](https://www.microsoft.com/en-us/microsoft-365/onenote/digital-note-taking-app) and [Mac App Store listing](https://apps.apple.com/us/app/microsoft-onenote/id784801555) are references for current purple notebook iconography and interface. For intake, distinguish consumer Microsoft accounts from the organization's Microsoft 365 tenant and its existing data-processing agreement.

## Analyst notes

Use the process/path as a presence lead. Confirm bundle `com.microsoft.onenote.mac`, Team ID, `_MASReceipt`, version, tenant, notebook storage, and device policy. Historic library-injection research on version 16.83 does not establish a current vulnerability; Microsoft reported a fix in 16.86.

## TPRM intake considerations

**Potential risk.** Notebooks can hold credentials, customer notes, attachments, meeting notes, and personal data. Sharing links, cross-tenant invitations, local caches, or consumer accounts can move content beyond corporate retention and discovery controls.

**Questions and evidence to request.**

- Identify notebook owners, tenant and storage locations, external sharing policy, guest access, sensitivity labeling, DLP, retention, and eDiscovery requirements.
- Confirm MDM deployment channel, minimum client version, signing checks, patch schedule, and how Mac App Store updates are enforced.
- Map authentication, MFA/conditional access, device compliance, audit logs, access revocation, and incident reporting through the governing Microsoft 365 agreement.
- Test account removal and device offboarding, including cached notebooks, attachments, offline copies, and shared links.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T02:49:19Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No macOS OneNote-specific security report published in the reviewed six-month window was established. The [Talos library-injection report](https://talosintelligence.com/vulnerability_reports/TALOS-2024-1975) is older and is included only as endpoint/signing history, not as a current-window finding.

## Sources

- [Microsoft OneNote product](https://www.microsoft.com/en-us/microsoft-365/onenote/digital-note-taking-app) (First party)
- [Microsoft Mac App Store deployment and receipt guidance](https://learn.microsoft.com/en-us/microsoft-365-apps/mac/deploy-mac-app-store) (First party)
- [Mac App Store OneNote identity](https://apps.apple.com/us/app/microsoft-onenote/id784801555) (Third party; Store metadata)
- [2026 macOS process/path/bundle log](https://github.com/SafeExamBrowser/seb-mac/issues/615) (Third party)
- [Talos codesign and historic vulnerability analysis](https://talosintelligence.com/vulnerability_reports/TALOS-2024-1975) (Third party)
