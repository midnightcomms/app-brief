---
title: HP app
slug: hp-app
category: productivity
summary: HP's macOS printer setup, print, scan, device support, and account client, formerly HP Smart.
vendor: HP Inc.
website: https://www.hp.com/hp-app
chart_aliases:
- source_type: macos
  source_id: '1474276998'
  name: 'HP: Print and Support'
  identity_source: https://apps.apple.com/us/app/hp-print-and-support/id1474276998
  corroboration_source: https://www.hp.com/hp-app
  scope_note: The macOS crash report identifies App Item ID 1474276998 and the historical HP App executable.
    Current build naming and path require endpoint confirmation.
updated: '2026-12-07'
updated_utc: '2026-12-07T04:02:07Z'
supported_os:
- name: macOS
  scope: Mac App Store item 1474276998; current listing requires macOS 12.0 or later. The observed executable
    paths below are historical versions of this same item.
  source: https://apps.apple.com/us/app/hp-print-and-support/id1474276998
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: HP Smart
      role: Historical macOS executable for exact App Store item 1474276998, observed in version 13.5.0
      source: https://h30434.www3.hp.com/t5/Printer-Setup-Software-Drivers/HP-app-13-3-0-crashes-on-opening-in-macOS-Monterey-12-1/m-p/8326312/highlight/true
      source_party: third-party
    - value: HP App
      role: Historical renamed macOS executable for exact App Store item 1474276998, observed in version
        13.5.0
      source: https://h30434.www3.hp.com/t5/Printers-Archive-Read-Only/HP-App-crashes-when-Scanning-on-Monterrey-12-3/m-p/8345069
      source_party: third-party
    paths:
    - value: /Applications/HP Smart.app/Contents/MacOS/HP Smart
      role: Historical full executable path for version 13.5.0 and App Item ID 1474276998
      source: https://h30434.www3.hp.com/t5/Printer-Setup-Software-Drivers/HP-app-13-3-0-crashes-on-opening-in-macOS-Monterey-12-1/m-p/8326312/highlight/true
      source_party: third-party
    - value: /Applications/HP App.app/Contents/MacOS/HP App
      role: Historical full executable path for version 13.5.0 and App Item ID 1474276998
      source: https://h30434.www3.hp.com/t5/Printers-Archive-Read-Only/HP-App-crashes-when-Scanning-on-Monterrey-12-3/m-p/8345069
      source_party: third-party
recent_research: []
---

# HP app

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HP%20Smart%20Mac). No exact CPE was verified for HP macOS App Store item 1474276998; printer firmware, drivers, and other HP apps are excluded.

## Application brief

HP's Mac App Store listing currently titles item `1474276998` **HP: Print and Support** and says **HP Smart is now HP app**. It supports printer discovery and setup, print and scan workflows, and device help with feature availability varying by printer and region. [The listing](https://apps.apple.com/us/app/hp-print-and-support/id1474276998) is distribution metadata (Third party), while [HP's app page](https://www.hp.com/hp-app) is the vendor product reference (First party). This card covers the macOS App Store client, not Windows HP Smart, HP Print Support Application, printer drivers, or a similarly named third-party printer utility.

## Operating system support

**macOS 12.0 or later** is specified for the exact App Store item. HP advertises related apps on other platforms, but their executable and package identities are outside this card's reviewed detection scope.

## Endpoint footprint

Two [HP-hosted community crash reports](https://h30434.www3.hp.com/t5/Printer-Setup-Software-Drivers/HP-app-13-3-0-crashes-on-opening-in-macOS-Monterey-12-1/m-p/8326312/highlight/true) ([renamed variant](https://h30434.www3.hp.com/t5/Printers-Archive-Read-Only/HP-App-crashes-when-Scanning-on-Monterrey-12-3/m-p/8345069)) record **App Item ID `1474276998`**, bundle ID `com.hp.SmartMac`, executable process names `HP Smart` and `HP App`, and full executable paths `/Applications/HP Smart.app/Contents/MacOS/HP Smart` and `/Applications/HP App.app/Contents/MacOS/HP App`. These are user-supplied, historical macOS 12 reports for versions 13.5.0; the current Store version is newer. Treat a matching path as a presence lead and verify the installed App Store receipt, bundle ID, version, executable hash, and code signature. The app may be installed outside `/Applications`.

## Network telemetry

Printer discovery can use the local network; HP account features, support, and cloud-enabled functions require internet access according to [HP's product listing](https://apps.apple.com/us/app/hp-print-and-support/id1474276998). No stable remote host unique to this **macOS App Store package** was verified. DNS traffic to HP domains alone does not prove this client is installed; correlate connection events with the reviewed process and user action.

## Signing certificates

The App Store identifies **HP Inc.** as developer and the historical crash reports identify bundle `com.hp.SmartMac`, but neither establishes a specific leaf signing certificate subject, serial, or fingerprint for a current executable. Verify `codesign` on the installed build; do not treat a display publisher or a crash report as cryptographic validation.

## Company and iconography

[HP states](https://www.hp.com/us-en/newsroom/press-releases/2015/hp-inc--ushers-in-new-era-of-innovation--empowers-everyone--ever.html) that HP Inc. began operating independently in **2015** following the Hewlett-Packard split in the **United States**. The [Mac App Store listing](https://apps.apple.com/us/app/hp-print-and-support/id1474276998) displays the current HP app icon and names HP Inc. as seller. The blue HP mark and printer imagery are branding context, not proof of publisher or package identity; use the official listing for current assets.

## Analyst notes

The exact App Store item and bundle ID give stronger attribution than process name alone. The two process variants reflect product naming over time, and the listed paths are old observations. Require app receipt and signature checks before labeling a current installation. Do not merge this card with `HP-Smart Printer: Add Printer` from **Dorado Impex**, a different publisher in the Windows Store chart.

## TPRM intake considerations

**Potential risk.** The client can access print and scan content, printer configuration, local network discovery data, and HP account records. The [App Store privacy disclosure](https://apps.apple.com/us/app/hp-print-and-support/id1474276998) lists categories including user content, purchases, location, identifiers, and diagnostics, with some data potentially linked to identity; Apple has not independently verified those declarations.

**Questions and evidence to request.** Identify which printers and features require an HP account, whether print or scan data is uploaded, telemetry and advertising settings, local discovery permissions, data retention and deletion, subprocessors, regional processing, SSO/MFA support, administrative controls, update channel, incident notification, and offboarding steps. Confirm current macOS app signature and bundle identity on a managed test machine.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware story published in the six months before this review was verified for this exact macOS App Store item. HP printer, driver, and firmware advisories are separate scopes.

## Sources

- [HP app Mac App Store item 1474276998](https://apps.apple.com/us/app/hp-print-and-support/id1474276998) (Third party; product, OS, privacy, icon)
- [HP app product page](https://www.hp.com/hp-app) (First party)
- [HP Smart macOS crash report with exact App Item ID](https://h30434.www3.hp.com/t5/Printer-Setup-Software-Drivers/HP-app-13-3-0-crashes-on-opening-in-macOS-Monterey-12-1/m-p/8326312/highlight/true) (Third party; user-supplied log)
- [HP App renamed macOS crash report with exact App Item ID](https://h30434.www3.hp.com/t5/Printers-Archive-Read-Only/HP-App-crashes-when-Scanning-on-Monterrey-12-3/m-p/8345069) (Third party; user-supplied log)
- [HP Inc. independent-company announcement](https://www.hp.com/us-en/newsroom/press-releases/2015/hp-inc--ushers-in-new-era-of-innovation--empowers-everyone--ever.html) (First party)
