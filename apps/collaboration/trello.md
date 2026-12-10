---
title: Trello
slug: trello
category: collaboration
summary: Cloud-backed visual work management with boards, lists, cards, and a dedicated Mac desktop client.
vendor: Trello, Inc. (Atlassian)
website: https://trello.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: macOS
  scope: Mac App Store desktop client ID 1278508951; macOS 11 or later according to Atlassian support.
  source: https://apps.apple.com/us/app/trello/id1278508951
  source_party: first-party
- name: Windows
  scope: Separate Microsoft Store desktop client; its executable and package path are not established in this brief.
  source: https://support.atlassian.com/trello/docs/trello-desktop-apps/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Trello
      role: Mac desktop app executable named by Atlassian support staff in an official troubleshooting command
      source: https://community.atlassian.com/forums/discussion/2792953/is-anyone-else-unable-to-use-the-trello-desktop-app-since-last-update-on-mac-os
      source_party: first-party
    paths:
    - value: /Applications/Trello.app/Contents/MacOS/Trello
      role: Mac desktop executable path published by Atlassian support staff
      source: https://community.atlassian.com/forums/discussion/2792953/is-anyone-else-unable-to-use-the-trello-desktop-app-since-last-update-on-mac-os
      source_party: first-party
recent_research: []
---

# Trello

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trello). NVD search returned older iPhone OS Trello app CPEs and a different trello-octometric project, but no CPE for Mac App Store desktop client 1278508951. Recent Trello keyword CVEs concern other products' importers or integrations and do not establish an affected Mac desktop build.

## Application brief

[Trello](https://trello.com/about) is a visual work-management service where teams organize work into boards, lists, and cards, assign members, add comments and attachments, set dates, and connect other services. The Mac desktop app presents the cloud service in a dedicated window with native notifications, global shortcuts, multiple windows, and a menu-bar presence. [Atlassian's desktop guide](https://support.atlassian.com/trello/docs/trello-desktop-apps/) says an active internet connection is required and offline synchronization is unsupported. A local process therefore establishes that the client ran, not that a particular board, attachment, or organization was accessed.

## Operating system support

- **macOS:** The [Mac App Store listing](https://apps.apple.com/us/app/trello/id1278508951) identifies product **1278508951**, developer **Trello, Inc.**, and macOS support. Atlassian's [desktop guide](https://support.atlassian.com/trello/docs/trello-desktop-apps/) states macOS 11 or later. This is the chart identity reviewed here.
- **Windows:** Atlassian also distributes a desktop client through the [Microsoft Store](https://support.atlassian.com/trello/docs/trello-desktop-apps/). A separate Windows package identity and process/path sample are needed before generating a Windows presence detector.
- **Linux:** Trello is available through a browser; Atlassian's desktop guide does not describe an official Linux desktop client. Browser access is not a Linux package presence claim.

## Endpoint footprint

In an [Atlassian Community support answer](https://community.atlassian.com/forums/discussion/2792953/is-anyone-else-unable-to-use-the-trello-desktop-app-since-last-update-on-mac-os), an Atlassian team member instructs Mac users to start `/Applications/Trello.app/Contents/MacOS/Trello` while troubleshooting a GPU-acceleration issue. The executable basename is `Trello`, and the full app-bundle path is a product-scoped Mac process/path lead. The sample is from 2024, so confirm the current installed bundle ID, actual process path, version, and signature before enforcement. A [separate crash discussion](https://community.atlassian.com/forums/discussion/1533702/trello-crashing-on-launch-after-high-sierra-update-on-imac-2017) independently observes the same path in an older version.

## Network telemetry

The desktop client needs Trello's online service, but the public `trello.com` domain can also be reached by any browser, mobile client, integration, or forwarded link. No stable hostname exclusive to the Mac app was verified. Correlate proxy or DNS events with the `Trello` process, signed bundle identity, authenticated account, and destination ownership. Do not treat visits to a Trello board as proof of an installed desktop client.

## Signing certificates

The Mac App Store lists **Trello, Inc.** as developer. That is a publisher identity, not a sampled code-signing certificate. No current leaf subject, Apple Team ID, serial, fingerprint, or notarization receipt was verified for the installed client. Inspect `codesign` metadata and the on-disk bundle before creating a signer-based hunt.

## Company and iconography

Trello's [own history](https://trello.com/about) dates its launch to **2011** at TechCrunch Disrupt and its incorporation as **Trello, Inc.** to **2014**. Trello originated at New York-based Fog Creek Software in the **United States**; [Atlassian announced its acquisition](https://www.atlassian.com/blog/company-news/atlassian-plus-trello-2) in 2017. The Mac Store still names Trello, Inc. as developer, while Atlassian owns the service. Its blue board/card icon and Trello wordmark are recognizable visual cues, but lookalike apps can copy them; verify the Store ID, bundle, and signature.

## Analyst notes

The full Mac executable path is the strongest reviewed desktop presence lead for chart product 1278508951. `Trello` alone is a common word and may collide with scripts or renamed binaries. The dedicated client is a wrapper around a live cloud workspace, so account and audit logs are needed to establish what information was viewed or changed. Treat browser Trello access and the separate Windows Store client as different telemetry scopes.

## TPRM intake considerations

**Potential risk.** Boards and cards can hold project plans, customer data, attachments, URLs, credentials copied into comments, and regulated information. Public sharing, workspace guest access, automation, and third-party Power-Ups may move data outside approved boundaries. The desktop client adds local notification content and cache to the cloud service's identity and retention concerns.

**Questions and evidence to request.** Identify the owning business unit and Atlassian organization, approved data classifications, SSO and MFA configuration, guest/public-board controls, retention and export needs, Power-Ups and API-token governance, regional data residency, DPA and subprocessors, audit-log availability, incident contacts, desktop deployment channel, and patch ownership. Validate how sensitive attachments and local cache are removed at offboarding.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:20:42Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No report published in the past six months was verified as describing exploitation or malware abuse of the Mac desktop executable. NVD's [CVE-2026-134277](https://nvd.nist.gov/vuln/detail/CVE-2026-134277), published 2026-11-21, concerns **Vikunja** logging Trello API tokens during integration errors; this is a third-party integration risk, not a Trello client defect. Review connected apps and revoke exposed tokens if Vikunja is used.

## Sources

- [Exact Mac App Store identity and developer](https://apps.apple.com/us/app/trello/id1278508951) (First party distribution listing)
- [Atlassian desktop-client platform and online-service guide](https://support.atlassian.com/trello/docs/trello-desktop-apps/) (First party)
- [Atlassian support staff's Mac executable path](https://community.atlassian.com/forums/discussion/2792953/is-anyone-else-unable-to-use-the-trello-desktop-app-since-last-update-on-mac-os) (First party; 2024 path)
- [Independent older Mac crash-path observation](https://community.atlassian.com/forums/discussion/1533702/trello-crashing-on-launch-after-high-sierra-update-on-imac-2017) (Third party user report)
- [Trello product and company history](https://trello.com/about) (First party)
- [Atlassian acquisition announcement](https://www.atlassian.com/blog/company-news/atlassian-plus-trello-2) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trello) (Third party; iOS and unrelated matches at review)
- [NVD CVE keyword search](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=Trello) (Third party; integration-scope matches)
