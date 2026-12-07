---
title: Snapchat
slug: snapchat
category: social
summary: Account-based photo, video, and messaging service with browser access and a separately listed Windows
  Store app.
vendor: Snap Inc.
website: https://www.snapchat.com/
updated: '2026-12-07'
updated_utc: '2026-12-07T01:03:00Z'
presence_mode: web
first_party_domains:
- snapchat.com
supported_os:
- name: Windows
  scope: Snapchat for Web in a supported Windows browser; the Store listing is separately tracked without verified
    package-level process/path evidence.
  source: https://help.snapchat.com/hc/en-us/articles/7121575005332-How-to-Call-Snap-and-Chat-from-Snapchat-for-Web
  source_party: first-party
- name: macOS
  scope: Snapchat for Web in a supported Mac browser; no native Mac executable is claimed.
  source: https://help.snapchat.com/hc/en-us/articles/7121575005332-How-to-Call-Snap-and-Chat-from-Snapchat-for-Web
  source_party: first-party
- name: Android
  scope: Snapchat mobile app, outside this desktop telemetry profile.
  source: https://help.snapchat.com/hc/en-us/articles/7012377684756-What-devices-does-Snapchat-support
  source_party: first-party
- name: iOS
  scope: Snapchat mobile app, outside this desktop telemetry profile.
  source: https://help.snapchat.com/hc/en-us/articles/7012377684756-What-devices-does-Snapchat-support
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains:
  - value: web.snapchat.com
    role: Official Snapchat for Web entry point, indicating possible browser access rather than installation
    source: https://web.snapchat.com/
    source_party: first-party
  certificates: []
recent_research: []
---

# Snapchat

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Snapchat). No exact product CPE was verified for the Snapchat browser service or Windows Store package; mobile components are excluded.

## Application brief

[Snapchat](https://www.snapchat.com/) is Snap Inc.'s account-based photo, video, chat, and story service. [Snapchat for Web](https://web.snapchat.com/) extends selected messaging functions to a desktop browser. A [Windows Store listing](https://www.microsoft.com/en-us/p/snapchat/9pf9rtkmmq69) exists under ID `9PF9RTKMMQ69`, but reviewed sources did not establish its exact executable, AppX path, or signer. This card therefore describes confirmed browser access; the Store chart record remains in progress.

## Endpoint footprint

No native executable or package directory is published here. A browser-created shortcut or packaged web view can appear under a browser runtime, whose process name is not unique to Snapchat. Investigate the exact installed package identity on a sample endpoint before making process or path claims for the Store app.

## Operating system support

Snapchat for Web is documented for supported desktop browsers on Windows and macOS. The official Android and iOS mobile clients have separate package identities and are not covered by the desktop network detection. Linux browser support was not verified in the reviewed first-party material. The Windows Store listing alone does not establish a native Mac executable.

## Network telemetry

`web.snapchat.com` is a first-party web entry point. Network contact is a lead for browser usage and should be correlated with user identity, browser profile, session, and destination timing. Shared Snap infrastructure and embedded content can produce traffic without an active user conversation.

## Signing certificates

Certificate review is not applicable to the browser-only evidence in this brief. The separate Windows Store package needs installed-file signing inspection before a signer can be reported.

## Company and iconography

[Snap's SEC filing](https://www.sec.gov/Archives/edgar/data/1564408/000156459022003868/snap-10k_20211231.htm) (Third party host, company filing) traces the organization to a California LLC formed in 2010, incorporation as Snapchat, Inc. in Delaware in 2012, and the Snap Inc. name adopted in 2016. The yellow square with white ghost is the Snapchat service mark; source current artwork from [Snap's brand page](https://snap.com/en-US/brand-guidelines) (First party). Business account terms and advertising contracts should be reviewed separately from consumer app terms.

## Analyst notes

A `web.snapchat.com` hit cannot identify the Windows Store app. Confirm browser history and account activity for usage; confirm package ID and signer for installation. Do not attribute generic browser processes to Snapchat.

## TPRM intake considerations

**Potential risk.** Ephemeral messaging, media exchange, personal accounts, and limited enterprise archiving can conflict with records retention and legal hold. Account takeover and impersonation may expose customer conversations or advertising assets.

**Questions and evidence to request.** Define the business use case and account owner; map personal and business data flows; confirm retention/export, moderation, deletion, child-safety and privacy obligations as relevant; require MFA and administrator offboarding; and establish incident contact, ad-account roles, and regional processing terms.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month research item was verified as specifically affecting this desktop web entry point or the exact Store package. Continue to review account-abuse and impersonation reporting separately from client vulnerabilities.

## Sources

- [Snapchat service](https://www.snapchat.com/) (First party)
- [Snapchat for Web](https://web.snapchat.com/) (First party)
- [Snapchat for Web browser guidance](https://help.snapchat.com/hc/en-us/articles/7121575005332-How-to-Call-Snap-and-Chat-from-Snapchat-for-Web) (First party)
- [Snapchat supported mobile devices](https://help.snapchat.com/hc/en-us/articles/7012377684756-What-devices-does-Snapchat-support) (First party)
- [Windows Store listing](https://www.microsoft.com/en-us/p/snapchat/9pf9rtkmmq69) (Third party)
- [Snap Inc. company history filing](https://www.sec.gov/Archives/edgar/data/1564408/000156459022003868/snap-10k_20211231.htm) (Third party host)
- [Snap brand guidance](https://snap.com/en-US/brand-guidelines) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Snapchat) (Third party)
