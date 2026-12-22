---
title: Instagram
slug: instagram
category: social
presence_mode: web
summary: Meta's photo, video, messaging, and creator platform, with browser access and a separate Windows Store shell.
vendor: Instagram
website: https://www.instagram.com/
updated: '2026-12-22'
updated_utc: '2026-12-22T19:52:13Z'
supported_os:
- name: Windows
  scope: Instagram browser access on Windows; the separately listed Microsoft Store package remains in-progress endpoint research.
  source: https://www.microsoft.com/en-us/p/instagram/9nblggh5l9xt
  source_party: third-party
- name: macOS
  scope: Instagram browser access on macOS; no native Mac client is claimed.
  source: https://www.itechguides.com/how-to-get-instagram-on-a-laptop-windows-and-mac-guide/
  source_party: third-party
- name: Linux
  scope: Instagram's web interface is accessible in a Linux browser, documented in Opera's desktop integration; current browser feature support may vary.
  source: https://press.opera.com/2020/04/22/opera-68-instagram/
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains:
  - value: www.instagram.com
    role: Official browser entry host; a visit is not evidence of the Windows Store package or authenticated use
    source: https://www.instagram.com/
    source_party: first-party
  certificates: []
recent_research:
- title: SYS010 Malware Targets Meta Business Accounts
  url: https://www.bitdefender.com/en-gb/blog/labs/sys010-reloaded-malvertising-campaign-targeting-meta-business-accounts
  published_utc: '2026-11-26'
  scope_note: Third-party research describes malware targeting Meta Business accounts and possible loss of linked Instagram accounts; it does not allege compromise of the official Instagram website or Windows Store package.
- title: Meta Takes Action on 3.7 Million Accounts, Pages and Content In Partnership With Singapore Police Force
  url: https://about.fb.com/news/2026/09/meta-spf-scam-efforts/
  published_utc: '2026-09-22'
  scope_note: Meta reports disruption of scams across Facebook and Instagram; this is platform abuse, not a vulnerability in the Instagram client.
---

# Instagram

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Instagram). No exact Instagram web-service CPE was verified; mobile clients and third-party integrations are outside this service brief.

## Application brief

[Instagram](https://www.instagram.com/) is Meta's account-based platform for sharing photos, short videos, stories, and direct messages. Meta's [product news](https://about.fb.com/news/2025/02/new-instagram-dm-features-stay-connected/) documents messaging features such as group chats and scheduled messages. Organizations may use professional accounts for marketing, customer contact, or paid advertising. This brief covers access to the official web service and the associated account and content risks.

The [Microsoft Store listing](https://www.microsoft.com/en-us/p/instagram/9nblggh5l9xt) identifies a Windows PC product `9NBLGGH5L9XT` from Instagram. Its package executable, install path, and signer were not established in this review. The Store chart card should link to this product brief for identity and business context while remaining **In progress**. Browser access to `www.instagram.com` cannot prove the Store package is installed.

## Endpoint footprint

A browser session may produce a DNS query, network event, proxy request, browser-history entry, or cached web content for `www.instagram.com`. A shared browser filename, such as `msedge.exe` or `chrome.exe`, is not an Instagram process indicator. The [Microsoft Display Catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9NBLGGH5L9XT?market=US&languages=en-US) for Store ID **9NBLGGH5L9XT** listed package family `Facebook.InstagramBeta_8xx8rvfyw5nnt` and `Windows.Desktop` bundles at versions `42.0.23.0` and `42.0.22.0` in the US response reviewed **2026-12-22T19:52:13Z** (Third party; Store package metadata). The historical `InstagramBeta` package-family spelling is not a separate product identity. These catalog entries do not establish an installed version or product-specific process, signer, or folder for the current Windows Store package. Historical Windows Mobile releases and browser-installed shortcuts must not be equated with the current PC chart record.

## Operating system support

The presence signal on this page is browser-based and can be used on Windows, macOS, or Linux where the service and browser are available. The separate [Windows Store product](https://www.microsoft.com/en-us/p/instagram/9nblggh5l9xt) is documented as targeting `Windows.Desktop` by the [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NBLGGH5L9XT?market=US&languages=en-US). No native macOS or Linux Instagram desktop package is asserted here.

## Network telemetry

`www.instagram.com` is the official web entry host, useful as an exact DNS or URL presence lead. It is not a complete network allowlist: media delivery, authentication, advertising, and embedded content may involve other Meta hosts. A DNS hit may be a public page preview or unauthenticated visit. Correlate with proxy URL path, user session, browser history, and account audit data before attributing a user action or data transfer. The generated KQL and Sigma rule do not claim Store-package installation.

## Signing certificates

There is no product-specific local executable in this web profile, so no signing certificate is assigned. The Store listing's publisher display name is not a verified signer of an installed Windows package. A later endpoint brief must inspect that exact package's signature before publishing signer hunts.

## Company and iconography

Instagram launched in [2010 according to Meta's anniversary article](https://about.fb.com/news/2020/10/instagram-10th-birthday/). Meta's [2012 acquisition announcement](https://about.fb.com/news/2012/04/facebook-to-acquire-instagram/) describes Instagram as San Francisco-based at the time. Meta now operates the service; legal contracting entity and account terms depend on the deployment and region. The [official service](https://www.instagram.com/) and [Store listing](https://www.microsoft.com/en-us/p/instagram/9nblggh5l9xt) are the current references for its camera-gradient icon and Windows listing artwork. No icon asset is redistributed here.

## Analyst notes

Use the exact official host only as a web-access lead. Lookalike login domains and ad landing pages are a separate phishing problem; they should not be included in an application-presence rule. The [Bitdefender SYS010 report](https://www.bitdefender.com/en-gb/blog/labs/sys010-reloaded-malvertising-campaign-targeting-meta-business-accounts) concerns compromised Meta Business/browser sessions and warns that linked Instagram accounts may be affected. That report does not identify the official Instagram app as malicious. The Store shell may share browser components, so process-only browser telemetry cannot settle package identity.

## TPRM intake considerations

**Potential risk.** Business use can expose customer messages, brand assets, account recovery channels, advertising spend, payment methods, and authorized creator access. Compromise of a connected Meta Business account can affect an Instagram account even when the website and client are functioning normally.

**Questions and evidence to request.** Identify the account owner, professional-account purpose, approved administrators and agencies, MFA/passkey policy, recovery contacts, linked Facebook pages and ad accounts, payment controls, retention/export needs, customer-message handling, moderation workflows, incident escalation, and offboarding. Check Meta's current business and privacy terms, regional data handling, third-party scheduling/analytics integrations, and audit visibility for the actual account. Treat personal and enterprise account controls separately.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [SYS010 Malware Targets Meta Business Accounts](https://www.bitdefender.com/en-gb/blog/labs/sys010-reloaded-malvertising-campaign-targeting-meta-business-accounts) (Bitdefender, 26 November 2026; Third party): malware can steal browser and business-session access with consequences for linked Instagram accounts. This is account compromise, not an official Instagram app compromise.
- [Meta Takes Action on 3.7 Million Accounts, Pages and Content In Partnership With Singapore Police Force](https://about.fb.com/news/2026/09/meta-spf-scam-efforts/) (Meta, 22 September 2026; First party): platform abuse and scam disruption across Facebook and Instagram, with no claim of a client vulnerability.

## Sources

- [Official Instagram web entry](https://www.instagram.com/) (First party)
- [Meta Instagram messaging feature description](https://about.fb.com/news/2025/02/new-instagram-dm-features-stay-connected/) (First party)
- [Exact Microsoft Store product](https://www.microsoft.com/en-us/p/instagram/9nblggh5l9xt) (Third party; Store metadata)
- [Microsoft desktop package classification and Instagram package family](https://displaycatalog.mp.microsoft.com/v7.0/products/9NBLGGH5L9XT?market=US&languages=en-US) (Third party; US Store package metadata reviewed 2026-12-22T19:52:13Z)
- [Instagram 10th anniversary](https://about.fb.com/news/2020/10/instagram-10th-birthday/) (First party)
- [Meta acquisition and San Francisco origin](https://about.fb.com/news/2012/04/facebook-to-acquire-instagram/) (First party)
- [Bitdefender SYS010 threat research](https://www.bitdefender.com/en-gb/blog/labs/sys010-reloaded-malvertising-campaign-targeting-meta-business-accounts) (Third party)
- [Meta scam disruption report](https://about.fb.com/news/2026/09/meta-spf-scam-efforts/) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Instagram) (Third party)
