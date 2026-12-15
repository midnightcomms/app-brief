---
title: KakaoTalk
slug: kakaotalk
category: collaboration
summary: Kakao's native Mac messaging client for chats, calls, screen sharing, and file exchange.
vendor: Kakao Corp.
website: https://www.kakaocorp.com/page/service/service/KakaoTalk?lang=en
updated: '2026-12-15'
updated_utc: '2026-12-15T20:04:59Z'
supported_os:
- name: macOS
  scope: Mac App Store item 869223134, bundle com.kakao.KakaoTalkMac; Windows and mobile editions are separate package identities.
  source: https://apps.apple.com/kr/app/kakaotalk/id869223134
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: KakaoTalk
      role: Native Mac client process observed in a crash report that also records App Item ID 869223134 and bundle com.kakao.KakaoTalkMac.
      source: https://lunar-halo.tistory.com/55
      source_party: third-party
    paths:
    - value: /Applications/KakaoTalk.app/Contents/MacOS/KakaoTalk
      role: Full Mac executable path from the same product-scoped crash report; verify the installed Store receipt and signer.
      source: https://lunar-halo.tistory.com/55
      source_party: third-party
recent_research:
- title: 'SilverFox: Tracking the Distribution of a Domestic Variant of a Malicious Installation File Posing as KakaoTalk'
  url: https://asec.ahnlab.com/en/95642/
  published_utc: '2026-09-28'
  scope_note: ASEC describes SEO-poisoned fake Windows installers. This is brand impersonation and does not implicate the Mac App Store package.
---

# KakaoTalk

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=KakaoTalk). NVD search returned historical KakaoTalk 2.7.5.2024 and 2.7.6 CPEs, but neither was tied to Mac App Store item 869223134 or its current release family; no exact macOS CPE is mapped.

## Application brief

[KakaoTalk](https://www.kakaocorp.com/page/service/service/KakaoTalk?lang=en) is Kakao's messaging service for individual and group chats, voice and video calls, screen sharing, and file exchange. This brief covers the native [Mac App Store product 869223134](https://apps.apple.com/kr/app/kakaotalk/id869223134), published by Kakao Corp.; a signed-in account or a service-domain hit does not establish this package's presence. The Windows and mobile clients require their own package evidence.

## Endpoint footprint

A [March 2026 Mac crash report](https://lunar-halo.tistory.com/55) records `KakaoTalk` at `/Applications/KakaoTalk.app/Contents/MacOS/KakaoTalk` together with bundle `com.kakao.KakaoTalkMac` and App Item ID `869223134`. That combination ties the observed process and path to the exact ranked Store product. Hunt on process and full image path, then confirm bundle ID, App Store receipt, version, hash, and live code signature. The report is one third-party installation observation, not a complete inventory of helper processes or user-data folders.

## Network telemetry

KakaoTalk messaging, calling, file transfer, and sign-in use remote services. The reviewed sources did not establish a stable Mac-package-only hostname or IP set. Correlate process-linked connections with account and application logs; service traffic by itself can come from other KakaoTalk clients or browser use.

## Signing certificates

The [Store seller](https://apps.apple.com/kr/app/kakaotalk/id869223134) is Kakao Corp., but no current leaf certificate subject, Team ID, fingerprint, or chain was verified for the observed Mac executable. Capture the signature from a known-good installed bundle before using signer-based policy. The seller name alone is not a signing observation.

## Company and iconography

Kakao traces its corporate predecessor IWILAB to **2006** in South Korea; its [company history](https://www.kakaocorp.com/upload_resources/ir/event/ir_event_20160217065957.pdf) records the KakaoTalk launch in March 2010 and a later Kakao name change. The [Store listing](https://apps.apple.com/kr/app/kakaotalk/id869223134) displays the familiar yellow icon with a dark speech bubble and identifies Kakao Corp. as developer. That visual identity is useful for manual review, but the receipt and executable identity carry the endpoint attribution.

## Analyst notes

This Mac card does not transfer Windows installer findings to the Store build. Confirm whether an observed process belongs to the official App Store bundle, a user-created copy, or a counterfeit application before treating a hit as approved installation or malicious activity.

## TPRM intake considerations

**Potential risk.** Personal and group chats, attachments, calls, and screen sharing can move regulated or confidential business information outside managed collaboration systems. A personal account may not offer organization-controlled retention or offboarding.

**Questions and evidence to request.** Confirm contracting entity, data residency and subprocessors, encryption and key handling, administrator controls, export and deletion, incident notification, account recovery, device session controls, and whether corporate use is permitted. Ask how Mac App Store releases and signatures are verified and how cached material is removed from departing devices.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-15 through 2026-12-15 UTC; checked 2026-12-15T20:04:31Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [SilverFox: Tracking the Distribution of a Domestic Variant of a Malicious Installation File Posing as KakaoTalk](https://asec.ahnlab.com/en/95642/) (ASEC, 28 September 2026). The research covers fake Windows installers spread through search results. It is relevant to brand impersonation and software acquisition controls, not evidence that the Mac App Store item was compromised.

## Sources

- [Mac App Store item 869223134](https://apps.apple.com/kr/app/kakaotalk/id869223134) (Third party; exact product identity, supported OS, publisher, icon)
- [Apple product lookup](https://itunes.apple.com/lookup?id=869223134&country=kr) (Third party; mac-software classification)
- [Product-scoped Mac crash report](https://lunar-halo.tistory.com/55) (Third party; process, executable path, bundle, App Item ID)
- [Kakao service description](https://www.kakaocorp.com/page/service/service/KakaoTalk?lang=en) (First party; capabilities)
- [Kakao corporate history](https://www.kakaocorp.com/upload_resources/ir/event/ir_event_20160217065957.pdf) (First party; founding lineage and launch)
- [ASEC fake-installer research](https://asec.ahnlab.com/en/95642/) (Third party; Windows impersonation scope)
