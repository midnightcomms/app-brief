---
title: LINE
slug: line
category: collaboration
summary: LINE's native Mac client for messaging, calls, screen sharing, and file exchange.
vendor: LINE Corporation
website: https://line.me/en/
updated: '2026-12-15'
updated_utc: '2026-12-15T20:04:59Z'
supported_os:
- name: macOS
  scope: Mac App Store item 539883307; historical package observations need current receipt and signature confirmation.
  source: https://apps.apple.com/jp/app/line/id539883307
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: LINE
      role: Mac process observed under the official App Store-distributed LINE.app bundle; broad name, so pair with exact image path and receipt.
      source: https://qiita.com/kaizen_nagoya/items/98e0b60984ceb7bf8507
      source_party: third-party
    paths:
    - value: /Applications/LINE.app/Contents/MacOS/LINE
      role: Full executable path from a historical Mac process list; item 539883307 was independently paired with LINE.app in an App Store receipt inventory.
      source: https://qiita.com/kaizen_nagoya/items/98e0b60984ceb7bf8507
      source_party: third-party
recent_research:
- title: '“Help Me Vote” Messages Exposed as Phishing Traps! Criminal Investigation Bureau Prevents LINE Account Takeovers at the Source, Reducing Monthly Cases by Over 90%'
  url: https://www.cib.npa.gov.tw/en/app/news/view?id=18935&module=news&serno=c9b8346f-9fbd-4c67-a6d5-410dcf352ffd
  published_utc: '2026-08-19'
  scope_note: Taiwan police describe LINE account takeover through phishing links and verification-code theft. This is account-level risk, not a Mac client vulnerability.
---

# LINE

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LINE%20Messenger). The NVD LINE Messenger query returned no CPE for Mac App Store item 539883307; similarly named products and LINE service incidents are excluded.

## Application brief

[LINE](https://line.me/en/) provides chats, voice and video calls, screen sharing, and file exchange across devices. This brief concerns [Mac App Store item 539883307](https://apps.apple.com/jp/app/line/id539883307), whose seller is LINE Corporation. LINE's [official PC guide](https://guide.line.me/ja/signup/pc-line.html) directs Mac users through the Mac App Store, while its [help center](https://help.line.me/line/mac/?contentId=50001182) describes sign-in with an account established on a main device. Browser and Windows editions are separate presence questions.

## Endpoint footprint

A [Mac App Store receipt inventory](https://qiita.com/tomoyamachi/items/3d3c7d9121d81ac5f0b8) pairs item `539883307` with `LINE.app`. A separate [Mac process list](https://qiita.com/kaizen_nagoya/items/98e0b60984ceb7bf8507) observes `LINE` at `/Applications/LINE.app/Contents/MacOS/LINE`. Both observations are historical and from different hosts, so the pair supports a presence lead rather than proof of a current Store build. Confirm the current App Store receipt, bundle identifier, version, signature, and hash before attributing the process to this exact product.

## Network telemetry

Chats, calls, file transfer, and account verification require service connectivity. The reviewed sources do not establish Mac-client-exclusive domains or IP ranges. A LINE service connection can also arise from a phone, browser, or other desktop client; use process-linked network events and account activity for attribution.

## Signing certificates

The Mac App Store identifies **LINE Corporation** as seller, but a sampled current signing certificate subject, Team ID, fingerprint, and chain for `/Applications/LINE.app/Contents/MacOS/LINE` were not verified. Verify the installed bundle's signature before creating a signer-only hunt or allow rule.

## Company and iconography

[LY Corporation's history](https://www.lycorp.co.jp/en/company/history/line/) traces LINE Corporation's predecessor, Hangame Japan Corporation, to **2000 in Japan**. The LINE service launched in 2011; the company adopted the LINE Corporation name in 2013 and later joined the LY Corporation reorganization. The [Mac App Store listing](https://apps.apple.com/jp/app/line/id539883307) retains the LINE Corporation seller name and displays its green speech-bubble wordmark. The seller, predecessor, and current group should be reconciled separately during vendor intake.

## Analyst notes

`LINE` is a short and potentially ambiguous executable name. Use the full path and Store receipt to resolve a hit. Historical snapshots do not establish current helper processes, data directories, or certificate details, and a signed-in account is separate from package installation.

## TPRM intake considerations

**Potential risk.** Personal messaging and calls can move business conversations, attachments, contact lists, and screen content into a consumer communications service with limited organization control. Account takeover can expose existing conversations and trusted contacts.

**Questions and evidence to request.** Confirm the current contracting entity, data location and subprocessors, encryption and key management, account recovery, retention and deletion, administrative controls, incident notification, allowed file types, and corporate-device policy. Verify Mac App Store deployment and receipt controls as well as offboarding of local chat caches and sessions.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-15 through 2026-12-15 UTC; checked 2026-12-15T20:04:31Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [“Help Me Vote” Messages Exposed as Phishing Traps! Criminal Investigation Bureau Prevents LINE Account Takeovers at the Source, Reducing Monthly Cases by Over 90%](https://www.cib.npa.gov.tw/en/app/news/view?id=18935&module=news&serno=c9b8346f-9fbd-4c67-a6d5-410dcf352ffd) (Taiwan Criminal Investigation Bureau, 19 August 2026). The report covers phishing links and stolen verification codes affecting LINE accounts; it does not identify a flaw in the Mac App Store binary.

## Sources

- [Mac App Store item 539883307](https://apps.apple.com/jp/app/line/id539883307) (Third party; exact product identity, supported OS, seller, icon)
- [Apple product lookup](https://itunes.apple.com/lookup?id=539883307&country=jp) (Third party; mac-software classification)
- [Official LINE PC installation guide](https://guide.line.me/ja/signup/pc-line.html) (First party; Mac App Store distribution)
- [Official LINE PC help](https://help.line.me/line/mac/?contentId=50001182) (First party; account and client use)
- [App Store receipt inventory](https://qiita.com/tomoyamachi/items/3d3c7d9121d81ac5f0b8) (Third party; item ID and app bundle name)
- [Mac process observation](https://qiita.com/kaizen_nagoya/items/98e0b60984ceb7bf8507) (Third party; executable and path)
- [LINE corporate history](https://www.lycorp.co.jp/en/company/history/line/) (First party; publisher lineage and country)
- [Taiwan police LINE phishing report](https://www.cib.npa.gov.tw/en/app/news/view?id=18935&module=news&serno=c9b8346f-9fbd-4c67-a6d5-410dcf352ffd) (Third party; account-level threat scope)
