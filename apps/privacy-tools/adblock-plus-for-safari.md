---
title: Adblock Plus for Safari
slug: adblock-plus-for-safari
category: privacy-tools
summary: Eyeo's Mac App Store host application and Safari content blocker; the desktop browser extensions and the separate AdBlock product have different identities.
vendor: eyeo GmbH
website: https://adblockplus.org/ad-blocker-safari
updated: '2026-12-30'
updated_utc: '2026-12-30T00:07:50Z'
supported_os:
- name: macOS
  scope: Apple Mac App Store item 1432731683 is a mac-software package with bundle ID org.adblockplus.adblockplussafarimac; its Safari extensions run in the browser extension architecture.
  source: https://itunes.apple.com/lookup?id=1432731683&country=us
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Adblock Plus
      role: Native Mac host application executable; require its named Applications bundle image path because the basename is shared by other Adblock Plus products
      image_path_guard: /Applications/Adblock Plus.app/Contents/MacOS/Adblock Plus
      source: https://gitlab.com/eyeo/adblockplus/adblockplussafarimacos/-/blob/main/Adblock%20Plus%20for%20Safari.xcodeproj/project.pbxproj
      source_party: first-party
    paths:
    - value: /Applications/Adblock Plus.app/Contents/MacOS/Adblock Plus
      role: Conventional executable location combining the vendor's Adblock Plus.app target and installed bundle observation; verify on the endpoint
      source: https://gitlab.com/eyeo/adblockplus/adblockplussafarimacos/-/blob/main/Adblock%20Plus%20for%20Safari.xcodeproj/project.pbxproj
      source_party: first-party
      detect: false
    - value: /Applications/Adblock Plus.app/Contents/PlugIns/Adblock Plus Toolbar.appex
      role: Historical Safari extension path reported by a third-party pluginkit inventory; check current extensions with pluginkit
      source: https://taomm.org/vol2/pdfs/CH%2010%20Persistence%20Enumerator.pdf
      source_party: third-party
      detect: false
recent_research: []
---

# Adblock Plus for Safari

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Adblock%20Plus%20for%20Safari). Live NVD search returned no exact CPE for this Mac App Store Safari host. Broader Adblock Plus CPEs refer to other browser-specific builds and cannot establish this package's six-month CVE count.

## Application brief

[Adblock Plus for Safari](https://adblockplus.org/ad-blocker-safari) installs a macOS application that configures content blocking in Safari. The [exact Apple listing](https://apps.apple.com/us/app/adblock-plus-for-safari-abp/id1432731683) identifies eyeo GmbH, macOS-only distribution, and optional in-app purchases; [Apple's lookup API](https://itunes.apple.com/lookup?id=1432731683&country=us) gives bundle ID `org.adblockplus.adblockplussafarimac`. Its filtering can block advertisements and trackers according to the selected lists. Eyeo's [support guide](https://help.adblockplus.org/adblock-plus-help-center/what-to-do-if-you-are-seeing-ads) describes the Mac app's filter-list updates, Safari content blocker setting, and the optional Acceptable Ads setting. The separate AdBlock for Safari app and Adblock Plus browser extensions are different package identities.

## Endpoint footprint

The [first-party macOS Xcode project](https://gitlab.com/eyeo/adblockplus/adblockplussafarimacos/-/blob/main/Adblock%20Plus%20for%20Safari.xcodeproj/project.pbxproj) names the application target and product `Adblock Plus.app`, with target name `Adblock Plus` and bundle ID `org.adblockplus.adblockplussafarimac`. Its [Info.plist](https://gitlab.com/eyeo/adblockplus/adblockplussafarimacos/-/blob/main/Adblock%20Plus/Info.plist) uses `$(EXECUTABLE_NAME)`, so the target establishes the `Adblock Plus` host executable basename. An [independent macOS plugin inventory](https://taomm.org/vol2/pdfs/CH%2010%20Persistence%20Enumerator.pdf#page=12) reports `/Applications/Adblock Plus.app` and its `Adblock Plus Toolbar.appex` under `Contents/PlugIns/`, with the same `org.adblockplus.adblockplussafarimac` namespace. The generated hunt requires the full conventional host image path. Recheck the installed bundle's actual path and receipt, especially if a user moved it into a personal Applications folder.

The toolbar and content blocker extensions are Safari plug-ins; a host process hit does not prove that Safari enabled either extension or that content blocking is active. Check Safari extension state and `pluginkit` registration independently. The host application path is a scoped presence lead, while the plug-in path is context-only because the installed extension layout can change.

## Network telemetry

Filter lists can be updated and the application may communicate with eyeo services, but the reviewed sources do not tie a stable exact hostname to this macOS package. No network-domain detector is published. Observed browser requests to advertising, analytics, or allowlisted sites must not be attributed to the host application without process-aware evidence.

## Signing certificates

Apple's listing names **eyeo GmbH** as developer and the vendor's build project names the macOS bundle ID. Neither source provides the current distribution certificate subject, Team ID, serial, fingerprint, or chain for the installed App Store artifact. Verify those fields locally before signer-based attribution. The catalog therefore does not assert a certificate or signer query for this package.

## Company and iconography

[Eyeo](https://eyeo.com/company/) says it was founded in 2011 as the business behind Adblock Plus, and its [legal imprint](https://eyeo.com/imprint/) places eyeo GmbH in Cologne, Germany. Eyeo publishes the Adblock Plus brand and its Acceptable Ads program. The [Mac App Store listing](https://apps.apple.com/us/app/adblock-plus-for-safari-abp/id1432731683) shows the red ABP stop-sign mark; [AdBlock for Safari](https://apps.apple.com/us/app/adblock-for-safari/id1402042596) is a different app, despite the related corporate group and visually similar blocking vocabulary. Icon shape alone is insufficient for authentication; compare Store ID, bundle ID, developer, and code signature.

## Analyst notes

Treat the app as a Safari policy and extension inventory lead. A Mac may retain the app bundle while its Safari extensions are disabled. Filter-list choices and Acceptable Ads settings can change which network requests are blocked, so do not infer coverage from bundle presence alone. Confirm the installed version, App Store receipt, bundle ID, signature, and managed-browser policy.

## TPRM intake considerations

**Potential risk.** A Safari content blocker influences which resources load on pages, and updates to filtering rules can affect site functionality and browsing privacy. Browser extension permissions, filter-list provenance, default allowlisting, data handling, and update controls matter for managed endpoints.

**Questions and evidence to request.** Confirm the exact Mac App Store package, approved browser and device scope, extension permissions, list and rule update sources, Acceptable Ads policy, telemetry and data collection, subprocessors, data retention, software update and rollback process, incident notice, and an offboarding procedure for both the host app and Safari extensions. Request current signature and security documentation for the specific macOS package.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-30 through 2026-12-30 UTC; checked 2026-12-30T00:07:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No reviewed story published in the past six months was verified as specifically discussing this Mac App Store Safari host. General ad-blocker or browser-extension incidents require product and package verification before attribution.

## Sources

- [Apple lookup for exact App Store item, developer, and bundle ID](https://itunes.apple.com/lookup?id=1432731683&country=us) (Third party)
- [Eyeo's Adblock Plus for Safari page](https://adblockplus.org/ad-blocker-safari) (First party)
- [Eyeo's Mac/Safari support guide](https://help.adblockplus.org/adblock-plus-help-center/what-to-do-if-you-are-seeing-ads) (First party)
- [Eyeo's macOS Xcode project](https://gitlab.com/eyeo/adblockplus/adblockplussafarimacos/-/blob/main/Adblock%20Plus%20for%20Safari.xcodeproj/project.pbxproj) and [Info.plist](https://gitlab.com/eyeo/adblockplus/adblockplussafarimacos/-/blob/main/Adblock%20Plus/Info.plist) (First party; product, bundle, and executable target)
- [Independent Mac extension inventory](https://taomm.org/vol2/pdfs/CH%2010%20Persistence%20Enumerator.pdf#page=12) (Third party; historical installed bundle path)
- [Eyeo company history](https://eyeo.com/company/) and [legal imprint](https://eyeo.com/imprint/) (First party)
- [NVD Safari-host CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Adblock%20Plus%20for%20Safari) (Third party)
