---
title: Telegram Desktop
slug: telegram-desktop
category: collaboration
summary: Cloud messaging client with chats, channels, file transfer, and multi-device
  access.
vendor: Telegram
website: https://telegram.org/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:32:17Z'
supported_os:
- name: Windows
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://telegram.org/apps
- name: macOS
  scope: Telegram Lite Mac App Store item 946399090 is the cross-platform Telegram Desktop client; a distinct native Telegram for macOS item is 747648890.
  source: https://telegram.org/faq
  source_party: first-party
- name: Linux
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://telegram.org/apps
- name: Android
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://telegram.org/apps
- name: iOS
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://telegram.org/apps
indicators:
  binaries:
  - value: Telegram.exe
    role: Windows application process
    source: https://github.com/ScoopInstaller/Extras/blob/master/bucket/telegram.json
  paths:
  - value: C:\Program Files\WindowsApps\TelegramMessengerLLP.TelegramDesktop_
    role: Microsoft Store AppX package root prefix for Telegram Desktop
    source: https://github.com/telegramdesktop/tdesktop/issues/30953
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Telegram Lite
      role: Mac App Store Telegram Lite executable observed in a Telegram Desktop project issue; require its distinct full bundle image path.
      image_path_guard: /Applications/Telegram Lite.app/Contents/MacOS/Telegram Lite
      source: https://github.com/telegramdesktop/tdesktop/issues/28558
      source_party: third-party
    - value: Telegram
      role: Telegram Desktop 6.9.1 executable observed from the official website build; shared name, context only
      source: https://github.com/telegramdesktop/tdesktop/issues/30795
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Telegram Lite.app/Contents/MacOS/Telegram Lite
      role: Mac App Store Telegram Lite main image in a version 5.5.5 user debug log; verify current bundle ID and receipt.
      source: https://github.com/telegramdesktop/tdesktop/issues/28558
      source_party: third-party
      detect: false
    - value: /Applications/Telegram.app/Contents/MacOS/Telegram
      role: Telegram Desktop 6.9.1 website build path; can overlap the separate Telegram for macOS app
      source: https://github.com/telegramdesktop/tdesktop/issues/30795
      source_party: third-party
      detect: false
    - value: /Applications/Telegram Desktop.app/
      role: Homebrew telegram-desktop cask app destination; bundle context, internal executable unverified
      source: https://formulae.brew.sh/cask/telegram-desktop
      source_party: third-party
      detect: false
recent_research: []
---

# Telegram Desktop

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:telegram:telegram_desktop:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Telegram+Desktop). The reviewed NVD application family identifies Telegram Desktop; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[Telegram Desktop](https://telegram.org/) is cloud messaging client with chats, channels, file transfer, and multi-device access. The desktop app can synchronize cloud chats and files across devices; secret chats have different availability and behavior. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The community package manifest identifies `Telegram.exe` on Windows. [Review the source](https://github.com/ScoopInstaller/Extras/blob/master/bucket/telegram.json) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, Telegram's [official FAQ](https://telegram.org/faq) calls **Telegram Lite** the Mac App Store distribution of its multi-platform client and distinguishes it from the separate native Telegram for macOS app. The exact [Mac App Store item 946399090](https://apps.apple.com/si/app/telegram-lite/id946399090) names Telegram Lite. A [Telegram Desktop project issue with a user-supplied version 5.5.5 debug log](https://github.com/telegramdesktop/tdesktop/issues/28558) records `/Applications/Telegram Lite.app/Contents/MacOS/Telegram Lite` and the sandbox data container `~/Library/Containers/org.telegram.desktop/Data/Library/Application Support/Telegram Desktop/`. The generated macOS hunt requires the full Lite image path; confirm the current bundle identifier, App Store receipt, version, and code signature before attribution. This historical observation covers the Mac App Store edition, not every macOS Telegram Desktop download.

A separate [Telegram Desktop 6.9.1 report](https://github.com/telegramdesktop/tdesktop/issues/30795) from an official website build logs `Telegram` at `/Applications/Telegram.app/Contents/MacOS/Telegram`. The [Homebrew telegram-desktop cask](https://formulae.brew.sh/cask/telegram-desktop) instead places its app at `/Applications/Telegram Desktop.app`; its package record does not prove the inner executable path. The separate [Telegram for macOS cask](https://formulae.brew.sh/cask/telegram) also installs `Telegram.app`. Because process and default path can overlap between these two products, those non-Lite macOS entries remain context only until bundle identity or signing evidence can distinguish Telegram Desktop.

Telegram's [stable release channel](https://telegram.me/s/tgstable?after=668) (First party) links the Microsoft Store product ID. A [Telegram Desktop issue log](https://github.com/telegramdesktop/tdesktop/issues/30953) (Third party, user-submitted) records `Telegram.exe` in `C:\Program Files\WindowsApps\TelegramMessengerLLP.TelegramDesktop_6.8.2.0_x64__t4vj0pshhgkwm\`. The generated path filter uses the version-independent package-family prefix; verify the installed AppX identity and binary hash before attribution.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Telegram** brand. The [official product site](https://telegram.org/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Unmanaged cloud chats and file sharing can move company data outside approved collaboration controls. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Messages, files, contacts, channel memberships, and account identifiers. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-25 through 2026-12-25 UTC and associated with the mapped CPE family; checked 2026-12-25T16:29:28Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
