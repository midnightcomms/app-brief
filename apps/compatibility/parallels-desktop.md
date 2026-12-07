---
title: Parallels Desktop
slug: parallels-desktop
category: compatibility
summary: Parallels Mac virtualization client for running guest operating systems and integrating guest
  applications.
vendor: Parallels
website: https://www.parallels.com/products/desktop/app-store/
chart_aliases:
- source_type: macos
  source_id: '1085114709'
  name: Parallels Desktop
  identity_source: https://apps.apple.com/cy/app/parallels-desktop/id1085114709
  corroboration_source: https://forum.parallels.com/threads/hang-when-click-on-configure-in-big-sur.350436/
  scope_note: A user crash report binds App Item ID 1085114709, bundle com.parallels.desktop.appstore,
    prl_client_app and its full Mac bundle path; observed version 1.5.0 is historical.
updated: '2026-12-07'
updated_utc: '2026-12-07T04:00:48Z'
supported_os:
- name: macOS
  scope: Mac App Store edition item 1085114709; historical version 1.5.0 path evidence, requiring current-build
    verification.
  source: https://apps.apple.com/us/app/parallels-desktop/id1085114709
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
recent_research:
- title: Parallels Desktop inittool2 Link Following Local Privilege Escalation Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-1040/
  published_utc: '2026-11-24'
  scope_note: Desktop-family advisory; applicability to Mac App Store edition not established.
- title: Parallels Desktop Handle-based Rename Time-Of-Check Time-Of-Use Information Disclosure Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-1041/
  published_utc: '2026-11-24'
  scope_note: Desktop-family advisory; applicability to Mac App Store edition not established.
- title: Parallels Desktop CSHAShellExt Improper Access Control Local Privilege Escalation Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-1042/
  published_utc: '2026-11-24'
  scope_note: Desktop-family advisory; applicability to Mac App Store edition not established.
platform_indicators:
  macOS:
    processes:
    - value: prl_client_app
      role: Historical Mac App Store edition main process for exact App Item ID 1085114709
      source: https://forum.parallels.com/threads/hang-when-click-on-configure-in-big-sur.350436/
      source_party: third-party
    paths:
    - value: /Applications/Parallels Desktop.app/Contents/MacOS/prl_client_app
      role: Historical executable path for exact App Store item and bundle com.parallels.desktop.appstore
      source: https://forum.parallels.com/threads/hang-when-click-on-configure-in-big-sur.350436/
      source_party: third-party
---

# Parallels Desktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Parallels%20Desktop%20Mac%20App%20Store). NVD has Parallels Desktop family CPEs, but an exact mapping to the separately versioned Mac App Store edition was not verified; do not transfer family CVEs to this build without an affected-version match.

## Application brief

The [Parallels Mac App Store edition](https://www.parallels.com/products/desktop/app-store/) creates and runs virtual machines on a Mac, with guest display, file sharing, clipboard integration, and optional Windows application integration. The exact ranked item is [App Store ID 1085114709](https://apps.apple.com/us/app/parallels-desktop/id1085114709). Its `com.parallels.desktop.appstore` bundle and version numbering differ from direct-download Parallels Desktop, so treat those channels separately when matching vulnerabilities and entitlements.

## Operating system support

The ranked item targets macOS. [Apple’s listing](https://apps.apple.com/us/app/parallels-desktop/id1085114709) supplies current compatibility. The guest OS inside a VM is not a host installation of this Mac client.

## Endpoint footprint

A [Parallels-hosted forum crash report](https://forum.parallels.com/threads/hang-when-click-on-configure-in-big-sur.350436/) (Third party, user supplied) records `App Item ID: 1085114709`, identifier `com.parallels.desktop.appstore`, command `prl_client_app`, and `/Applications/Parallels Desktop.app/Contents/MacOS/prl_client_app` for version 1.5.0 on macOS 11. This links the process and path to the precise Store item, but the observation is from 2020. Verify a current app receipt, bundle ID, path, version, and signature before attributing an endpoint. VM helper names in other Parallels editions are not automatically selectors for this Store build.

## Network telemetry

License, update, account, and support workflows may connect to Parallels services, while guest traffic can traverse virtual networking. No destination hostname unique to the exact Mac App Store executable was verified. Correlate host process network events with the app receipt and separate guest VM traffic from host launcher activity.

## Signing certificates

The Store identifies Parallels as publisher, but no leaf signing certificate subject, serial, or fingerprint for a current `prl_client_app` was established. Inspect the installed app with `codesign` and compare the App Store receipt. Bundle ID and publisher text are useful identity leads, not a certificate proof.

## Company and iconography

Parallels was founded in **1999**; [IBM partner material](https://public.dhe.ibm.com/software/data/bp-solutions/programs/SolutionGuideDB2_reduced.pdf#page=37) gives the year (Third party), and [Parallels’ current company site](https://www.parallels.com/about/) documents the present brand. Its origin traces to Russia according to [company history](https://en.wikipedia.org/wiki/Parallels_%28company%29) (Third party); this is historical origin, not a claim about current incorporation or data residency. The Store and vendor pages show the current Parallels red interlocking mark. The logo is visual context only.

## Analyst notes

The observed executable is old and the App Store edition uses a distinct bundle ID. The [November 2026 ZDI Desktop advisories](https://www.zerodayinitiative.com/advisories/ZDI-26-1040/) use PD26/27 versions; applicability to the separately versioned App Store edition is not established by those advisories. Require edition and build evidence before treating a host as exposed.

## TPRM intake considerations

**Potential risk.** Virtual machines can hold complete guest filesystems, credentials, browser data, and sensitive development or test environments. Guest and host integration can bridge clipboard and files; licensing and update channels add account and supply-chain dependencies.

**Questions and evidence to request.** Confirm the Store edition’s feature limits, guest OS licensing, VM disk encryption, snapshot and backup controls, file/clipboard sharing defaults, virtual network modes, update cadence, vulnerability applicability by edition, telemetry, regional data processing, subprocessors, support SLA, and offboarding of VM images.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Parallels Desktop inittool2 Link Following Local Privilege Escalation Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-1040/) — ZDI, 2026-11-24, CVE-2026-121754, CVSS 7.8.
- [Parallels Desktop Handle-based Rename Time-Of-Check Time-Of-Use Information Disclosure Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-1041/) — ZDI, 2026-11-24, CVE-2026-121755, CVSS 6.5.
- [Parallels Desktop CSHAShellExt Improper Access Control Local Privilege Escalation Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-1042/) — ZDI, 2026-11-24, CVE-2026-121756, CVSS 8.8.

These advisories name the Desktop family; none explicitly binds the separately versioned Mac App Store item. Do not count them as confirmed vulnerabilities of this edition.

## Sources

- [Parallels Mac App Store edition](https://www.parallels.com/products/desktop/app-store/) (First party)
- [Mac App Store item 1085114709](https://apps.apple.com/us/app/parallels-desktop/id1085114709) (Third party; platform metadata)
- [Exact-item macOS crash report](https://forum.parallels.com/threads/hang-when-click-on-configure-in-big-sur.350436/) (Third party; historical user log)
- [Parallels company profile](https://www.parallels.com/about/) (First party)
- [IBM partner material with founding year](https://public.dhe.ibm.com/software/data/bp-solutions/programs/SolutionGuideDB2_reduced.pdf#page=37) (Third party)
- [Historical origin](https://en.wikipedia.org/wiki/Parallels_%28company%29) (Third party)
- [ZDI 2026 Desktop advisories](https://www.zerodayinitiative.com/advisories/ZDI-26-1040/) (Third party; product family)
