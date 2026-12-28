---
title: Hidden Bar
slug: hidden-bar
category: utilities
summary: macOS menu-bar organizer that collapses and reveals selected status icons.
vendor: Dwarves Foundation Company Limited
website: https://github.com/consolelabs/hidden
chart_aliases:
- source_type: macos
  source_id: '1452453066'
  name: Hidden Bar
  identity_source: https://apps.apple.com/ee/app/hidden-bar/id1452453066
  corroboration_source: https://github.com/consolelabs/hidden/blob/develop/docs/RUNBOOK.md
  scope_note: Exact macOS App Store app com.dwarvesv.minimalbar and its App Store build target; direct builds
    and Hidden Bar Revived fork have different release/signing identities.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: macOS
  scope: Exact Apple mac-software listing ID 1452453066, bundle ID com.dwarvesv.minimalbar; direct builds and
    forks are distinct packages.
  source: https://itunes.apple.com/lookup?id=1452453066&country=ee
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Hidden Bar
      role: App Store target native macOS executable; require exact application bundle image path
      source: https://github.com/consolelabs/hidden/blob/develop/docs/RUNBOOK.md
      source_party: first-party
      image_path_guard: /Applications/Hidden Bar.app/Contents/MacOS/Hidden Bar
    paths:
    - value: /Applications/Hidden Bar.app/Contents/MacOS/Hidden Bar
      role: App Store target executable path shown in project release runbook; standard Applications installation
        path, context for guarded process
      source: https://github.com/consolelabs/hidden/blob/develop/docs/RUNBOOK.md
      source_party: first-party
      detect: false
recent_research: []
---

# Hidden Bar

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Hidden+Bar). NVD search did not establish an exact CPE for the reviewed Hidden Bar product. Similar names and other editions are excluded.

## Application brief

[Hidden Bar](https://apps.apple.com/ee/app/hidden-bar/id1452453066) organizes status items in the macOS menu bar, letting a user collapse and reveal less frequently needed icons. The [project source](https://github.com/consolelabs/hidden) differentiates an App Store sandboxed target from an unsandboxed direct build with Sparkle update capability. The [release runbook](https://github.com/consolelabs/hidden/blob/develop/docs/RUNBOOK.md) names the App Store target and `com.dwarvesv.minimalbar` provisioning profile. This is a local interface utility, not a remote-access or endpoint-management agent.

## Operating system support

Apple’s [lookup metadata](https://itunes.apple.com/lookup?id=1452453066&country=ee) classifies this exact ID as **macOS software**. No Windows or Linux native client is established for this package. The direct macOS build and community forks are separate channels with different updater and signing behavior.

## Endpoint footprint

The [App Store release runbook](https://github.com/consolelabs/hidden/blob/develop/docs/RUNBOOK.md) shows the `Hidden Bar App Store` build target, the bundle ID `com.dwarvesv.minimalbar`, and its native image as `Hidden Bar.app/Contents/MacOS/Hidden Bar`. The guarded process selector uses `Hidden Bar` only when the image path is `/Applications/Hidden Bar.app/Contents/MacOS/Hidden Bar`. Confirm installed bundle ID and receipt, because a renamed or relocated bundle can change the outer path, and the `Hidden Bar Revived` fork is a different product. Login-item registration may start the app at sign-in; a process hit does not show which menu icons were hidden.

## Network telemetry

The App Store target is documented without the direct build’s Sparkle package. Mac App Store purchase and update traffic is shared Apple platform traffic. No stable, package-only remote hostname was established for a presence rule. A direct-build updater flow should not be attributed to the App Store package without bundle and distribution checks.

## Signing certificates

The [Apple listing](https://apps.apple.com/ee/app/hidden-bar/id1452453066) attributes the reviewed listing to Dwarves Foundation Company Limited, while the project [release runbook](https://github.com/consolelabs/hidden/blob/develop/docs/RUNBOOK.md) references a Mac App Store provisioning profile for the same bundle ID. Neither source establishes the installed app’s leaf signing certificate subject, issuer, serial, expiry, or SHA-256 fingerprint. Verify local code signature and App Store receipt when needed.

## Company and iconography

The [Dwarves Foundation company history](https://dwarves.foundation/about/) states the software firm was founded in **2015** in **Vietnam**. Apple’s reviewed seller label is Dwarves Foundation Company Limited; the current [open-source repository](https://github.com/consolelabs/hidden) is maintained under Console Labs, so repository maintenance and Store seller should be recorded separately until a legal publisher transition is verified. The Store listing uses Hidden Bar’s minimalist menu-bar icon; a copied icon is not package identity.

## Analyst notes

This is an interface-organization app. Package presence does not mean a user intentionally concealed a security product; menu-bar icon visibility is a local UI choice. Correlate App Store receipt, bundle ID, image path, login-item configuration, and user intent.

## TPRM intake considerations

**Potential risk.** The utility operates in the menu bar and may have login-item or accessibility-related permissions depending on build and macOS version. Hidden icons can make status tools less visible to users, while direct and App Store builds have different sandbox and update behavior.

**Questions and evidence to request.** Which distribution and bundle ID are approved? What permissions, login-item persistence, data collection and update channels are used? Ask for publisher ownership, support and vulnerability reporting, App Store receipt and signature validation, and an offboarding procedure. Determine whether hiding security or compliance status icons is permitted by endpoint policy.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:24:52Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware story was established for this exact App Store package during this review. General macOS menu-bar privacy discussions are not product-specific threat findings.

## Sources

- [Exact Apple App Store listing](https://apps.apple.com/ee/app/hidden-bar/id1452453066) (Store platform; ranked identity, seller and icon; reviewed 2026-12-28T16:23:27Z)
- [Apple lookup metadata](https://itunes.apple.com/lookup?id=1452453066&country=ee) (Store platform; mac-software classification and bundle ID; reviewed 2026-12-28T16:23:27Z)
- [Hidden Bar source repository](https://github.com/consolelabs/hidden) (First-party project source; purpose and current maintainer; reviewed 2026-12-28T16:23:27Z)
- [App Store build release runbook](https://github.com/consolelabs/hidden/blob/develop/docs/RUNBOOK.md) (First-party project source; exact bundle ID, build target, executable path and direct-build distinction; reviewed 2026-12-28T16:23:27Z)
- [Dwarves Foundation history](https://dwarves.foundation/about/) (First party for listed seller; 2015 founding and Vietnam origin; reviewed 2026-12-28T16:23:27Z)
