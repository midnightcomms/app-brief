---
title: Disney+
slug: disney-plus
category: media
presence_mode: web
summary: Subscription video streaming service with browser playback, profiles, and a separate Windows Store app.
vendor: The Walt Disney Company
website: https://www.disneyplus.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T13:06:08Z'
supported_os:
- name: Windows
  scope: Supported browser viewing on Windows 10 and newer; separate Microsoft Store app 9NXQXXLFST89 requires package-level endpoint review.
  source: https://help.disneyplus.com/en-GB/article/disneyplus-en-tt-computer-browser-requirements
  source_party: first-party
- name: macOS
  scope: Supported browser viewing on macOS 11 and newer; no native Mac desktop app is attributed to this web brief.
  source: https://help.disneyplus.com/en-GB/article/disneyplus-en-tt-computer-browser-requirements
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains:
  - value: www.disneyplus.com
    role: Official browser service entry host; contact does not prove login, playback, or Store installation
    source: https://help.disneyplus.com/article/disneyplus-introduction?redirect=false
    source_party: first-party
  certificates: []
recent_research:
- title: The Phishing Link That Started at Google.com and Ended at a Fake Disney+ Login
  url: https://ironscales.com/threat-intelligence/google-redirect-isgd-azure-front-door-credential-harvest
  published_utc: '2026-07-21'
  scope_note: IRONSCALES investigated a redirect chain ending at a Disney+-branded credential-harvest page; it did not report compromise of Disney+ or its Windows app.
---

# Disney+

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Disney%20Plus). No exact NVD CPE was verified for the Disney+ hosted service; device clients and the Windows Store package are separate products.

## Application brief

[Disney+](https://help.disneyplus.com/article/disneyplus-introduction?redirect=false) provides subscription streaming of films, series, and other programming through supported browsers and device apps. An account can have multiple profiles and a watchlist; [current navigation guidance](https://help.disneyplus.com/article/disneyplus-navigate-app) distinguishes browser controls from TV and mobile interfaces. The separate [Windows Store app](https://help.disneyplus.com/article/disneyplus-en-il-windows) is available alongside browser viewing on Windows 10 and 11. A request to the web entry host alone does not demonstrate subscription, successful authentication, playback, or that the Store package is installed.

## Endpoint footprint

This brief covers browser access and has no Disney+-specific executable, install folder, or file signature. The exact Windows Store listing is [9NXQXXLFST89](https://apps.microsoft.com/detail/9nxqxxlfst89). Disney+ confirms a Windows app exists, but the reviewed sources do not establish the current package's executable, image path, or signing leaf. Historical mentions of `DisneyPlus.exe` and a `Disney.37853FC22B2CE` package family are insufficient to couple a current process to this Store listing; package versions and wrappers may differ. Keep this chart identity **In progress** until a managed endpoint supplies its manifest, path, process tree, and signature.

## Operating system support

[Disney+'s browser requirements](https://help.disneyplus.com/en-GB/article/disneyplus-en-tt-computer-browser-requirements) list Chrome, Firefox, Edge, and Opera on Windows 10 or newer, plus Chrome, Firefox, Edge, and Safari on macOS 11 or newer. The company does not list Linux in those computer requirements. A Linux browser visit could still generate a hostname event, but it is not an assertion of supported Linux playback. [Separate Windows guidance](https://help.disneyplus.com/article/disneyplus-en-il-windows) confirms the Windows Store app.

## Network telemetry

`www.disneyplus.com` is the [official browser sign-up and account host](https://help.disneyplus.com/article/disneyplus-introduction?redirect=false). Treat exact-host DNS and proxy hits as web-presence leads. Playback, identity, billing, and delivery can use additional hosts; this one host is neither a complete allowlist nor proof that video played. Correlate URL path, browser session, identity records, device information, and account activity. Do not use generic Disney domains, CDN endpoints, or shared browser executables as product-specific installation indicators.

## Signing certificates

No local executable is assigned to the browser profile. The Microsoft Store listing's publisher is identity metadata, not a verified code-signing certificate for an installed file. Collect the current Store package and validate its signing chain before a signer-based hunt.

## Company and iconography

[Disney's archive](https://thewaltdisneycompany.com/news/disney100-anniversary-disney-contract/) dates The Walt Disney Company's beginning to **16 October 1923** in **the United States**. Disney+ launched later as a separate streaming product. The official [Disney+ site](https://www.disneyplus.com/) and [Store listing](https://apps.microsoft.com/detail/9nxqxxlfst89) provide current icon references; the wordmark and curved arc alone cannot authenticate a browser page, installer, or email.

## Analyst notes

For a web hit, check whether a user actually signed in, played content, altered payment details, or added a device. For Windows installation, inventory the exact Store package family and version, then capture its executable path, signer, and parent process. A matching website title or logo on an unrelated domain may be impersonation.

## TPRM intake considerations

**Potential risk.** An account can contain payment, profile, viewing, device, and household data. [MyDisney credentials](https://help.disneyplus.com/article/disneyplus-account-security) can be shared across Disney services, so credential misuse may have a wider account impact. Consumer subscription terms, content licensing, and regional availability may limit organizational use.

**Questions and evidence to request.** Identify the business owner, authorized users, payment owner, and whether the use is licensed for the intended setting. Review device/session visibility, account recovery, suspicious-login handling, credential reuse across Disney properties, profile and child settings, data retention, ad targeting, regional data processing, and offboarding. [Disney's account guidance](https://help.disneyplus.com/article/disneyplus-account-security) describes lockout, reset, and device logout. If deploying the Windows app, request the exact package, version, permissions, signature, and update path before approval.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [The Phishing Link That Started at Google.com and Ended at a Fake Disney+ Login](https://ironscales.com/threat-intelligence/google-redirect-isgd-azure-front-door-credential-harvest) — IRONSCALES, 2026-07-21 (Third party). A phishing email used redirects through Google, is.gd, and Azure Front Door to a Disney+-branded credential page. This is brand impersonation; no Disney+ service or Store-app compromise was reported.

## Sources

- [Disney+ service and account overview](https://help.disneyplus.com/article/disneyplus-introduction?redirect=false) (First party)
- [Disney+ browser and OS requirements](https://help.disneyplus.com/en-GB/article/disneyplus-en-tt-computer-browser-requirements) (First party)
- [Disney+ Windows app guidance](https://help.disneyplus.com/article/disneyplus-en-il-windows) (First party)
- [Disney+ app navigation](https://help.disneyplus.com/article/disneyplus-navigate-app) (First party)
- [Disney+ account security](https://help.disneyplus.com/article/disneyplus-account-security) (First party)
- [Disney+ official service](https://www.disneyplus.com/) (First party)
- [Microsoft Store Disney+ listing](https://apps.microsoft.com/detail/9nxqxxlfst89) (Third party; exact platform identity)
- [Disney company origin](https://thewaltdisneycompany.com/news/disney100-anniversary-disney-contract/) (First party)
- [IRONSCALES Disney+ brand-impersonation research](https://ironscales.com/threat-intelligence/google-redirect-isgd-azure-front-door-credential-harvest) (Third party)
