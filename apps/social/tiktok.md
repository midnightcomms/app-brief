---
title: TikTok
slug: tiktok
category: social
presence_mode: web
summary: Short-form video and creator platform with browser access, personalized discovery, live content, and business features.
vendor: ByteDance
website: https://www.tiktok.com/
updated: '2026-12-22'
updated_utc: '2026-12-22T19:52:13Z'
supported_os:
- name: Windows
  scope: Browser access; the separate Microsoft Store package 9NH2GPH4JZS4 has not been mapped to a verified executable and path.
  source: https://newsroom.tiktok.com/tiktok-tutorial-series-expanding-tiktoks-web-experience?lang=en-GB
  source_party: first-party
- name: macOS
  scope: Browser access through the TikTok website; no macOS installer is attributed here.
  source: https://newsroom.tiktok.com/tiktok-tutorial-series-expanding-tiktoks-web-experience?lang=en-GB
  source_party: first-party
- name: Linux
  scope: Browser access through the TikTok website; no Linux installer is attributed here.
  source: https://newsroom.tiktok.com/tiktok-tutorial-series-expanding-tiktoks-web-experience?lang=en-GB
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains:
  - value: www.tiktok.com
    role: Official web entry host; a visit indicates web contact, not a signed-in session or installed Windows package
    source: https://newsroom.tiktok.com/tiktok-tutorial-series-expanding-tiktoks-web-experience?lang=en-GB
    source_party: first-party
  certificates: []
recent_research:
- title: 'TikTok phishing: How to spot fake login and verification pages'
  url: https://www.malwarebytes.com/blog/threat-intel/2026/08/tiktok-phishing-how-to-spot-fake-login-and-verification-pages
  published_utc: '2026-08-25'
  scope_note: Malwarebytes describes TikTok-branded credential-phishing pages and impersonation; this does not show compromise of the official service or Store package.
---

# TikTok

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=TikTok). No exact NVD CPE for the TikTok web service was established in the reviewed search. Mobile apps, unofficial downloaders, and the separate Windows Store wrapper require product-specific package and version evidence.

## Application brief

[TikTok](https://www.bytedance.com/products-services?locale=en) is ByteDance's video-first platform for publishing, discovering, and sharing short-form content. Its personalized feeds, search, creator tools, live features, and business functions expose account, audience, advertising, and uploaded-media workflows. [TikTok's own web guide](https://newsroom.tiktok.com/tiktok-tutorial-series-expanding-tiktoks-web-experience?lang=en-GB) describes desktop browser viewing, engagement, upload, and analytics. Use of the web service does not prove the official Microsoft Store app is installed; a visit, embedded link, or anonymous page load may produce similar network telemetry.

## Endpoint footprint

The browser service has no TikTok-specific process or folder in this profile. The [official TikTok safety notice](https://newsroom.tiktok.com/be-wary-of-online-scams-and-fraudulent-apps?from_seo_redirect=1&lang=en-MY) names the Microsoft Store as an official distribution channel and says legitimate apps are listed by TikTok Pte. Ltd. The reviewed Windows Store record is **9NH2GPH4JZS4**. Its [Microsoft Display Catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9NH2GPH4JZS4?market=US&languages=en-US) listed package family `BytedancePte.Ltd.TikTok_6yccndn6064se` and `Windows.Desktop` bundles at versions `1.0.5.0` and `1.0.4.0` in the US response reviewed **2026-12-22T19:52:13Z** (Third party; Store package metadata). These catalog entries establish neither an installed version nor a product-scoped running image, physical executable path, or signer. That chart package remains **in progress** for endpoint attribution. Do not repurpose a generic browser or WebView process as a TikTok installer indicator.

## Operating system support

The [TikTok web guide](https://newsroom.tiktok.com/tiktok-tutorial-series-expanding-tiktoks-web-experience?lang=en-GB) documents use from a desktop or laptop browser. This applies to supported browsers on Windows, macOS, and Linux; individual features may vary. The Windows Store package is a separate distribution route, and this web brief makes no local process, path, or signer claim for it.

## Network telemetry

`www.tiktok.com` is the official web entry host named in [TikTok's browser guide](https://newsroom.tiktok.com/tiktok-tutorial-series-expanding-tiktoks-web-experience?lang=en-GB). Generated searches use this exact hostname as a web-presence lead. It is not a complete video CDN, API, analytics, or identity-provider allowlist. Correlate browser process, URL path, referrer, authenticated account, and proxy logs; DNS alone may represent a preview or embedded content.

## Signing certificates

No local executable is attributed in this browser profile, so there is no TikTok-specific code-signing certificate to report. The Windows Store package's publisher identity is distinct from an observed leaf executable certificate. Confirm the installed package and its signed files before using a signer query for Store presence.

## Company and iconography

[ByteDance states](https://www.bytedance.com/about/) it was founded in **March 2012** in **Beijing, China**. The company [launched TikTok outside mainland China in 2017](https://www.bytedance.com/?enter_method=bottom_navigation). ByteDance describes TikTok's current global headquarters as **Los Angeles and Singapore** on its [product page](https://www.bytedance.com/products-services?locale=en); the Microsoft Store publisher is **TikTok Pte. Ltd.** These facts describe different corporate and product scopes. TikTok's [official product page](https://www.bytedance.com/products-services?locale=en) is the current logo and iconography reference; no brand asset is redistributed.

## Analyst notes

Treat a TikTok domain hit as evidence of contact with the service, not confirmed account ownership, content upload, or installed software. For the Store app, collect `Get-AppxPackage` identity, package family, file path, process tree, signature, and version on a managed Windows endpoint before promoting the chart record. The package identity reported by a third party is a lead, not a verified detection selector.

## TPRM intake considerations

**Potential risk.** Business accounts can expose brand channels, customer communications, advertising budgets, audience analytics, and uploaded intellectual property. Account takeover or impersonation can distribute malicious links; content and interaction telemetry can create privacy and retention obligations.

**Questions and evidence to request.**

- Identify approved use cases, business account owners, creator/agency access, ad account privileges, payment methods, and account recovery contacts.
- Review SSO or MFA options, role separation, audit logs, delegated access, phishing-resistant authentication, and incident response for account takeover.
- Map uploaded content, user identifiers, audience data, retention, deletion, cross-border transfers, subprocessors, and any regulatory restrictions affecting the organization.
- Define browser versus Store deployment, extension controls, offboarding, export, content takedown, and brand-impersonation reporting procedures.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [TikTok phishing: How to spot fake login and verification pages](https://www.malwarebytes.com/blog/threat-intel/2026/08/tiktok-phishing-how-to-spot-fake-login-and-verification-pages) — Malwarebytes, 2026-08-25 (Third party). Describes fake TikTok login and verification pages used to steal credentials; it does not identify a compromise of the official TikTok service or Windows Store package.

## Sources

- [ByteDance TikTok product description and global headquarters](https://www.bytedance.com/products-services?locale=en) (First party)
- [ByteDance founding history](https://www.bytedance.com/about/) (First party)
- [ByteDance TikTok launch milestone](https://www.bytedance.com/?enter_method=bottom_navigation) (First party)
- [TikTok desktop web-use guide](https://newsroom.tiktok.com/tiktok-tutorial-series-expanding-tiktoks-web-experience?lang=en-GB) (First party)
- [TikTok official distribution and impersonation notice](https://newsroom.tiktok.com/be-wary-of-online-scams-and-fraudulent-apps?from_seo_redirect=1&lang=en-MY) (First party)
- [Microsoft Store TikTok listing](https://www.microsoft.com/en-us/p/tiktok/9nh2gph4jzs4) (Third party; Store metadata)
- [Microsoft Display Catalog TikTok package family and desktop bundles](https://displaycatalog.mp.microsoft.com/v7.0/products/9NH2GPH4JZS4?market=US&languages=en-US) (Third party; US Store package metadata reviewed 2026-12-22T19:52:13Z)
- [Third-party Windows package survey](https://techdows.com/download-tiktok-for-pc-windows-11-10-mac.html) (Third party)
- [Malwarebytes TikTok phishing research](https://www.malwarebytes.com/blog/threat-intel/2026/08/tiktok-phishing-how-to-spot-fake-login-and-verification-pages) (Third party)
