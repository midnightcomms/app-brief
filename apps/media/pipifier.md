---
title: PiPifier
slug: pipifier
category: media
summary: Safari extension for putting HTML5 video into macOS Picture in Picture mode.
vendor: Arno Appenzeller
website: https://github.com/arnoappenzeller/PiPifier
updated: '2026-12-29'
updated_utc: '2026-12-29T23:48:22Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store product 1160374471 and its native Safari extension; the app must be launched and the extension enabled separately.
  source: https://apps.apple.com/us/app/pipifier/id1160374471
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: PiPifier
      role: Host application target named in the developer's macOS Xcode project; it may not remain running while the Safari extension is used
      source: https://github.com/arnoappenzeller/PiPifier/blob/main/macOS/PiPifier%20macOS.xcodeproj/project.pbxproj
      source_party: first-party
    paths:
    - value: /Applications/PiPifier.app/Contents/MacOS/PiPifier
      role: Standard system Applications image path derived from the developer's PiPifier.app target; user-local installs can differ
      source: https://github.com/arnoappenzeller/PiPifier/blob/main/macOS/PiPifier%20macOS.xcodeproj/project.pbxproj
      source_party: first-party
recent_research: []
---

# PiPifier

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PiPifier). No exact PiPifier product CPE was established; Safari platform vulnerabilities are separate scope.

## Application brief

[PiPifier](https://github.com/arnoappenzeller/PiPifier) is a native Safari extension for enabling Picture in Picture on HTML5 video. A user launches the host app, enables the extension in Safari, and uses its toolbar button on a playing video. The [developer's README](https://github.com/arnoappenzeller/PiPifier/blob/main/README.md) links the exact [Mac App Store listing 1160374471](https://apps.apple.com/us/app/pipifier/id1160374471). The repository also contains a separate iOS action extension; this chart record is the macOS app.

## Operating system support

The developer documents a **macOS 10.12 or later** Safari extension and a separate iOS action extension. Only the macOS host application is represented by this card. A PiPifier installation does not prove that Safari has enabled the extension or that it has been used on a site.

## Endpoint footprint

The [developer's Xcode project](https://github.com/arnoappenzeller/PiPifier/blob/main/macOS/PiPifier%20macOS.xcodeproj/project.pbxproj) declares the `PiPifier.app` host target and a `PiPifier Button.appex` Safari extension target. Its product name comes from the target and the macOS bundle identifier is `de.APPenzeller.PiPifier`. The expected standard host image is `/Applications/PiPifier.app/Contents/MacOS/PiPifier`; this is a build-derived path and has not been sampled from a current App Store installation. A short-lived or absent host process does not rule out an installed or enabled Safari extension. Confirm bundle ID, receipt, extension status, and observed image path locally.

## Network telemetry

PiPifier operates on video loaded in Safari. The reviewed source does not establish a PiPifier-specific backend or recurring domain. Connections to YouTube, streaming sites, or video CDNs belong to the browser session and are not evidence that this extension is installed. No network IOC is published.

## Signing certificates

The Xcode project sets a generic `Mac Developer` build signing identity and a development-team identifier, but no current Mac App Store leaf subject, issuer, serial, or fingerprint was observed. Treat the Store developer name and bundle ID as identity context, not a measured executable signature.

## Company and iconography

The repository credits **Arno Appenzeller** as the creator and contains the product's Safari toolbar graphics and macOS app icon. The App Store listing documents a 2016 product release; no incorporated company founding date or country of origin was established. Icon similarity to Safari's native Picture in Picture control is not sufficient to identify the extension.

## Analyst notes

The Safari extension can act on the video player of a page visited by the user. Presence hunting should use the bundle ID or package receipt in addition to the host image path. Browser processes and video-site traffic alone cannot distinguish PiPifier from Safari's built-in functionality or another extension.

## TPRM intake considerations

**Potential risk.** A browser extension can observe page context while enabled, and the host app may receive browser extension messages. Review Safari's extension permissions and the organization's allowed streaming and recording use. The project is open source but the installed Store build and source revision were not independently compared.

**Questions and evidence to request.** Confirm the approved Safari extension, exact bundle ID and installed version, permitted site access, data collected or retained by the extension, extension update owner, Store receipt and signature, and the process for disabling it when a user leaves or a browser policy changes.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:47:12Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No verified PiPifier-specific malware or security research story was established in the reviewed six-month window. Safari platform advisories are separate scope.

## Sources

- [Developer repository and README](https://github.com/arnoappenzeller/PiPifier/blob/main/README.md) (First party; exact App Store link, operating system support, extension usage)
- [Developer macOS Xcode project](https://github.com/arnoappenzeller/PiPifier/blob/main/macOS/PiPifier%20macOS.xcodeproj/project.pbxproj) (First party; bundle ID, host and extension targets, generic build signing setting)
- [Mac App Store product 1160374471](https://apps.apple.com/us/app/pipifier/id1160374471) (Third party; exact chart identity and release history)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PiPifier) (Third party; reviewed 2026-12-29 UTC)
