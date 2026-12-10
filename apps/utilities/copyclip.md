---
title: CopyClip
slug: copyclip
category: utilities
summary: FIPLAB's original macOS menu-bar clipboard history app, separate from CopyClip 2 and similarly named products.
vendor: FIPLAB Ltd
website: https://support.fiplab.com/copyclip
chart_aliases:
- source_type: macos
  source_id: '595191960'
  name: CopyClip - Clipboard History
  identity_source: https://apps.apple.com/ee/app/copyclip-clipboard-history/id595191960
  corroboration_source: https://support.fiplab.com/copyclip
  scope_note: The FIPLAB original Mac App Store title includes Clipboard History; the developer distinguishes it from CopyClip 2 and independent Store-bundle analysis identifies the original com.fiplab.clipboard.
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: macOS
  scope: Original FIPLAB Mac App Store product 595191960, bundle ID com.fiplab.clipboard; distinct from CopyClip 2 and the unrelated copyclip.app product.
  source: https://apps.apple.com/us/app/copyclip-clipboard-history/id595191960
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains:
  - value: api.fiplabcdn.com
    role: FIPLAB feedback/rating endpoint in independently inspected CopyClip 1.9.86; shared vendor infrastructure, not exclusive presence evidence
    source: https://miyashi.app/articles/macos_app_network_audit
    source_party: third-party
    detect: false
  - value: api.stathat.com
    role: Usage telemetry destination observed in an independent CopyClip 1.9.86 analysis; shared third-party service
    source: https://miyashi.app/articles/macos_app_network_audit
    source_party: third-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: CopyClipHelper
      role: Login helper observed in Mac App Store CopyClip installations; may not run when login item is disabled
      source: https://www.macuser.de/threads/imac-nach-update-sehr-langsam.930479/
      source_party: third-party
    paths:
    - value: /Applications/CopyClip.app/Contents/Library/LoginItems/CopyClipHelper.app
      role: Observed login-helper bundle under the original App Store CopyClip application
      source: https://www.macuser.de/threads/imac-nach-update-sehr-langsam.930479/
      source_party: third-party
    - value: /Applications/CopyClip.app
      role: Original FIPLAB Mac App Store application bundle confirmed in a June 2026 audit
      source: https://miyashi.app/articles/macos_app_network_audit
      source_party: third-party
recent_research:
- title: How to verify whether a macOS app sends information in the background — static analysis and dynamic capture
  url: https://miyashi.app/articles/macos_app_network_audit
  published_utc: '2026-06-20'
  scope_note: Independent inspection of the FIPLAB Mac App Store CopyClip 1.9.86 bundle found usage telemetry and feedback endpoints but did not observe clipboard contents being transmitted.
---

# CopyClip

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=CopyClip%20FIPLAB). NVD exact FIPLAB CopyClip CPE and CVE searches returned zero records on 2026-12-10. CopyClip 2 and unrelated products with the same name are excluded.

## Application brief

[CopyClip](https://apps.apple.com/us/app/copyclip-clipboard-history/id595191960) is FIPLAB's original macOS menu-bar clipboard history utility. It stores copied text for later reuse and can start at login. The [developer's version guide](https://support.fiplab.com/copyclip/which-version-of-copyclip-am-i-running) distinguishes this product from **CopyClip 2**, which has a different app identity, features, icon, and sandbox container. The [developer's current lifecycle page](https://support.fiplab.com/getting-started/discontinued-apps) says the original CopyClip has been replaced by CopyClip 2, although the original product still has a Mac App Store listing. A separate app at `copyclip.app` belongs to another publisher and is outside this brief.

## Operating system support

The reviewed original app is **macOS only**, with the [Mac App Store listing](https://apps.apple.com/us/app/copyclip-clipboard-history/id595191960) specifying macOS 10.13 or later. There is no Windows or Linux FIPLAB CopyClip client in the reviewed scope. Use bundle ID `com.fiplab.clipboard` to distinguish original CopyClip from CopyClip 2 (`com.fiplab.copyclip2`).

## Endpoint footprint

A [Mac installation inventory](https://www.macuser.de/threads/imac-nach-update-sehr-langsam.930479/) identifies the original App Store `CopyClipHelper` login item under `/Applications/CopyClip.app/Contents/Library/LoginItems/CopyClipHelper.app`. The inventory is older, so confirm its presence in the installed version; the helper need not run if login start is disabled. A [June 2026 audit](https://miyashi.app/articles/macos_app_network_audit) inspected **CopyClip.app 1.9.86**, named FIPLAB and bundle ID `com.fiplab.clipboard`, and confirmed the app bundle. FIPLAB's [data-location guidance](https://support.fiplab.com/copyclip/the-app-transmit-my-snippet-data) places clipboard history in `~/Library/Containers/com.fiplab.clipboard`. The container is sensitive data context and is not an executable indicator.

## Network telemetry

An [independent June 2026 static and dynamic inspection](https://miyashi.app/articles/macos_app_network_audit) reports usage counters to `api.stathat.com`, opt-in mailing-list traffic to `api.mailchimp.com`, and a feedback/rating view at `api.fiplabcdn.com`. The author did not observe clipboard contents in captured outbound traffic. FIPLAB's [privacy help](https://support.fiplab.com/copyclip/the-app-transmit-my-snippet-data) says copied snippets remain local. The independent report's device-UUID telemetry is still relevant to privacy review; its hosts are shared services and are **context only**, not standalone CopyClip presence detections.

## Signing certificates

The [Mac App Store](https://apps.apple.com/us/app/copyclip-clipboard-history/id595191960) names **FIPLAB Ltd** as seller. The June 2026 inspection identifies a sandboxed Store bundle, but does not publish a reusable product-scoped leaf certificate subject, serial, and fingerprint. Verify the installed package's Team ID, code signature, bundle ID, and App Store receipt before a signer rule.

## Company and iconography

[FIPLAB](https://fiplab.com/aboutus) says it started in **2009** and is based in London, **United Kingdom**; the [UK Companies House entry](https://find-and-update.company-information.service.gov.uk/company/06848544) records incorporation on 16 March 2009. The [Store listing](https://apps.apple.com/us/app/copyclip-clipboard-history/id595191960) and [version guide](https://support.fiplab.com/copyclip/which-version-of-copyclip-am-i-running) show how the original menu-bar scissors icon differs from CopyClip 2. Icons are not authoritative identity evidence.

## Analyst notes

The original CopyClip and CopyClip 2 should remain separate cards because their product IDs, bundle IDs, and lifecycle differ. `CopyClipHelper` indicates an observed product family, but an installed copy may not have a running helper. Combine the helper path, `com.fiplab.clipboard` bundle identity, local receipt, and signature. The app can capture sensitive text through the system clipboard even if snippets remain local.

## TPRM intake considerations

**Potential risk.** Clipboard history can retain passwords, tokens, personal data, and copied business documents. The [developer says](https://support.fiplab.com/copyclip/the-app-transmit-my-snippet-data) snippets remain local; the [independent audit](https://miyashi.app/articles/macos_app_network_audit) observed usage telemetry with a device UUID. The original product's replacement by CopyClip 2 raises support and patch-lifecycle questions.

**Questions and evidence to request.** Confirm whether original CopyClip is still supported, the approved version, update path, sandbox and signature, retention and clearing behavior, handling of concealed clipboard types, backup inclusion of the container, access to clipboard contents, telemetry opt-out and identifiers, and migration/deletion of historic snippets before replacing the app.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:39:55Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [How to verify whether a macOS app sends information in the background — static analysis and dynamic capture](https://miyashi.app/articles/macos_app_network_audit) (20 June 2026). The author inspected FIPLAB's Mac App Store CopyClip 1.9.86, reported usage telemetry and feedback endpoints, and did not observe clipboard payloads in outbound captures. The sample and date limit conclusions to that version.

## Sources

- [Mac App Store CopyClip](https://apps.apple.com/us/app/copyclip-clipboard-history/id595191960) (First-party distribution listing; exact product ID, seller, OS, icon; reviewed 2026-12-10 UTC)
- [FIPLAB CopyClip guide](https://support.fiplab.com/copyclip) (First party; original product and capabilities; reviewed 2026-12-10 UTC)
- [FIPLAB version distinction](https://support.fiplab.com/copyclip/which-version-of-copyclip-am-i-running) (First party; CopyClip versus CopyClip 2; reviewed 2026-12-10 UTC)
- [FIPLAB lifecycle](https://support.fiplab.com/getting-started/discontinued-apps) (First party; original app replaced; reviewed 2026-12-10 UTC)
- [FIPLAB privacy and container](https://support.fiplab.com/copyclip/the-app-transmit-my-snippet-data) (First party; clipboard data and storage; reviewed 2026-12-10 UTC)
- [Independent CopyClip network audit](https://miyashi.app/articles/macos_app_network_audit) (Third party; exact FIPLAB Store bundle, domains, 2026-06-20 research; reviewed 2026-12-10 UTC)
- [Mac App Store CopyClip helper inventory](https://www.macuser.de/threads/imac-nach-update-sehr-langsam.930479/) (Third party; observed login helper path; reviewed 2026-12-10 UTC)
- [FIPLAB history](https://fiplab.com/aboutus) (First party; founding and UK base; reviewed 2026-12-10 UTC)
- [Companies House FIPLAB Ltd](https://find-and-update.company-information.service.gov.uk/company/06848544) (Third party government register; legal incorporation; reviewed 2026-12-10 UTC)
