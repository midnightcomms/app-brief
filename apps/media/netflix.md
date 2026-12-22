---
title: Netflix
slug: netflix
category: media
presence_mode: web
summary: Subscription streaming service for films, series, games, and live programming through browsers and supported apps.
vendor: Netflix
website: https://www.netflix.com/
updated: '2026-12-22'
updated_utc: '2026-12-22T19:52:13Z'
supported_os:
- name: Windows
  scope: Supported browser access on Windows 10 or 11; separate Microsoft Store app 9WZDNCRFJ3TJ has not been mapped to a verified executable and path.
  source: https://help.netflix.com/en/node/30081
  source_party: first-party
- name: macOS
  scope: Supported browser access on macOS 10.15.5 or later; no native Mac app is attributed to this web brief.
  source: https://help.netflix.com/en/node/30081
  source_party: first-party
- name: Linux
  scope: Browser streaming may work on some GNU/Linux configurations; Netflix does not guarantee functionality or provide Linux customer-support troubleshooting.
  source: https://help.netflix.com/en/node/30081
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains:
  - value: www.netflix.com
    role: Official browser service entry host; web contact does not prove a signed-in user or Windows Store installation
    source: https://help.netflix.com/en/node/12983
    source_party: first-party
  certificates: []
recent_research:
- title: 'Black Friday, red flags: Kaspersky detects threefold year-over-year rise in phishing targeting online shoppers'
  url: https://www.kaspersky.com/about/press-releases/black-friday-red-flags-kaspersky-detects-threefold-year-over-year-rise-in-phishing-targeting-online-shoppers
  published_utc: '2026-11-23'
  scope_note: Kaspersky reports Netflix-brand phishing lures in 2026; this is impersonation, not evidence of a compromise of Netflix's official service or Windows package.
---

# Netflix

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Netflix). No exact NVD CPE for Netflix's subscription web service was established in the reviewed search. Device apps, browsers, and the Windows Store wrapper are separate product scopes.

## Application brief

[Netflix](https://help.netflix.com/en/node/412) provides subscription access to films, series, and other programming on internet-connected devices. Account profiles, recommendations, viewing history, playback, and plan entitlements are mediated by the service. The [Netflix device guide](https://help.netflix.com/en/node/14361) distinguishes browser viewing from the separate Windows app. A domain request can indicate a browser visit or embedded link; it does not prove a paid account, successful playback, or installation of the Store package.

## Endpoint footprint

This profile covers browser access and therefore has no Netflix-specific executable or folder. Netflix's [Windows guidance](https://help.netflix.com/en/node/23931) says the separately distributed Store app requires Microsoft Edge and is available on Windows 10 or later. The chart's Store ID is **9WZDNCRFJ3TJ**. Its [Microsoft Display Catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRFJ3TJ?market=US&languages=en-US) listed package family `4DF9E0F8.Netflix_mcm4njqhnhss8` and `Windows.Desktop` bundles at versions `7.0.8.0` and `7.0.7.0` in the US response reviewed **2026-12-22T19:52:13Z** (Third party; Store package metadata). These catalog entries do not prove an installed version, current wrapper process, physical package executable path, or signer. An older [Microsoft Q&A discussion](https://learn.microsoft.com/en-us/answers/questions/4261801/netflix-executable-from-microsft-store) says a historical UWA version had no `Netflix.exe`; it cannot prove the current package's implementation. Keep the Store chart in progress and inspect its package manifest, process tree, and signed files on a managed Windows device before generating endpoint rules.

## Operating system support

Netflix lists current [browser and OS requirements](https://help.netflix.com/en/node/30081) for Windows, Mac, Chromebook, and some Linux computers. Windows 10/11 and macOS 10.15.5 or later are specified; Linux functionality depends on configuration and is not guaranteed by Netflix. The separate Windows Store app is not evidence of a native macOS or Linux client.

## Network telemetry

`www.netflix.com` is named in [Netflix's Mac browser guidance](https://help.netflix.com/en/node/12983). Generated searches use only that exact official entry host as a web-presence lead. Netflix delivery can involve other service and CDN hosts, so this is not a firewall allowlist or complete playback detector. Correlate URL path, browser session, account sign-in, user, and proxy records; a DNS request alone may be a preview or redirected visit.

## Signing certificates

No local executable is attributed in this browser profile, so no Netflix-specific code-signing certificate is asserted. The Microsoft Store publisher string and Store ID identify a listing, not the leaf signature on a current package file. Verify the installed package and its signing chain before creating a Windows signer search.

## Company and iconography

[Netflix's SEC filing](https://ir.netflix.net/files/doc_financials/annual_reports/2018/Form-10K_Q418_Filed.pdf) states that **Netflix, Inc. was incorporated on 29 August 1997** in the **United States** and began operations in 1998. The [Netflix site](https://www.netflix.com/) and [Microsoft Store listing](https://www.microsoft.com/en-us/p/netflix/9wzdncrfj3tj) are the current references for product iconography; no logo is redistributed. Intake should identify the contracting entity and subscription administrator rather than infer those roles from a browser visit.

## Analyst notes

For web presence, verify whether the user authenticated and whether playback or account changes occurred. For Windows Store presence, collect package identity, version, manifest, actual executable and path, process tree, and file signature. Do not treat `msedge.exe` or an old `Netflix.exe` mention as a Netflix-specific process selector without the Store package context.

## TPRM intake considerations

**Potential risk.** Account access can expose payment and profile data, viewing history, household or employee identifiers, and organizational use patterns. Brand impersonation can lead to credential theft or payment fraud. For business use, licensing and content rights may differ from consumer subscriptions.

**Questions and evidence to request.**

- Identify the business owner, account administrators, plans, user groups, approved viewing devices, and whether organizational payment methods are stored.
- Review account security, MFA or recovery options, profile separation, device-session management, suspicious-login notifications, and response to credential theft.
- Map payment, viewing, and device data; document retention, deletion, cross-border processing, subprocessors, incident notice, and data export rights.
- Define subscription and content-license terms, offboarding, device sign-out, browser-versus-Store deployment, and treatment of phishing or lookalike sites.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Black Friday, red flags: Kaspersky detects threefold year-over-year rise in phishing targeting online shoppers](https://www.kaspersky.com/about/press-releases/black-friday-red-flags-kaspersky-detects-threefold-year-over-year-rise-in-phishing-targeting-online-shoppers) — Kaspersky, 2026-11-23 (Third party). Netflix-branded phishing lures rose in Kaspersky's observed 2026 telemetry; the finding concerns impersonation, not compromise of Netflix's service or package.

## Sources

- [Netflix service overview](https://help.netflix.com/en/node/412) (First party)
- [Netflix supported devices](https://help.netflix.com/en/node/14361) (First party)
- [Netflix supported browsers and operating systems](https://help.netflix.com/en/node/30081) (First party)
- [Netflix Windows app and browser guidance](https://help.netflix.com/en/node/23931) (First party)
- [Netflix Mac and Windows Store guidance](https://help.netflix.com/en/node/12983) (First party)
- [Microsoft Store Netflix listing](https://www.microsoft.com/en-us/p/netflix/9wzdncrfj3tj) (Third party; Store metadata)
- [Microsoft Display Catalog Netflix package family and desktop bundles](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRFJ3TJ?market=US&languages=en-US) (Third party; US Store package metadata reviewed 2026-12-22T19:52:13Z)
- [Historical UWA process discussion](https://learn.microsoft.com/en-us/answers/questions/4261801/netflix-executable-from-microsft-store) (Third-party forum post)
- [Netflix SEC filing with incorporation date](https://ir.netflix.net/files/doc_financials/annual_reports/2018/Form-10K_Q418_Filed.pdf) (First party)
- [Kaspersky Netflix-brand phishing research](https://www.kaspersky.com/about/press-releases/black-friday-red-flags-kaspersky-detects-threefold-year-over-year-rise-in-phishing-targeting-online-shoppers) (Third party)
