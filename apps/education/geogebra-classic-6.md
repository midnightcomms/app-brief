---
title: GeoGebra Classic 6
slug: geogebra-classic-6
category: education
summary: Dynamic mathematics desktop application for graphing, geometry, algebra, calculus, and classroom work.
vendor: GeoGebra GmbH
website: https://www.geogebra.org/classic
first_party_domains:
- geogebra.github.io
updated: '2026-12-25'
updated_utc: '2026-12-25T16:26:42Z'
supported_os:
- name: Windows
  scope: Official installer and portable Classic 6 distributions; executable name sourced from vendor installation guide.
  source: https://geogebra.github.io/docs/reference/en/GeoGebra_Installation/
  source_party: first-party
- name: macOS
  scope: Mac App Store Classic 6, app ID 1182481622; independent endpoint logs observe its App Store-installed bundle and a sampled Classic 6 plist identifies the main executable. Check the deployed receipt and version.
  source: https://apps.apple.com/us/app/geogebra-classic-6/id1182481622
  source_party: third-party
indicators:
  binaries:
  - value: GeoGebra.exe
    role: GeoGebra Classic 6 Windows portable and installer executable
    source: https://geogebra.github.io/docs/reference/en/GeoGebra_Installation/
    source_party: first-party
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: GeoGebra Classic 6
      role: Main executable identified in a sampled Classic 6 Info.plist
      source: https://doesitarm.com/app/geogebra-classic-6
      source_party: third-party
    paths:
    - value: /Applications/GeoGebra Classic 6.app/Contents/MacOS/GeoGebra Classic 6
      role: Main image path combining sampled CFBundleExecutable with an endpoint-observed App Store-installed bundle under /Applications; verify installed version
      source: https://www.macuser.de/threads/volumen-wird-nicht-mehr-angezeigt-synology-drive-client-kann-nicht-mehr-installiert-werden.935969/page-2
      source_party: third-party
recent_research: []
---

# GeoGebra Classic 6

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GeoGebra%20Classic%206). The NVD CPE API returned zero candidates for "GeoGebra Classic 6" on 2026-12-10. The NVD CVE keyword search also returned zero results. Classic 5 and other calculators are separate scopes; this is not proof of no vulnerabilities.

## Application brief

[GeoGebra Classic 6](https://www.geogebra.org/classic) combines interactive graphing, algebra, geometry, 3D graphing, spreadsheets, statistics, calculus, and an exam mode. The [vendor installation guide](https://geogebra.github.io/docs/reference/en/GeoGebra_Installation/) distinguishes Windows installer and portable distributions from the Mac App Store and portable Mac builds. The Mac chart identity is the [App Store application ID 1182481622](https://apps.apple.com/us/app/geogebra-classic-6/id1182481622), which the vendor itself links to from its guide. The web Classic service is a separate access path and does not prove a desktop installation.

## Operating system support

- **Windows:** The vendor publishes a Classic 6 installer and portable executable, `GeoGebra.exe`. [Installation guide](https://geogebra.github.io/docs/reference/en/GeoGebra_Installation/) (First party).
- **macOS:** The vendor publishes a Classic 6 Mac App Store edition and portable build. This card's Mac chart identity is only the App Store edition. [Vendor guide](https://geogebra.github.io/docs/reference/en/GeoGebra_Installation/) (First party); [store listing](https://apps.apple.com/us/app/geogebra-classic-6/id1182481622) (Third party).

The vendor's guide labels its available Linux portable bundle as **Classic 5** and unsupported. It does not establish a supported native Linux Classic 6 build for this profile.

## Endpoint footprint

On Windows, GeoGebra's [installation guide](https://geogebra.github.io/docs/reference/en/GeoGebra_Installation/) explicitly names `GeoGebra.exe` for Classic 6. A fixed installation path is not asserted because installer, portable, and user-selected locations differ. The vendor's [troubleshooting guide](https://help.geogebra.org/hc/en-us/articles/10469406775581-Installation) describes a user data directory under `%APPDATA%\GeoGebra` for Classic 6, but that is not an executable path and is excluded from generated path detections.

On macOS, a [sampled Classic 6 Info.plist](https://doesitarm.com/app/geogebra-classic-6) names `CFBundleExecutable` as `GeoGebra Classic 6` and bundle ID `org.geogebra6.mac`. An independent [EtreCheck endpoint log](https://www.macuser.de/threads/volumen-wird-nicht-mehr-angezeigt-synology-drive-client-kann-nicht-mehr-installiert-werden.935969/page-2) labels `GeoGebra Classic 6 Login Helper` as **App Store - installed** and places it inside `/Applications/GeoGebra Classic 6.app/Contents/Library/LoginItems/`. This ties the observed bundle to the Mac App Store channel and supports `/Applications/GeoGebra Classic 6.app/Contents/MacOS/GeoGebra Classic 6` as a version-scoped main-image lead. The plist and log are separate historical samples; confirm the installed Store receipt, main executable, bundle ID, signature, and version on managed endpoints.

## Network telemetry

Local constructions can be saved and used offline. Account sign-in, shared worksheets, materials, and online save features can communicate with GeoGebra services, but no stable destination specific to the installed Classic 6 client was verified for a detection. Browser access to geogebra.org is not proof of this desktop package.

## Signing certificates

The [App Store listing](https://apps.apple.com/us/app/geogebra-classic-6/id1182481622) names **GeoGebra GmbH** as developer. No current Store-build certificate subject, serial, fingerprint, or Team ID was independently verified. A sampled Info.plist's `ElectronTeamID` field is not treated as a current code-signing certificate. Obtain `codesign` and receipt evidence from the deployed package before making a signer assertion.

## Company and iconography

The GeoGebra project began in **2001** at the University of Salzburg in **Austria**, according to a [WIPO decision](https://www.wipo.int/amc/en/domains/decisions/text/2016/d2016-1419.html) that distinguishes the original project from later corporate ownership. [GeoGebra GmbH's terms](https://www.geogebra.org/tos) identify the current Austrian publisher in Linz. The [Mac App Store listing](https://apps.apple.com/us/app/geogebra-classic-6/id1182481622) shows the current product icon; the icon alone does not establish bundle or signer identity.

## Analyst notes

The generated Windows process hunt targets the vendor-named Classic 6 executable. The macOS process and path hunts combine a sampled plist with an independently observed App Store installation, but are not a binary sample of the current release. Check the installed package's `org.geogebra6.mac` identifier, `_MASReceipt`, signing record, and version. Do not conflate Classic 6 with Classic 5, the standalone GeoGebra calculators, or browser-only use.

## TPRM intake considerations

**Potential risk.** Students or teachers may upload worksheets, assessment material, and personal data to online GeoGebra services. Exam mode and shared materials affect classroom controls. The [vendor license](https://www.geogebra.org/license) places restrictions on commercial use of installers and services, so institutional use needs license review.

**Questions and evidence to request.** Confirm approved edition and installation channel, age group and data classification, account and sharing policy, student privacy terms, retention and deletion, license rights, exam-mode configuration, package signature, patch owner, and incident contact. Check whether offline work truly remains local for the deployed settings.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:09:07Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month report specifically about exploitation, malware abuse, or compromise of GeoGebra Classic 6 was verified. Older Classic 5 disclosures and unrelated GeoGebra calculator advisories are outside this product scope.

## Sources

- [GeoGebra Classic 6 installation options and Windows executable](https://geogebra.github.io/docs/reference/en/GeoGebra_Installation/) (First party)
- [GeoGebra Classic 6 Mac App Store identity and icon](https://apps.apple.com/us/app/geogebra-classic-6/id1182481622) (Third party)
- [Sampled Classic 6 Info.plist executable and bundle ID](https://doesitarm.com/app/geogebra-classic-6) (Third party; older version)
- [Homebrew Classic 6 application bundle path](https://formulae.brew.sh/cask/geogebra) (Third party; different distribution)
- [EtreCheck log of App Store-installed Classic 6 bundle and login helper path](https://www.macuser.de/threads/volumen-wird-nicht-mehr-angezeigt-synology-drive-client-kann-nicht-mehr-installiert-werden.935969/page-2) (Third party; historical endpoint observation)
- [GeoGebra GmbH legal identity and country](https://www.geogebra.org/tos) (First party)
- [GeoGebra project founding history](https://www.wipo.int/amc/en/domains/decisions/text/2016/d2016-1419.html) (Third party)
- [NVD CPE search endpoint](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GeoGebra%20Classic%206) (Third party; zero candidates at review)
