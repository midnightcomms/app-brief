---
title: Telegram for macOS
slug: telegram-macos
category: collaboration
summary: Native macOS Telegram client for cloud messaging, channels, files, and secret chats.
vendor: Telegram
website: https://macos.telegram.org/
updated: '2026-12-07'
updated_utc: '2026-12-07T01:03:00Z'
supported_os:
- name: macOS
  scope: Native Mac App Store client, ID 747648890; requires macOS 10.13 or later. This is
    distinct from the Qt Telegram Desktop client.
  source: https://apps.apple.com/us/app/telegram/id747648890
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
recent_research: []
platform_indicators:
  macOS:
    processes:
    - value: Telegram
      role: Native macOS client executable; name overlaps Telegram Desktop and must be corroborated
        with bundle identifier ru.keepcoder.Telegram.
      source: https://github.com/overtake/TelegramSwift/issues/1400
      source_party: third-party
    paths:
    - value: /Applications/Telegram.app/Contents/MacOS/Telegram
      role: Native macOS client executable path observed with bundle ID ru.keepcoder.Telegram;
        path overlaps Telegram Desktop installs.
      source: https://github.com/overtake/TelegramSwift/issues/1400
      source_party: third-party
chart_aliases:
- source_type: macos
  source_id: '747648890'
  name: Telegram
  identity_source: https://apps.apple.com/us/app/telegram/id747648890
  corroboration_source: https://apps.apple.com/us/app/telegram/id747648890
  scope_note: The source chart title and this brief name refer to the same exact store product
    ID; package-scoped endpoint evidence is documented below.
---

# Telegram for macOS

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Telegram+MacOS). NVD has a historical Telegram 9.5.3 for macOS CPE (cpe:2.3:a:telegram:telegram:9.5.3:*:*:*:*:macos:*:*), tied to CVE-2023-26818; no current native Mac release-family mapping was verified. Do not transfer Telegram Desktop CVEs.

## Application brief

[Telegram for macOS](https://telegram.org/apps) is Telegram's native Mac client for cloud chats, channels, files, and secret chats. Its [App Store product ID is `747648890`](https://apps.apple.com/us/app/telegram/id747648890), with publisher **Telegram Messenger LLP**. Telegram [distinguishes this native client from its Qt-based Telegram Desktop client](https://telegram.org/faq); the two can share process and app-bundle names but differ in code base and features. This page covers the native Mac App Store identity, not the cross-platform Telegram Desktop package.

## Endpoint footprint

A [2026 native-client crash report](https://github.com/overtake/TelegramSwift/issues/1400) records process `Telegram` at `/Applications/Telegram.app/Contents/MacOS/Telegram`, with bundle identifier `ru.keepcoder.Telegram`. The [official build instructions](https://github.com/TelegramMessenger/telegram-macos/blob/master/INSTALL.md) use that bundle identifier and the Telegram team ID. Because another Telegram desktop package may use the same visible name and path, a process or path hit alone cannot separate the clients. Confirm the bundle identifier, App Store receipt, installed version, signature team ID, and binary hash before attribution. The user data location was not independently established for the current App Store version and is not promoted to an indicator.

## Network telemetry

The client connects to Telegram's messaging infrastructure, but the reviewed sources did not establish stable process-specific domains or IP ranges safe for a reusable presence rule. Telegram service endpoints can be shared with other clients or mediated by proxies. Inspect process-linked network events and the account's organization context rather than treating a Telegram domain as proof of this Mac package.

## Signing certificates

The [official build instructions](https://github.com/TelegramMessenger/telegram-macos/blob/master/INSTALL.md) identify Telegram team ID `6N38VWS5BX` for `ru.keepcoder.Telegram`. A [deployment catalog signing requirement](https://appcatalog.cloud/apps/telegram) (Third party) associates that bundle and Team ID with **TELEGRAM MESSENGER LLP**. A [historical researcher inspection](https://dl.packetstormsecurity.net/2305-exploits/CVE-2023-26818.pdf) recorded a signature on an older App Store copy, but it does not establish the present leaf certificate subject, fingerprint, or signing chain. Verify those fields from the installed package. The App Store seller name is a publisher claim, not a current executable certificate subject.

## Company and iconography

Telegram launched in [2013](https://telegram.org/faq) and the [Mac App Store seller](https://apps.apple.com/us/app/telegram/id747648890) is Telegram Messenger LLP. Telegram's [official application index](https://telegram.org/apps) shows the current paper-plane branding and distinguishes the native Mac app from other clients. The seller and contracting legal entity should be confirmed during vendor intake; this page does not redistribute the logo.

## Analyst notes

Check the bundle identifier and signature team before applying this profile to a `Telegram` process. The service can transfer files and messages across personally owned and corporate accounts; endpoint presence alone does not identify the account owner or data classification.

## TPRM intake considerations

**Potential risk.** Cloud messaging, large file transfer, channels, bots, and user-managed accounts may move business data beyond approved retention and eDiscovery controls. Secret chat and cloud-chat behaviors differ. Confirm actual feature use and account ownership.

**Questions and evidence to request.** Identify the legal contracting party, data residency and subprocessors, encryption and key management for each message type, retention/export/deletion controls, incident-notification commitments, administrator visibility, account recovery, and SSO or mobile-device-management options. Confirm how Mac App Store releases and signatures are verified and how cached content is removed at offboarding.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No research in the reviewed six-month window was established as affecting this exact native Mac package. Reports about Telegram Desktop or malicious use of Telegram as a communications platform should not be transferred to this client without product-specific evidence.

## Sources

- [Mac App Store product identity](https://apps.apple.com/us/app/telegram/id747648890)
- [Telegram's application index](https://telegram.org/apps)
- [Native-client process, path, and bundle observation](https://github.com/overtake/TelegramSwift/issues/1400)
- [Official native-client build identity](https://github.com/TelegramMessenger/telegram-macos/blob/master/INSTALL.md)
