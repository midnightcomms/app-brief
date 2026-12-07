---
title: Prime Video
slug: prime-video
category: media
summary: Amazon's video streaming client for licensed films and shows, account playback, and offline downloads.
vendor: Amazon
website: https://www.primevideo.com/
chart_aliases:
- source_type: windows
  source_id: 9P6RC76MSMMJ
  name: Prime Video for Windows
  identity_source: https://www.microsoft.com/en-us/p/prime-video-for-windows/9p6rc76msmmj
  corroboration_source: https://www.microsoft.com/en-us/p/prime-video-for-windows/9p6rc76msmmj
  scope_note: The Store listing is the Windows edition of Prime Video, and the reviewed package observation binds its main process to AmazonVideo.PrimeVideo_.
updated: '2026-12-07'
updated_utc: '2026-12-07T02:50:15Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store Prime Video for Windows product 9P6RC76MSMMJ; historical Store process/package observations below need current-build confirmation.
  source: https://digprjsurvey.amazon.com/csad/help/node/GTDVUQFMY3GTZVX7
  source_party: first-party
- name: macOS
  scope: Native Mac Prime Video app for offline downloads; Mac executable and bundle path were not verified in this review.
  source: https://digprjsurvey.amazon.com/csad/help/node/GTDVUQFMY3GTZVX7
  source_party: first-party
indicators:
  binaries:
  - value: PrimeVideo.exe
    role: Microsoft Store Prime Video executable observed inside AmazonVideo.PrimeVideo package
    source: https://github.com/mullvad/mullvadvpn-app/discussions/8948
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\AmazonVideo.PrimeVideo_
    role: Version-independent Store package prefix observed with PrimeVideo.exe
    source: https://github.com/mullvad/mullvadvpn-app/discussions/8948
    source_party: third-party
  domains: []
  certificates: []
recent_research:
- title: 'Amazon Prime Big Deal Days 2026: As Shopping Activity Surges, So Do Cyber Threats'
  url: https://blog.checkpoint.com/research/amazon-prime-big-deal-days-2026-as-shopping-activity-surges-so-do-cyber-threats
  published_utc: '2026-10-01'
  scope_note: Check Point reports Amazon and Prime Video lookalike phishing domains; it does not claim the official Windows Store client was compromised.
---

# Prime Video

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Amazon%20Prime%20Video%20Windows). No exact CPE was verified for the AmazonVideo.PrimeVideo Microsoft Store package. Fire TV, web, Android, and Amazon service issues are separate scopes and must not be counted as Windows client CVEs.

## Application brief

[Prime Video](https://www.primevideo.com/) is Amazon's film and television streaming service. The desktop app supports licensed playback, account-linked watch activity, and qualifying offline downloads; [Amazon's download guide](https://digprjsurvey.amazon.com/csad/help/node/GTDVUQFMY3GTZVX7) lists Windows 10/11 and macOS clients. This card maps the **Prime Video for Windows** Store identity **9P6RC76MSMMJ** to a historical Windows executable/package observation. Browser playback and Fire TV or mobile clients are different endpoint footprints.

## Endpoint footprint

A [Mullvad split-tunneling discussion](https://github.com/mullvad/mullvadvpn-app/discussions/8948) (Third party, user-reported process query) records `PrimeVideo.exe` at `C:\Program Files\WindowsApps\AmazonVideo.PrimeVideo_1.0.115.0_x64__pwbj9vvecjh7j\PrimeVideo.exe`. A [separate Windows diagnostic log](https://www.bleepingcomputer.com/forums/t/765803/help-im-infected-chrome-shutting-down/) also observes `PrimeVideo.exe` within `AmazonVideo.PrimeVideo_`. The stable package prefix is paired with the process to distinguish the Store client from a renamed file. These are historical builds; confirm current package family, version, executable, and signature before asserting an active installation. Offline media may be stored outside the app's executable directory and should be assessed under Amazon's current product policy.

Amazon supports a macOS desktop app, but a product-specific Mac process and bundle path were not verified. The Windows process and folder must not be used to claim Mac installation.

## Operating system support

[Amazon's download help](https://digprjsurvey.amazon.com/csad/help/node/GTDVUQFMY3GTZVX7) names Windows 10/11 and macOS apps, in addition to mobile and Fire tablets. This card's detection selectors are Windows Store-specific. Browser access on Linux is not evidence of a native Linux Prime Video installation.

## Network telemetry

The service streams licensed media and synchronizes account state, but no stable hostname uniquely attributable to the **Windows Store client** was verified. A connection to `primevideo.com` can be browser playback; CDN and DRM endpoints can change. Investigate app-attributed network events with the guarded `PrimeVideo.exe` path, sign-in time, playback session, and destination rather than using a broad Amazon domain as installation proof.

## Signing certificates

A [Windows diagnostic inventory](https://www.bleepingcomputer.com/forums/t/765803/help-im-infected-chrome-shutting-down/) associates the running package with **Amazon Development Centre (London) Ltd**, the Store publisher, but no product-scoped leaf Authenticode certificate subject and fingerprint for `PrimeVideo.exe` were verified. Confirm the installed Store package and executable signatures locally; publisher metadata and a process name are not cryptographic proof.

## Company and iconography

[Amazon's 1997 corporate press release](https://press.aboutamazon.com/1997/3/amazon-com-announces-new-pricing-and-twice-as-many-titles) states the company was founded in **1994** and headquartered in **Seattle, United States**. The [Store listing](https://www.microsoft.com/en-us/p/prime-video-for-windows/9p6rc76msmmj) names **Amazon Development Centre (London) Ltd** as this Windows app's publisher, a distinct legal entity from the U.S. parent. The [Prime Video site](https://www.primevideo.com/) and Store listing show current blue Prime Video wordmark/iconography; link official assets rather than redistributing them. Account billing and licensing entities can vary by region.

## Analyst notes

Confirm Store ID **9P6RC76MSMMJ**, package family `AmazonVideo.PrimeVideo_pwbj9vvecjh7j`, `PrimeVideo.exe` at the WindowsApps prefix, installed version, and signature. A browser visit or offline media cache is not enough to infer the Store app. The cited process/path observations are older, so current-build verification is material.

## TPRM intake considerations

**Potential risk.** Account credentials, watch history, billing, device identifiers, and offline media licenses can be processed. Downloaded titles may persist on endpoints subject to digital-rights restrictions. Brand impersonation can target account and payment credentials without compromising the official client.

**Questions and evidence to request.** Identify the regional contracting and data-controller entity, account ownership, MFA, user profiles, viewing-history retention and export, offline download storage and deletion, DRM and device limits, telemetry, data regions, subprocessors, incident notification, and managed-device controls. Separate security review of the media app from Amazon account and payment workflows.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Amazon Prime Big Deal Days 2026: As Shopping Activity Surges, So Do Cyber Threats](https://blog.checkpoint.com/research/amazon-prime-big-deal-days-2026-as-shopping-activity-surges-so-do-cyber-threats) — Check Point, 2026-10-01 (Third party). The research identifies a `primevideoamazon` lookalike domain among Amazon-themed phishing infrastructure; it does not identify a vulnerability in the official Store client.

## Sources

- [Prime Video official service](https://www.primevideo.com/) (First party)
- [Amazon supported download devices](https://digprjsurvey.amazon.com/csad/help/node/GTDVUQFMY3GTZVX7) (First party)
- [Prime Video for Windows Store listing](https://www.microsoft.com/en-us/p/prime-video-for-windows/9p6rc76msmmj) (Third party; Store metadata)
- [Mullvad discussion with exact PrimeVideo.exe Store path](https://github.com/mullvad/mullvadvpn-app/discussions/8948) (Third party)
- [Corroborating Windows process log](https://www.bleepingcomputer.com/forums/t/765803/help-im-infected-chrome-shutting-down/) (Third party)
- [Amazon founding and headquarters](https://press.aboutamazon.com/1997/3/amazon-com-announces-new-pricing-and-twice-as-many-titles) (First party)
- [Check Point Amazon and Prime Video impersonation research](https://blog.checkpoint.com/research/amazon-prime-big-deal-days-2026-as-shopping-activity-surges-so-do-cyber-threats) (Third party)
