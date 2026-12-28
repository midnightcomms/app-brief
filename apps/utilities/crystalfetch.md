---
title: CrystalFetch ISO Downloader
slug: crystalfetch
category: utilities
summary: macOS utility that downloads Windows installation components and assembles installer ISO images for virtual machines.
vendor: Turing Software LLC
website: https://github.com/TuringSoftware/CrystalFetch
chart_aliases:
- source_type: macos
  source_id: '6454431289'
  name: CrystalFetch ISO Downloader
  identity_source: https://apps.apple.com/bg/app/crystalfetch-iso-downloader/id6454431289
  corroboration_source: https://github.com/TuringSoftware/CrystalFetch/blob/main/CrystalFetch.xcodeproj/project.pbxproj
  scope_note: Apple lookup reports llc.turing.CrystalFetch, matching the first-party Xcode target. The main image path is derived from the target/product name and standard macOS bundle layout; confirm on an installed App Store copy.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 6454431289 with bundle ID llc.turing.CrystalFetch; this card does not describe Windows software created by the tool.
  source: https://itunes.apple.com/lookup?id=6454431289&country=bg
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: CrystalFetch
      role: Main Xcode product/target executable for the matching Mac App Store bundle ID
      source: https://github.com/TuringSoftware/CrystalFetch/blob/main/CrystalFetch.xcodeproj/project.pbxproj
      source_party: first-party
    paths:
    - value: /Applications/CrystalFetch.app/Contents/MacOS/CrystalFetch
      role: macOS bundle image path derived from first-party Xcode product name and matching Apple bundle ID
      source: https://github.com/TuringSoftware/CrystalFetch/blob/main/CrystalFetch.xcodeproj/project.pbxproj
      source_party: first-party
recent_research: []
---

# CrystalFetch ISO Downloader

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=CrystalFetch). NVD search did not establish an exact CPE for the reviewed CrystalFetch ISO Downloader product. Similar names and other editions are excluded.

## Application brief

[CrystalFetch](https://github.com/TuringSoftware/CrystalFetch) is a macOS graphical utility for preparing Windows 11 installer ISO images from downloaded update files. The project says the resulting ISO can be used with UTM or another VM platform and that the app is unaffiliated with Microsoft. It invokes bundled conversion tools during image assembly. The [exact Mac App Store lookup](https://itunes.apple.com/lookup?id=6454431289&country=bg) classifies item `6454431289` as macOS software with bundle ID `llc.turing.CrystalFetch`; the [first-party Xcode project](https://github.com/TuringSoftware/CrystalFetch/blob/main/CrystalFetch.xcodeproj/project.pbxproj) declares that same ID for its CrystalFetch target.

## Operating system support

The reviewed distribution is a **macOS** desktop application. Windows is the OS image it downloads and assembles, not a host OS supported by this app. The macOS minimum and architecture should be taken from the current App Store listing when deploying, because Xcode project settings can change independently of a published package.

## Endpoint footprint

The [Xcode project](https://github.com/TuringSoftware/CrystalFetch/blob/main/CrystalFetch.xcodeproj/project.pbxproj) sets the main target name and `PRODUCT_NAME` to `CrystalFetch`, with bundle ID `llc.turing.CrystalFetch`. In standard macOS bundle layout, that yields `/Applications/CrystalFetch.app/Contents/MacOS/CrystalFetch`. This image path is a build-rule derivation linked to the exact App Store bundle ID, not a sampled installed-file observation. The project also bundles tools such as `chntpw` and `mkisofs`; a [crash report in its own issue tracker](https://github.com/TuringSoftware/CrystalFetch/issues/10) observed `chntpw` under `/Applications/CrystalFetch.app/Contents/MacOS/`, but helper execution alone is not a reliable CrystalFetch installation selector. Check bundle ID and signer when attributing the main process.

## Network telemetry

The [project README](https://github.com/TuringSoftware/CrystalFetch) states that the app retrieves Windows installation content through UUPDump APIs and conversion scripts. The [Info.plist](https://github.com/TuringSoftware/CrystalFetch/blob/main/Source/CrystalFetch-Info.plist) lists delivery exceptions for `dl.delivery.mp.microsoft.com` and `tlu.dl.delivery.mp.microsoft.com`; those Microsoft hosts are shared infrastructure, so they are context only and no domain-only presence detection is emitted.

## Signing certificates

The Mac App Store listing names **Turing Software LLC** as seller, while the project Xcode files describe signing configuration. Neither proves the certificate subject or leaf fingerprint of the installed App Store build. Validate the installed app's code signature and bundle ID before creating a signer rule.

## Company and iconography

The Apple listing identifies Turing Software LLC as publisher, but this review did not establish its legal founding year or country. The [project repository](https://github.com/TuringSoftware/CrystalFetch) shows a faceted crystal icon and screenshot. Its visual identity should not be confused with Microsoft branding or with the Windows image it creates.

## Analyst notes

Large Windows update downloads, temporary archives, and ISO output can be expected during authorized VM setup, while the same artifacts could be mistaken for unusual software distribution. Inspect user request, output ISO path, download source, bundle ID, signature, and VM deployment context. A Microsoft CDN connection by itself is not an installation signal for CrystalFetch.

## TPRM intake considerations

**Potential risk.** CrystalFetch downloads and transforms OS installation files and runs conversion helpers. Its output may be installed into VMs that later handle business data. UUPDump dependencies and the update channel need provenance review.

**Questions and evidence to request.** Confirm approved VM use, Microsoft licensing, permitted Windows image sources, temporary file retention, bundled helper provenance, update and signing controls, network egress, vulnerability reporting, and the owner responsible for patching both the app and resulting VMs.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:15:46Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story published in the six months before this review was verified for the official CrystalFetch Mac App Store package.

## Sources

- [First-party CrystalFetch project and icon](https://github.com/TuringSoftware/CrystalFetch) (First party; reviewed 2026-12-28 UTC)
- [First-party Xcode product and bundle identity](https://github.com/TuringSoftware/CrystalFetch/blob/main/CrystalFetch.xcodeproj/project.pbxproj) (First party; reviewed 2026-12-28 UTC)
- [First-party network exception list](https://github.com/TuringSoftware/CrystalFetch/blob/main/Source/CrystalFetch-Info.plist) (First party; reviewed 2026-12-28 UTC)
- [Apple lookup for exact Mac App Store ID and bundle](https://itunes.apple.com/lookup?id=6454431289&country=bg) (Third party; reviewed 2026-12-28 UTC)
- [Project issue with bundled helper path](https://github.com/TuringSoftware/CrystalFetch/issues/10) (Third party observation; reviewed 2026-12-28 UTC)
