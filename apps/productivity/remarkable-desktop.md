---
title: reMarkable desktop
slug: remarkable-desktop
category: productivity
summary: Companion desktop client for syncing, organizing, importing, and exporting notebooks from reMarkable paper tablets.
vendor: reMarkable AS
website: https://remarkable.com/
chart_aliases:
- source_type: macos
  source_id: '1276493162'
  name: reMarkable desktop
  identity_source: https://apps.apple.com/be/app/remarkable-desktop/id1276493162
  corroboration_source: https://support.remarkable.com/s/article/Desktop-app
  scope_note: Apple lookup reports bundle ID com.remarkable.desktop and seller reMarkable AS. An inspected older bundle with the same ID has CFBundleExecutable reMarkable; verify the current Mac App Store installation and signer.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 1276493162, current Apple listing minimum macOS 13.0; bundle ID com.remarkable.desktop.
  source: https://itunes.apple.com/lookup?id=1276493162&country=us
  source_party: third-party
- name: Windows
  scope: Separate desktop client documented by the vendor; no Windows process or installation path reviewed in this Mac-focused card.
  source: https://support.remarkable.com/s/article/Desktop-app
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: reMarkable
      role: Main Mach-O image named by inspected CFBundleExecutable for the exact Apple bundle ID
      source: https://doesitarm.com/app/remarkable
      source_party: third-party
    paths:
    - value: /Applications/reMarkable.app/Contents/MacOS/reMarkable
      role: Mac image path explicitly named in a third-party integration for the same desktop app
      source: https://github.com/NohamR/RMHook/blob/main/scripts/build.sh
      source_party: third-party
recent_research: []
---

# reMarkable desktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=reMarkable+desktop). NVD search did not establish an exact CPE for the reviewed reMarkable desktop product. Similar names and other editions are excluded.

## Application brief

The [reMarkable desktop app](https://support.remarkable.com/s/article/Desktop-app) lets a user access, organize, import, export, and edit supported notebook content linked to a reMarkable account and paper tablet. Sync can place personal notes and business documents on the local computer and in the vendor service. [Apple lookup](https://itunes.apple.com/lookup?id=1276493162&country=us) identifies the exact Mac App Store item `1276493162` as `com.remarkable.desktop`, sold by reMarkable AS. Pairing the app with an account and tablet is separate from installing the Mac package.

## Operating system support

The [vendor help page](https://support.remarkable.com/s/article/Desktop-app) supports Windows PC and Mac desktop clients. The reviewed Mac App Store version currently requires macOS 13.0. Windows installation and package evidence are outside this card; no Windows detector is generated.

## Endpoint footprint

A [third-party inspected app bundle](https://doesitarm.com/app/remarkable) with bundle ID `com.remarkable.desktop` records `CFBundleExecutable` as `reMarkable`. The matching [Apple lookup](https://itunes.apple.com/lookup?id=1276493162&country=us) ties that ID to this chart item. A separate [third-party integration script](https://github.com/NohamR/RMHook/blob/main/scripts/build.sh) explicitly names `/Applications/reMarkable.app/Contents/MacOS/reMarkable`. These sources support a product-specific Mac image selector, but the inspected bundle version is older than the current Store listing; verify the current installed `Info.plist` and code signature. No standalone download or browser session should be attributed to the charted Mac item on process name alone.

## Network telemetry

The [vendor support article](https://support.remarkable.com/s/article/Desktop-app) explains account pairing and notebook synchronization. The exact cloud hostnames and authentication endpoints were not verified as product-exclusive network indicators. Investigate process-to-destination traffic together with account, sync state, and document movement; DNS alone is not proof of desktop installation.

## Signing certificates

Apple lists **reMarkable AS** as seller, but no current Mac App Store signing leaf, Team ID, or fingerprint was sampled. Confirm the installed app's bundle ID and code signature before adding a certificate-based hunt.

## Company and iconography

The [vendor history](https://remarkable.com/about) says the reMarkable venture began in **2013**. The [Norwegian company registry](https://virksomhet.brreg.no/en/oppslag/enheter/917352836) records the current reMarkable AS legal entity as founded in **2016** in **Norway**; these are different scopes. The official site and App Store listing use a stylized reMarkable wordmark and paper-tablet imagery, which can help visual review but cannot authenticate a package.

## Analyst notes

Notebook synchronization can move handwritten notes, PDFs, and other documents across device and cloud boundaries. Corroborate installation with bundle ID, signer, account pairing, sync activity, and local document access. A reMarkable tablet on the network does not prove this Mac client is installed.

## TPRM intake considerations

**Potential risk.** Notes and imported documents may hold credentials, regulated data, customer information, or intellectual property. Cross-device sync and account recovery affect retention, access, and incident containment.

**Questions and evidence to request.** Confirm data residency, encryption, authentication and MFA, tablet and desktop access controls, sharing settings, subprocessors, retention and deletion, export/offboarding, incident notification, backup and restore, update cadence, and app-signing verification. Map which teams may sync business material to personal tablets.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:21:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story published in the six months before this review was verified for the exact reMarkable Mac App Store desktop client.

## Sources

- [Vendor desktop app capabilities and Windows/Mac support](https://support.remarkable.com/s/article/Desktop-app) (First party; reviewed 2026-12-28 UTC)
- [Apple lookup for exact Store item and bundle ID](https://itunes.apple.com/lookup?id=1276493162&country=us) (Third party; reviewed 2026-12-28 UTC)
- [Inspected older matching bundle executable](https://doesitarm.com/app/remarkable) (Third party; version caveat; reviewed 2026-12-28 UTC)
- [Third-party exact Mac image path](https://github.com/NohamR/RMHook/blob/main/scripts/build.sh) (Third party; integration path, source only; reviewed 2026-12-28 UTC)
- [Vendor project origin](https://remarkable.com/about) (First party; reviewed 2026-12-28 UTC)
- [Norwegian legal entity record](https://virksomhet.brreg.no/en/oppslag/enheter/917352836) (Third party; legal founding and country; reviewed 2026-12-28 UTC)
