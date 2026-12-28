---
title: LinkedIn
slug: linkedin
category: social
summary: Professional networking, recruiting, messaging, and content platform with a Windows Microsoft Store app.
vendor: LinkedIn Corporation
website: https://www.linkedin.com/
chart_aliases:
- source_type: windows
  source_id: 9WZDNCRFJ4Q7
  name: LinkedIn
  identity_source: https://www.microsoft.com/en-us/p/linkedin/9wzdncrfj4q7
  corroboration_source: https://h30434.www3.hp.com/t5/Notebook-Operating-System-and-Recovery/Windows-24H2-Update-Issues/m-p/9358233/highlight/true
  scope_note: Microsoft's live Windows.Desktop catalog maps this Store ID to 7EE7776C.LinkedInforWindows_w1wdnht996qgy; a user-supplied DCOM event shows LinkedIn.exe under that exact package family. A website visit or browser-installed shortcut is a different scope.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store product 9WZDNCRFJ4Q7 and package family 7EE7776C.LinkedInforWindows_w1wdnht996qgy; this is the reviewed desktop identity.
  source: https://apps.microsoft.com/detail/9wzdncrfj4q7
  source_party: first-party
indicators:
  binaries:
  - value: LinkedIn.exe
    role: Windows Store package process named in a user-supplied DCOM launch event; pair with package path.
    source: https://h30434.www3.hp.com/t5/Notebook-Operating-System-and-Recovery/Windows-24H2-Update-Issues/m-p/9358233/highlight/true
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\7EE7776C.LinkedInforWindows_
    role: Version-independent prefix of the exact LinkedIn Store package in the observed launch event.
    source: https://h30434.www3.hp.com/t5/Notebook-Operating-System-and-Recovery/Windows-24H2-Update-Issues/m-p/9358233/highlight/true
    source_party: third-party
  domains: []
  certificates: []
recent_research:
- title: Mirage Kitten targeting aviation and FinTech sectors across the Middle East and Africa with a new malware set
  url: https://securelist.com/mirage-kitten-new-backdoors-noderabbit-pollcat/121244/
  published_utc: '2026-09-01'
  scope_note: Kaspersky reports malicious recruiter outreach on LinkedIn that delivered trojanized coding projects; this is platform-message abuse, not a compromise of the official Windows Store app.
---

# LinkedIn

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LinkedIn+Windows). NVD search did not establish an exact CPE for the reviewed LinkedIn product. Similar names and other editions are excluded.

## Application brief

[LinkedIn](https://www.linkedin.com/) provides professional profiles, networks, recruiting and job discovery, direct messages, company pages, and business content. The [Windows Store app](https://apps.microsoft.com/detail/9wzdncrfj4q7) exposes these account-backed functions on a desktop and can display notifications. The exact chart identity is Microsoft Store product `9WZDNCRFJ4Q7`, package `7EE7776C.LinkedInforWindows_w1wdnht996qgy`; the much broader LinkedIn website and browser shortcuts are different endpoint scopes.

## Operating system support

The reviewed native-install identity is a **Windows** Microsoft Store package. LinkedIn is also available through web browsers on Windows, macOS, and Linux and through mobile apps, but a browser session or mobile client does not prove installation of this package. No distinct native Mac or Linux LinkedIn package was established here.

## Endpoint footprint

Microsoft's live [Windows.Desktop catalog](https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9WZDNCRFJ4Q7?market=US&locale=en-US&deviceFamily=Windows.Desktop) maps Store ID `9WZDNCRFJ4Q7` to `7EE7776C.LinkedInforWindows_w1wdnht996qgy`. A [user-supplied Windows event log](https://h30434.www3.hp.com/t5/Notebook-Operating-System-and-Recovery/Windows-24H2-Update-Issues/m-p/9358233/highlight/true) shows a DCOM launch command for `C:\Program Files\WindowsApps\7EE7776C.LinkedInforWindows_3.0.42.0_x64__w1wdnht996qgy\LinkedIn\LinkedIn.exe`. An independent [installed-package inventory](https://www.trojaner-board.de/201406-windows-10-defender-laesst-nich-mehr-aktivieren-2.html) observes an older `7EE7776C.LinkedInforWindows` package. The catalog pairs `LinkedIn.exe` with the version-independent Store prefix. The DCOM event demonstrates an attempted background activation, not an interactive login or message read; confirm actual process execution, package version, signer, and user account locally.

## Network telemetry

LinkedIn web and app activity can both contact LinkedIn services, and browser access dominates many environments. No stable destination exclusive to this Windows package was verified. `linkedin.com` DNS or web traffic is evidence of possible service access, not package installation. Correlate a network event with `LinkedIn.exe` under the verified WindowsApps package, authenticated user context, proxy logs, and action timing.

## Signing certificates

The Store listing identifies LinkedIn Corporation as publisher, but no current leaf certificate subject, serial, thumbprint, or independently validated signer name for `LinkedIn.exe` was found. Inspect the installed MSIX publisher and executable signature before using signing as a detector. A package folder name is not cryptographic proof.

## Company and iconography

[LinkedIn's careers page](https://careers.linkedin.com/WhyLinkedIn) says the company began in Reid Hoffman's living room in **2002** and launched publicly in **2003**. A [LinkedIn corporate data sheet](https://legal.linkedin.com/documents/2023-LinkedIn-Corporation-Data-Sheet-Master-Copy.pdf) identifies LinkedIn Corporation as a Delaware entity incorporated in **2003**, giving the **United States** as country of origin; it also identifies Microsoft as parent company. These dates distinguish company founding, legal incorporation, and product launch. The [Store listing](https://apps.microsoft.com/detail/9wzdncrfj4q7) is the reference for the app's current blue `in` icon; the same branding on a website tab is not an install signal.

## Analyst notes

The Windows Store app may create notification or background runtime events without a user opening a feed. Name-only `LinkedIn.exe` matches are weak; pair with the observed package root and verify signer and package identity. Threat research about malicious LinkedIn messages describes a communication channel, not malicious behavior by the official app.

## TPRM intake considerations

**Potential risk.** Personal professional accounts can expose employee profile, job, contact, and messaging data outside company controls. Recruiter impersonation, malicious links or files in messages, lead exports, and third-party integrations are relevant to enterprise usage. A desktop app adds local notifications and potential cached account data but does not replace platform-wide controls.

**Questions and evidence to request.** Define approved business use and account ownership, employee and administrator roles, MFA and SSO posture, message and file-handling policy, data export or scraping controls, integrations and API tokens, retention and deletion, incident response, advertising data use, and offboarding. Verify Store deployment and updates, local cache behavior, signature, and whether company pages or recruiting seats have separate contracts and audit logs.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:38:59Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Mirage Kitten targeting aviation and FinTech sectors across the Middle East and Africa with a new malware set](https://securelist.com/mirage-kitten-new-backdoors-noderabbit-pollcat/121244/) — **2026-09-01**, Kaspersky Securelist (third party). The report describes adversaries using LinkedIn recruiter personas and messages to send trojanized coding challenges that delivered NodeRabbit and PollCat malware. This is abuse of LinkedIn as an outreach channel; it does not report compromise of the official Windows package or make a LinkedIn process malicious.

## Sources

- [Microsoft Store LinkedIn product 9WZDNCRFJ4Q7 and iconography](https://apps.microsoft.com/detail/9wzdncrfj4q7) (First party)
- [Microsoft live Windows.Desktop catalog package-family mapping](https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9WZDNCRFJ4Q7?market=US&locale=en-US&deviceFamily=Windows.Desktop) (First party; reviewed 2026-12-28 UTC)
- [User-supplied Windows event with exact LinkedIn.exe package path](https://h30434.www3.hp.com/t5/Notebook-Operating-System-and-Recovery/Windows-24H2-Update-Issues/m-p/9358233/highlight/true) (Third party)
- [Independent older installed-package inventory](https://www.trojaner-board.de/201406-windows-10-defender-laesst-nich-mehr-aktivieren-2.html) (Third party)
- [LinkedIn founding and launch history](https://careers.linkedin.com/WhyLinkedIn) (First party)
- [LinkedIn corporate legal and country information](https://legal.linkedin.com/documents/2023-LinkedIn-Corporation-Data-Sheet-Master-Copy.pdf) (First party)
- [Kaspersky Mirage Kitten LinkedIn-message research](https://securelist.com/mirage-kitten-new-backdoors-noderabbit-pollcat/121244/) (Third party; platform-message scope)
- [NVD LinkedIn CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LinkedIn) (Third party; sibling-product exclusions)
- [NVD LinkedIn Windows CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LinkedIn%20Windows) (Third party)
