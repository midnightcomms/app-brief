---
title: RunCat Neo
slug: runcat-neo
category: system-monitoring
summary: Native Mac menu bar monitor that animates CPU load and displays system and user supplied metrics.
vendor: Takuto Nakamura
website: https://runcat-dev.github.io/RunCatNeo/
updated: '2026-12-15'
updated_utc: '2026-12-15T20:42:17Z'
supported_os:
- name: macOS
  scope: Mac App Store item 6757801838; first-party RunCatNeo Xcode target and bundle com.kyome.Neo.RunCat. Requires macOS 26 or later.
  source: https://github.com/runcat-dev/RunCatNeo/blob/main/README.md
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: RunCatNeo
      role: First-party Xcode target and product name. Confirm the running Store receipt and signature before attributing a process hit.
      source: https://raw.githubusercontent.com/runcat-dev/RunCatNeo/main/RunCatNeo.xcodeproj/project.pbxproj
      source_party: first-party
    paths:
    - value: /Applications/RunCat Neo.app/Contents/MacOS/RunCatNeo
      role: Homebrew cask destination combined with the first-party product executable; this exact installation path is not independently observed for the App Store distribution.
      source: https://formulae.brew.sh/cask/runcat-neo
      source_party: third-party
recent_research: []
---

# RunCat Neo

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RunCat%20Neo). No exact RunCat Neo Mac application CPE was verified; original RunCat and other similarly named products are excluded.

## Application brief

[RunCat Neo](https://github.com/runcat-dev/RunCatNeo/blob/main/README.md) is a Swift Mac menu bar utility that changes a runner animation according to CPU load. Its dashboard displays CPU, memory, storage, battery, and network metrics. Users can add runners and custom metric cards backed by local JSON files. The first-party project explicitly links [Mac App Store item 6757801838](https://apps.apple.com/us/app/runcat-neo/id6757801838) and its Xcode target defines product `RunCatNeo.app` and bundle `com.kyome.Neo.RunCat`. The older RunCat application is a separate package.

## Operating system support

The reviewed item is [Mac-only and requires macOS 26 or later](https://apps.apple.com/us/app/runcat-neo/id6757801838). The developer's [README](https://github.com/runcat-dev/RunCatNeo/blob/main/README.md) explicitly excludes a Windows version of this project. Do not attribute another product in the RunCat family to this Mac App Store ID.

## Endpoint footprint

The [first-party Xcode project](https://raw.githubusercontent.com/runcat-dev/RunCatNeo/main/RunCatNeo.xcodeproj/project.pbxproj) names `RunCatNeo` as its application target and product, with bundle ID `com.kyome.Neo.RunCat`. Its build output is `RunCatNeo.app`, so `RunCatNeo` is the product-scoped process lead. [Homebrew's cask](https://formulae.brew.sh/cask/runcat-neo) maps that app bundle to `/Applications/RunCat Neo.app`; the resulting executable path `/Applications/RunCat Neo.app/Contents/MacOS/RunCatNeo` is a distribution-specific hunt lead. The App Store may choose a different on-disk bundle name. Confirm the installed bundle ID, App Store receipt, image path, version, and live signature before treating a path match as the ranked package. No helper process or user-data path is asserted.

## Network telemetry

The utility displays network measurements and can show custom metrics from user-selected local JSON files. Those displayed network values describe system activity, not necessarily traffic from RunCat Neo. The project enables outgoing network connections in its [release build settings](https://raw.githubusercontent.com/runcat-dev/RunCatNeo/main/RunCatNeo.xcodeproj/project.pbxproj), but no stable, product-specific hostname or IP address was verified for a detection. Correlate any process-linked connection with the feature used and the destination; no domain rule is generated from this profile.

## Signing certificates

The [Xcode project](https://raw.githubusercontent.com/runcat-dev/RunCatNeo/main/RunCatNeo.xcodeproj/project.pbxproj) declares development Team ID `VJ5N2X84K8`; the [Store seller](https://apps.apple.com/us/app/runcat-neo/id6757801838) is **Takuto Nakamura**. The project setting is not a measured certificate on the distributed App Store build. No current leaf subject, issuer, fingerprint, or chain was independently verified. Capture the signature from a known-good installed bundle before using signer-based policy.

## Company and iconography

The publisher is the individual developer **Takuto Nakamura**, as identified by the [App Store listing](https://apps.apple.com/us/app/runcat-neo/id6757801838). The Store's version history starts in July 2026; that is a product release date, not an organization founding date. The developer's country of origin and any incorporated entity were not established. The [product page](https://runcat-dev.github.io/RunCatNeo/) and Store art use the running cat motif, matching the animated menu bar indicator. The icon is a visual aid rather than an installation identifier.

## Analyst notes

Distinguish the App Store item from the older RunCat and the separate Homebrew/GitHub release channels. The documented bundle and process make a useful presence lead, while the path is scoped to the cask mapping and must be checked against the actual Store receipt on a managed Mac.

## TPRM intake considerations

**Potential risk.** RunCat Neo can display local system measurements, read user-selected metric files, and import runner assets. Those functions are relevant to workstation monitoring, local file access, and the provenance of imported content. Its Mac sandbox and hardened runtime are declared in the [release build settings](https://raw.githubusercontent.com/runcat-dev/RunCatNeo/main/RunCatNeo.xcodeproj/project.pbxproj), but the shipped build was not tested here.

**Questions and evidence to request.** Confirm the contracting party, release and update channel, current code-signing identity, custom metric file scope, imported ZIP validation, network destinations, telemetry and retention, incident reporting, and any support or payment processing for optional in-app purchases. Review the current [Store privacy declaration](https://apps.apple.com/us/app/runcat-neo/id6757801838) as a developer statement rather than independently verified behavior.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-15 through 2026-12-15 UTC; checked 2026-12-15T20:42:17Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware research article was verified as assessing this exact RunCat Neo package as of the review UTC time.

## Sources

- [First-party project and App Store identity](https://github.com/runcat-dev/RunCatNeo/blob/main/README.md) (First party; exact ID and functionality)
- [First-party Xcode project](https://raw.githubusercontent.com/runcat-dev/RunCatNeo/main/RunCatNeo.xcodeproj/project.pbxproj) (First party; target, product, bundle ID, declared Team ID and build settings)
- [Mac App Store item 6757801838](https://apps.apple.com/us/app/runcat-neo/id6757801838) (Third party; OS, seller, product history and icon)
- [Homebrew cask](https://formulae.brew.sh/cask/runcat-neo) (Third party; alternate distribution path)
- [NVD CPE keyword search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RunCat%20Neo) (Third party; CPE review target)
