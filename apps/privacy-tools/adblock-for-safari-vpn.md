---
title: AdBlock for Safari & VPN
slug: adblock-for-safari-vpn
category: privacy-tools
summary: Mac Safari content blocker with an optional system VPN tunnel and subscription features.
vendor: Adblock Inc.
website: https://getadblock.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: macOS
  scope: Mac App Store item 1402042596, currently requiring macOS 14.6 or later; this card's endpoint indicators are Mac-specific.
  source: https://apps.apple.com/us/app/adblock-for-safari/id1402042596
  source_party: third-party
- name: iOS
  scope: Separate iPhone and iPad App Store application; no mobile endpoint indicators are represented in this card.
  source: https://helpcenter.getadblock.com/adblock-help-center/install-adblock
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: AdBlock
      role: Mac application process name observed in Activity Monitor guidance; verify bundle ID and signing on the endpoint
      source: https://nektony.com/how-to/disable-adblock
      source_party: third-party
    paths:
    - value: /Applications/AdBlock.app
      role: Observed Mac App Store 4.0.6 bundle; path is a bundle prefix, not a reviewed internal executable name
      source: https://www.macfreak.nl/macos-en-osx/macos-tahoe-files-willen-de-folder-niet-in/msg709455/
      source_party: third-party
recent_research: []
---

# AdBlock for Safari & VPN

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AdBlock%20for%20Safari). NVD exact searches for AdBlock for Safari, AdBlock VPN, and AdBlock Inc. returned no product CPE. Other ad blockers and VPN products are separate.

## Application brief

[AdBlock for Safari & VPN](https://helpcenter.getadblock.com/adblock-help-center/user-guide-adblock-for-safari-vpn-mac-app) installs a Mac host app and Safari content-blocking extensions. Its free browsing controls block selected ads, trackers, cookie prompts, and other page elements; a paid tier can create a system VPN configuration. The [publisher's installation guide](https://helpcenter.getadblock.com/adblock-help-center/install-adblock) distinguishes Safari extension consent from the optional VPN permission. A host-app process hit does not prove the VPN tunnel was enabled or that all traffic was routed through it.

## Operating system support

This brief covers the **macOS** App Store item [`1402042596`](https://apps.apple.com/us/app/adblock-for-safari/id1402042596), which Apple lists for macOS 14.6 or later. The publisher separately distributes an iOS application; iOS does not share Mac process or bundle paths. Browser extension variants for Chrome, Firefox, or Edge are separate deployments and should not inherit this Mac App Store detection.

## Endpoint footprint

The [Mac app removal guide](https://nektony.com/how-to/disable-adblock) identifies `AdBlock` in Activity Monitor and `/Applications/AdBlock.app` as the host bundle. A [2026 macOS inventory](https://www.macfreak.nl/macos-en-osx/macos-tahoe-files-willen-de-folder-niet-in/msg709455/) independently observes the App Store version 4.0.6 at `/Applications/AdBlock.app` and an **AdBlock VPN Tunnel** system extension. The generated Mac query uses the process with that bundle prefix; verify the exact bundle ID, code signature, and current extension state on the endpoint. Neither a Safari process nor the extension display name alone establishes this package's installation.

## Network telemetry

The publisher says enabling its paid VPN adds a macOS VPN configuration and routes traffic through the service. No stable destination hostname unique to the Mac client was verified for a presence rule. Correlate process events with macOS Network Extension or VPN configuration inventory and tenant-approved egress logs; browsing to `getadblock.com` only shows a website visit.

## Signing certificates

The App Store lists **Adblock Inc.** as developer and an independent 2026 system inventory labels the bundle as App Store software. Neither source provides the current code-signing subject, Apple Team ID, or a leaf certificate fingerprint for version 4.0.6. Validate the installed host app and VPN system extension signatures locally before applying a signer allowlist.

## Company and iconography

The [publisher's history](https://helpcenter.getadblock.com/adblock-help-center/who-made-adblock) says the AdBlock project began in **2009** with Michael Gundlach in the **United States**. The [publisher describes joining eyeo's Adblock Plus group in 2021](https://helpcenter.getadblock.com/adblock-help-center/about-the-acceptable-ads-program-and-non-intrusive-ads). The [Mac App Store listing](https://apps.apple.com/us/app/adblock-for-safari/id1402042596) shows the current AdBlock hand-in-stop-sign branding; it should not be confused with Adblock Plus, AdGuard, or similarly branded products.

## Analyst notes

The host app, Safari extension, and VPN tunnel are distinct evidence layers. Confirm whether the VPN was actually authorized and connected, what Safari permissions were granted, and whether the app's subscription is organization managed. A `AdBlock` process plus the `/Applications/AdBlock.app` bundle is a presence lead; version and code signature determine whether it is the expected App Store package.

## TPRM intake considerations

**Potential risk.** The Safari extension can influence page content and may request browsing permissions. When VPN is enabled, traffic can traverse a third-party network service and its server locations, creating data residency and logging questions. Client updates and filter-list delivery add supply-chain dependencies.

**Questions and evidence to request.** Confirm whether only Safari blocking or also VPN is approved, the publisher's legal contracting entity and eyeo relationship, Safari extension permissions, VPN tunnel mode and traffic scope, logging and retention, server countries, subprocessors, DPA and privacy terms, incident notification, filter-list provenance, patch cadence, and an offboarding procedure that removes the system extension and VPN configuration.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:20:17Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story concerning this exact Mac App Store application was verified in the past six months. Research on other ad blockers and VPN products was excluded.

## Sources

- [AdBlock Mac installation guide](https://helpcenter.getadblock.com/adblock-help-center/install-adblock) (First party; Mac components and VPN consent)
- [Mac App Store item 1402042596](https://apps.apple.com/us/app/adblock-for-safari/id1402042596) (Third party; exact ranked identity and branding)
- [Mac app process and bundle observation](https://nektony.com/how-to/disable-adblock) (Third party; historical AdBlock process and bundle)
- [2026 App Store bundle and VPN extension inventory](https://www.macfreak.nl/macos-en-osx/macos-tahoe-files-willen-de-folder-niet-in/msg709455/) (Third party; Mac path and system extension)
- [Publisher history and corporate relation](https://helpcenter.getadblock.com/adblock-help-center/who-made-adblock) (First party; project origin)
