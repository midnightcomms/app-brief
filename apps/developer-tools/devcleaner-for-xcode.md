---
title: DevCleaner for Xcode
slug: devcleaner-for-xcode
category: developer-tools
summary: macOS utility for reviewing and deleting Xcode derived data, archives, device support, and other development
  caches.
vendor: Konrad Kolakowski
website: https://github.com/vashpan/xcode-dev-cleaner
chart_aliases:
- source_type: macos
  source_id: '1388020431'
  name: DevCleaner for Xcode
  identity_source: https://apps.apple.com/cy/app/devcleaner-for-xcode/id1388020431
  corroboration_source: https://github.com/vashpan/xcode-dev-cleaner/blob/master/README.md
  scope_note: Exact Mac App Store product 1388020431, bundle ID com.oneminutegames.XcodeCleaner and DevCleaner
    app target; other cleanup tools and independently built copies are separate.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: macOS
  scope: Exact Apple mac-software listing and upstream DevCleaner app target; product requires Xcode cache
    directories and is not a Windows/Linux client.
  source: https://itunes.apple.com/lookup?id=1388020431&country=cy
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: DevCleaner
      role: Project app target native executable; require path inside exact DevCleaner.app bundle
      source: https://github.com/vashpan/xcode-dev-cleaner/blob/master/DevCleaner.xcodeproj/project.pbxproj
      source_party: first-party
      image_path_guard: /Applications/DevCleaner.app/Contents/MacOS/DevCleaner
    paths:
    - value: /Applications/DevCleaner.app/Contents/MacOS/DevCleaner
      role: Xcode project DevCleaner.app target with PRODUCT_NAME=$(TARGET_NAME), placed under standard Applications
        root; guarded-image context
      source: https://github.com/vashpan/xcode-dev-cleaner/blob/master/DevCleaner.xcodeproj/project.pbxproj
      source_party: first-party
      detect: false
recent_research: []
---

# DevCleaner for Xcode

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=DevCleaner+for+Xcode). NVD search did not establish an exact CPE for the reviewed DevCleaner for Xcode product. Similar names and other editions are excluded.

## Application brief

The [developer README](https://github.com/vashpan/xcode-dev-cleaner/blob/master/README.md) says DevCleaner inspects Xcode-generated material, including device support symbols, archives, DerivedData, documentation caches and simulator data, so users can reclaim disk space. The developer warns that it depends on undocumented Xcode directory structures and recommends backup before deleting files. The README links the exact [Mac App Store ID](https://apps.apple.com/cy/app/devcleaner-for-xcode/id1388020431), establishing the ranked product rather than a similarly named cleaner. The App Store also describes an optional command-line helper; its package-specific executable path was not established and is not used as a detector.

## Operating system support

Apple’s [lookup metadata](https://itunes.apple.com/lookup?id=1388020431&country=cy) classifies this product as **macOS software**. Its purpose depends on local Xcode data; no matching Windows or Linux application is established.

## Endpoint footprint

The upstream [Xcode project](https://github.com/vashpan/xcode-dev-cleaner/blob/master/DevCleaner.xcodeproj/project.pbxproj) declares bundle ID `com.oneminutegames.XcodeCleaner`, a `DevCleaner.app` product and target name `DevCleaner`, with `PRODUCT_NAME` set from the target name. Apple documents `CFBundleExecutable` as the app’s main image name. The guarded selector looks for process `DevCleaner` at `/Applications/DevCleaner.app/Contents/MacOS/DevCleaner`. That is a standard-install image derivation from the exact project target, not an observed image on every Mac; confirm bundle ID, receipt and image path locally. A relocated or renamed app bundle can move the outer path.

## Network telemetry

The reviewed cleaning function operates on local Xcode files. App Store updates, crash reporting, and project links may use shared Apple or user-configured services; no product-specific hostname was verified as a presence indicator. A network hit alone cannot establish installation or deletion activity.

## Signing certificates

The [App Store listing](https://apps.apple.com/cy/app/devcleaner-for-xcode/id1388020431) gives a developer name and the [project file](https://github.com/vashpan/xcode-dev-cleaner/blob/master/DevCleaner.xcodeproj/project.pbxproj) identifies a bundle ID, but neither establishes the installed app’s leaf signing certificate subject, issuer, serial, expiry or fingerprint. Verify local code signature and App Store receipt if needed.

## Company and iconography

The [Apple lookup](https://itunes.apple.com/lookup?id=1388020431&country=cy) lists **Konrad Kolakowski** as seller and the storefront labels the developer One Minute Games. The [project repository](https://github.com/vashpan/xcode-dev-cleaner/blob/master/README.md) is attributed to the `vashpan` maintainer; these are product attribution clues, not independent evidence of a registered company, founding year or origin country. Those organization facts remain unestablished. The Store uses DevCleaner’s Xcode-cleanup iconography; it is a visual cue only.

## Analyst notes

An app process hit does not show which Xcode cache or archive was deleted. Combine app launch, file deletions, user action, backup status and installed Xcode version. Avoid equating a generic cache cleaner with this bundle.

## TPRM intake considerations

**Potential risk.** Clearing archives, device symbols, DerivedData or simulator state can remove evidence needed for crash symbolication, release reproducibility or ongoing development. The developer explicitly notes reliance on undocumented Xcode paths, which can change. Files may also contain proprietary source-derived artifacts.

**Questions and evidence to request.** Which directories may be cleaned, and are archives protected or backed up? Who can trigger manual or command-line deletion? What approval, logging, retention and restore controls exist? Request package signer and receipt validation, developer identity, update policy, support and vulnerability contact, and testing against the organization’s Xcode versions.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:28:46Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month product-specific threat or malware story was established for this exact App Store utility during review. The developer’s Xcode-layout warning is an operational risk note rather than a security advisory.

## Sources

- [Exact App Store listing](https://apps.apple.com/cy/app/devcleaner-for-xcode/id1388020431) (Store platform; ranked product identity, seller and icon; reviewed 2026-12-28T16:24:44Z)
- [Apple lookup metadata](https://itunes.apple.com/lookup?id=1388020431&country=cy) (Store platform; mac-software classification and bundle ID; reviewed 2026-12-28T16:24:44Z)
- [Developer README](https://github.com/vashpan/xcode-dev-cleaner/blob/master/README.md) (First party; exact App Store ID, function and deletion caveat; reviewed 2026-12-28T16:24:44Z)
- [Upstream Xcode project](https://github.com/vashpan/xcode-dev-cleaner/blob/master/DevCleaner.xcodeproj/project.pbxproj) (First party; bundle ID, app product and target name; reviewed 2026-12-28T16:24:44Z)
- [Apple CFBundleExecutable reference](https://developer.apple.com/documentation/bundleresources/information-property-list/cfbundleexecutable) (First-party platform documentation; executable-name meaning in app bundle; reviewed 2026-12-28T16:24:44Z)
