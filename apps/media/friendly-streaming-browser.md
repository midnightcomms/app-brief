---
title: Friendly Streaming Browser
slug: friendly-streaming-browser
category: media
summary: macOS browser wrapper for streaming services with account switching, picture-in-picture, video controls, and optional ad blocking.
vendor: Friendly, Inc.
website: https://friendly.io/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: macOS
  scope: Reviewed Mac App Store ID 553245401 and bundle com.oecoway.friendlynetflix; observed process/path is from a 2021 version and needs current-host confirmation.
  source: https://itunes.apple.com/lookup?id=553245401&country=us
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Friendly Streaming
      role: Main app process observed in a crash report that also gives the exact App Store ID and bundle ID.
      source: https://friendly-streaming.macupdate.com/
      source_party: third-party
    paths:
    - value: /Applications/Friendly Streaming.app/Contents/MacOS/Friendly Streaming
      role: Main executable path in the same App Store-ID crash report; historical version, current bundle path should be checked.
      source: https://friendly-streaming.macupdate.com/
      source_party: third-party
recent_research: []
---

# Friendly Streaming Browser

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Friendly%20Streaming%20Browser). Exact Friendly Streaming Browser CPE search returned no entries on 2026-12-10; WebKit and streaming-provider identities are separate.

## Application brief

[Friendly Streaming Browser](https://friendly.io/) is a Mac webview/browser shell optimized for streaming sites. The publisher lists account switching, picture-in-picture, brightness and saturation controls, launch shortcuts, and an ad blocker for some sites. The [Mac App Store record](https://itunes.apple.com/lookup?id=553245401&country=us) resolves **ID 553245401**, publisher **Friendly, Inc.**, and bundle **`com.oecoway.friendlynetflix`** as Mac software. It is a distinct product from Friendly Social Browser and Friendly Shopping Browser. Presence does not prove a specific subscription, stream, or account was used.

## Operating system support

The reviewed product is **macOS** desktop software. The [publisher site](https://friendly.io/) lists other Friendly products for iOS and Android, but their platform availability does not turn this exact Mac Store identity into a Windows or Linux application. Apple's lookup lists current version 5.9.91 at review. The observed process/path pair comes from a 5.9.12 crash report and should be confirmed on a recent host before making absence claims.

## Endpoint footprint

A [third-party Mac crash report](https://friendly-streaming.macupdate.com/) names **`Friendly Streaming`**, its executable **`/Applications/Friendly Streaming.app/Contents/MacOS/Friendly Streaming`**, bundle ID **`com.oecoway.friendlynetflix`**, and **App Item ID 553245401** together. This is unusually strong package-to-process identity for an older release. The app may also launch WebKit content processes and a login item; those shared system process names are not promoted as product-exclusive indicators. Correlate bundle ID, parent app path, installed version and code signature on an endpoint.

## Network telemetry

Friendly loads user-selected streaming services and therefore contacts those services' domains and CDNs. The [publisher](https://friendly.io/) names Netflix, YouTube, Prime Video and others as supported sites, but none is an exclusive Friendly destination. Account cookies, streaming tokens, ad-block rules, and WebKit requests should be assessed in process context. A Netflix or YouTube connection alone cannot identify this browser wrapper.

## Signing certificates

The Mac App Store publisher is **Friendly, Inc.**; the [publisher website](https://friendly.io/) brands the company Friendly App Studio. Neither value is a sampled Apple code-signing leaf subject or Team ID. No certificate fingerprint or current notarization evidence was reviewed, so certificate-based searches are not generated. Validate the installed bundle signature locally before using signer fields.

## Company and iconography

The [publisher site](https://friendly.io/) says the Friendly team has built social apps since **2006** and works remotely from **California and Texas, United States**. A [third-party company profile](https://www.linkedin.com/company/friendly-app-studio) also places Friendly App Studio in Sherman Oaks, California and lists 2006 founding. The Mac Store product itself has a 2012 first-release date; publisher founding and product release are separate facts. Its streaming-browser icon is shown on the [App Store page](https://apps.apple.com/us/app/friendly-streaming-browser/id553245401). Use app ID and bundle ID, as the Friendly brand spans several different apps.

## Analyst notes

The application embeds web experiences for account-based streaming services. It may hold cookies and playback state and can alter site behavior through ad blocking. WebKit helpers are platform components shared with many apps, so a hunt should focus on the exact Friendly main process, bundle ID and image path, then inspect child requests. The process/path evidence predates the current 5.9.91 release; confirm current bundle layout and signing on a managed Mac.

## TPRM intake considerations

**Potential risk.** An intermediary browser wrapper handles employee streaming credentials and session cookies, potentially outside the service provider's first-party app. Ad blocking and content customization can alter site behavior or terms, while user-selected sites broaden the outbound network footprint. Corporate use may raise account, licensing, and data-retention questions.

**Questions and evidence to request.** Establish business justification, approved streaming accounts and devices, SSO and MFA treatment, cookie storage and logout behavior, ad-block update source, telemetry policy, site compatibility and support route, auto-update controls, security contact, retained diagnostics, and offboarding. Confirm the deployed Mac bundle ID, version and signature.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T14:07:21Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware or security story specifically about the official **Friendly Streaming Browser** Mac app was verified. App Store complaints and generic WebKit advisories do not establish a product-specific threat finding without affected-version and component evidence.

## Sources

- [Friendly publisher site, features and team history](https://friendly.io/) (First party)
- [Exact Mac App Store identity](https://itunes.apple.com/lookup?id=553245401&country=us) (Third party)
- [Mac crash report with process, image path, bundle and App ID](https://friendly-streaming.macupdate.com/) (Third party)
- [Third-party Friendly App Studio company profile](https://www.linkedin.com/company/friendly-app-studio) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Friendly%20Streaming%20Browser) (Third party)
