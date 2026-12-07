---
title: WeChat
slug: wechat
category: collaboration
summary: Tencent messaging and file-sharing client for Mac.
vendor: Tencent
website: https://www.wechat.com/
updated: '2026-12-07'
updated_utc: '2026-12-07T03:44:53Z'
supported_os:
- name: macOS
  scope: Mac App Store item 836500024 and bundle com.tencent.xinWeChat; other distributions require separate evidence.
  source: https://apps.apple.com/us/app/wechat/id836500024
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: WeChat
      role: Observed Mac product process or contained extension
      source: https://github.com/MustangYM/WeChatExtension-ForMac/issues/904
      source_party: third-party
    paths:
    - value: /Applications/WeChat.app/Contents/MacOS/WeChat
      role: Observed executable within exact Mac app bundle
      source: https://github.com/MustangYM/WeChatExtension-ForMac/issues/904
      source_party: third-party
recent_research: []
---

# WeChat

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WeChat). No exact CPE was verified for this Mac App Store product; broader brand or platform records require affected-build matching.

## Application brief

WeChat for Mac provides messaging, contacts, calling, and file exchange linked to a WeChat account. App Store ID 836500024 and bundle com.tencent.xinWeChat identify the Mac client, not the mobile app or a browser session. [Mac App Store item](https://apps.apple.com/us/app/wechat/id836500024) (third-party distribution metadata).

## Endpoint footprint

A 2021 crash report lists process WeChat, full executable path, bundle com.tencent.xinWeChat, and App Item ID 836500024 together. The incident involved a third-party extension framework; its signature error does not implicate the App Store app. [Endpoint source](https://github.com/MustangYM/WeChatExtension-ForMac/issues/904) (third-party observation). Presence hunting should pair process WeChat with /Applications/WeChat.app/Contents/MacOS/WeChat, then validate bundle com.tencent.xinWeChat, Store receipt, version, and signer.

## Operating system support

The verified app identity is macOS item [836500024](https://apps.apple.com/us/app/wechat/id836500024). This card does not infer a Windows or Linux binary from the same brand or service.

## Network telemetry

Messaging, file transfer, calling, and sign-in need service connectivity. No exact Mac-build-only hostname set was verified. Attribute traffic by process path and inspect account activity before inferring a message or file transfer.

## Signing certificates

The Store seller is known, but no current certificate subject, fingerprint, issuer, or expiration was verified for this exact executable. Inspect the installed bundle signature before signer-based policy.

## Company and iconography

Tencent was founded in Shenzhen, China in 1998. The Store seller is Tencent Mobile International Limited; its legal relationship to the Tencent group is distinct from a measured code signature. The green chat-bubble icon is shown by the Store. [Company source](https://www.tencent.com/Who%20we%20are/) (first party).

## Analyst notes

Installation, process launch, account sign-in, and product use are separate observations. Preserve exact App Store item and bundle identifiers when reconciling asset inventory; a historic crash or sample path must be checked against the current endpoint.

## TPRM intake considerations

**Potential risk.** Messages, contacts, attachments, and calls can carry business data into a consumer service; retention, identity, and cross-border handling require review.

**Questions and evidence to request.** Ask for approved account ownership, sharing policy, retention and eDiscovery, encryption claims, data location, DLP, offboarding, and incident reporting.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:44:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month article was verified as specifically assessing this exact App Store build. User diagnostics and broad vendor advisories are not attributed as product incidents without matching version and component evidence.

## Sources

- [Mac App Store product](https://apps.apple.com/us/app/wechat/id836500024) (Third party)
- [Apple lookup metadata](https://itunes.apple.com/lookup?id=836500024&country=us) (Third party)
- [Endpoint executable evidence](https://github.com/MustangYM/WeChatExtension-ForMac/issues/904) (Third party)
- [Company information](https://www.tencent.com/Who%20we%20are/) (First party)
- [NVD CPE lookup](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WeChat) (Third party)
