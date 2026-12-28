---
title: CleanMyMac by MacPaw
slug: cleanmymac
category: utilities
summary: macOS maintenance utility for storage cleanup, application removal, performance checks, and malware scans.
vendor: MacPaw Way Ltd
website: https://macpaw.com/cleanmymac
chart_aliases:
- source_type: macos
  source_id: '1339170533'
  name: CleanMyMac by MacPaw
  identity_source: https://apps.apple.com/us/app/cleanmymac-by-macpaw/id1339170533
  corroboration_source: https://macpaw.com/support/cleanmymac/knowledgebase/editions
  scope_note: Apple lookup names com.macpaw.CleanMyMac-mas and seller MacPaw Way Ltd, while the vendor distinguishes App Store from direct-download and Setapp editions. Main image path is inferred from vendor process and bundle-name documentation; verify current Store package locally.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 1339170533 with bundle ID com.macpaw.CleanMyMac-mas; other purchase channels can have different capabilities and paths.
  source: https://itunes.apple.com/lookup?id=1339170533&country=us
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: CleanMyMac
      role: Vendor-documented foreground process in Activity Monitor; confirm exact App Store bundle ID
      source: https://macpaw.com/support/cleanmymac/knowledgebase/collect-technical-details-for-support
      source_party: first-party
    paths:
    - value: /Applications/CleanMyMac.app/Contents/MacOS/CleanMyMac
      role: Main bundle-image path inferred from vendor app/process names and standard macOS bundle layout
      source: https://macpaw.com/support/cleanmymac/knowledgebase/allow-background-items
      source_party: first-party
recent_research:
- title: 'A recent security incident: what happened and what we''re doing'
  url: https://macpaw.com/news/security-incident-update
  published_utc: '2026-11-30'
  scope_note: MacPaw disclosed unauthorized repository access and exposure of some CleanMyMac customer email/IP data; it reported no evidence of changed application code or builds. The notice does not establish endpoint compromise.
---

# CleanMyMac by MacPaw

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=CleanMyMac). NVD returned only legacy CleanMyMac X 4.x CPEs; the exact current Mac App Store item is CleanMyMac 5.x. Do not transfer the older family without version and edition evidence.

## Application brief

[CleanMyMac](https://macpaw.com/cleanmymac) inventories storage use, removes selected junk and applications, runs maintenance tasks, and offers malware scanning. The [vendor edition guide](https://macpaw.com/support/cleanmymac/knowledgebase/editions) distinguishes Mac App Store, MacPaw Store, and Setapp channels with different billing and features. [Apple lookup](https://itunes.apple.com/lookup?id=1339170533&country=us) identifies exact App Store item `1339170533`, bundle `com.macpaw.CleanMyMac-mas`, seller MacPaw Way Ltd, and the current macOS minimum. The charted item is this Store edition, not every CleanMyMac installer.

## Operating system support

This is a **macOS** host application. The current [Apple item](https://itunes.apple.com/lookup?id=1339170533&country=us) requires macOS 11 or later. Windows and Linux are not supported host OS for this charted product; CleanMyMac's ability to inspect or remove files does not change that.

## Endpoint footprint

The [vendor troubleshooting guide](https://macpaw.com/support/cleanmymac/knowledgebase/collect-technical-details-for-support) instructs analysts to sample the `CleanMyMac` process in Activity Monitor. A [vendor background-item guide](https://macpaw.com/support/cleanmymac/knowledgebase/allow-background-items) names `CleanMyMac.app`, and the [download guide](https://macpaw.com/download/cleanmymac) places that bundle in Applications. Together these support a derived `/Applications/CleanMyMac.app/Contents/MacOS/CleanMyMac` selector; the current Store binary path has not been sampled directly, so verify its `Info.plist` and signature. A [third-party Store receipt/data observation](https://purgy.app/blog/uninstall-cleanmymac-mac) also records `~/Library/Containers/com.macpaw.CleanMyMac-mas`, but the reported receipt was an older CleanMyMac X version and is context only.

## Network telemetry

Product updates, license status, malware-definition services, and vendor support may generate traffic, but no exclusive endpoint hostname was verified. Attribute flows using process, bundle ID, destination purpose, and configured features. A visit to the MacPaw website does not prove an installed Store app.

## Signing certificates

Apple lists **MacPaw Way Ltd** as seller, but no current Mac App Store signing leaf, Team ID, or fingerprint was sampled. Check the installed `com.macpaw.CleanMyMac-mas` signature and app version before creating signer detections.

## Company and iconography

The [MacPaw company page](https://macpaw.com/about) says Oleksandr Kosovan founded MacPaw in **2008** in **Kyiv, Ukraine**; MacPaw Way Ltd is the Apple seller for this item. The vendor page shows the current multicolor CleanMyMac utility icon. That icon is a visual aid only and cannot distinguish an official Store installation from a copied app bundle.

## Analyst notes

Cleanup can remove logs, caches, browser data, and application leftovers, affecting forensic retention and development workflows. Review the chosen scan/removal categories, user request, privileges, bundle ID, update channel, and backup state. The Store edition's sandbox and features can differ from direct download, so do not assume the same background components.

## TPRM intake considerations

**Potential risk.** Broad filesystem access and cleanup can delete business records or logs; optional malware scans may inspect sensitive files. A [November 2026 vendor incident](https://macpaw.com/news/security-incident-update) exposed some CleanMyMac customer email and IP information after an internal build-tool access key was stolen, according to MacPaw.

**Questions and evidence to request.** Confirm filesystem permissions, approved cleanup scope, backup/restore safeguards, telemetry and data handling, malware-definition sources, privileged helper controls, app signing, update channel, incident notification, vendor dependency review, data retention, and offboarding. Ask what customer data was affected by the disclosed incident and what controls changed.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:24:59Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [A recent security incident: what happened and what we're doing](https://macpaw.com/news/security-incident-update) — MacPaw, 2026-11-30. The vendor reported that a malicious third-party library stole an access key from one build machine, allowing unauthorized downloads of internal repositories. Some CleanMyMac customer email and IP data were accessed; MacPaw said it found no sign of changed app code or builds. This is vendor security context, not evidence of compromised Store binaries on endpoints.

## Sources

- [CleanMyMac product and capabilities](https://macpaw.com/cleanmymac) (First party; reviewed 2026-12-28 UTC)
- [Vendor channel and edition differences](https://macpaw.com/support/cleanmymac/knowledgebase/editions) (First party; reviewed 2026-12-28 UTC)
- [Apple exact Mac App Store bundle lookup](https://itunes.apple.com/lookup?id=1339170533&country=us) (Third party; reviewed 2026-12-28 UTC)
- [Vendor process name in Activity Monitor](https://macpaw.com/support/cleanmymac/knowledgebase/collect-technical-details-for-support) (First party; reviewed 2026-12-28 UTC)
- [Vendor app bundle name](https://macpaw.com/support/cleanmymac/knowledgebase/allow-background-items) (First party; reviewed 2026-12-28 UTC)
- [MacPaw company history](https://macpaw.com/about) (First party; reviewed 2026-12-28 UTC)
- [MacPaw November 2026 security incident](https://macpaw.com/news/security-incident-update) (First party; product-related customer scope; reviewed 2026-12-28 UTC)
