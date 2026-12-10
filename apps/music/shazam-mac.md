---
title: 'Shazam: Identify Songs'
slug: shazam-mac
category: music
summary: Apple-published Mac menu-bar music recognition client that listens to an audio sample and returns a song match.
vendor: Apple
website: https://apps.apple.com/us/app/shazam-identify-songs/id897118787?mt=12
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store product 897118787; integrated macOS Music Recognition is a distinct system feature.
  source: https://apps.apple.com/us/app/shazam-identify-songs/id897118787?mt=12
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: ShazamHelper
      role: Optional Mac App Store Shazam login-item helper observed in a 2026 endpoint inventory
      source: https://www.macuser.de/threads/airplane-mode-bleibt-auch-nach-reboot-noch-aktiv-ja-nein.968259/
      source_party: third-party
    - value: Shazam
      role: Historical main Mac app executable; current build location awaits resampling
      source: https://papers.put.as/papers/macosx/2017/Patrick_Wardle_-_Oversight_-_Exposing_Spies_on_MacOS.pdf
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Shazam.app/Contents/Library/LoginItems/ShazamHelper.app/Contents/MacOS/ShazamHelper
      role: Product-specific helper executable path documented in a macOS security research presentation; app bundle also appears in a 2026 inventory
      source: https://papers.put.as/papers/macosx/2017/Patrick_Wardle_-_Oversight_-_Exposing_Spies_on_MacOS.pdf
      source_party: third-party
    - value: /Applications/Shazam.app/Contents/MacOS/Shazam
      role: Historical main app executable path; contextual until current Store bundle is sampled
      source: https://papers.put.as/papers/macosx/2017/Patrick_Wardle_-_Oversight_-_Exposing_Spies_on_MacOS.pdf
      source_party: third-party
      detect: false
recent_research: []
---

# Shazam: Identify Songs

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Shazam). NVD Shazam CPE records inspected on 2026-12-10 target Android and iPhone OS; no exact Mac App Store client CPE was established.

## Application brief

The [Mac App Store product 897118787](https://apps.apple.com/us/app/shazam-identify-songs/id897118787?mt=12) places song identification in the menu bar, keeps discoveries, and links matches to lyrics, videos, or Apple Music. [Apple support](https://support.apple.com/guide/shazam/identify-a-song-on-mac-devfa00a0eb5/1.0/web/1.0) distinguishes the Shazam Mac application from Music Recognition in macOS Control Center and Siri. This card tracks the separately installed Mac App Store client, not the built-in system control or a mobile app.

## Operating system support

The exact ranked product is **macOS** App Store ID **897118787**. Shazam also has other platform experiences, but their binaries and CPEs are outside this Mac package scope. The observed helper may be installed yet not loaded, so its absence from a process snapshot does not prove the app is absent.

## Endpoint footprint

An [independent 2026 Mac inventory](https://www.macuser.de/threads/airplane-mode-bleibt-auch-nach-reboot-noch-aktiv-ja-nein.968259/) records `ShazamHelper` as an App Store login item under `/Applications/Shazam.app/Contents/Library/LoginItems/ShazamHelper.app`. Earlier [macOS security research](https://papers.put.as/papers/macosx/2017/Patrick_Wardle_-_Oversight_-_Exposing_Spies_on_MacOS.pdf) documents the helper executable path and `Shazam` main binary inside the same app bundle. The generated presence rule uses the helper process and full product bundle path. The main binary and bundle structure are historical context until a current package is sampled. Verify Store receipt, bundle ID, signature, and installed version.

## Network telemetry

Song recognition sends an audio fingerprint or sample-derived request to Shazam services, and result links may open Apple Music or a browser. A [Shazam support page](https://support.apple.com/guide/shazam/identify-a-song-on-mac-devfa00a0eb5/1.0/web/1.0) documents those workflows, but the reviewed sources did not establish a stable Mac-app-exclusive hostname. Do not promote `shazam.com` visits or generic Apple network traffic as installation proof; join connections to the guarded app process and microphone event context.

## Signing certificates

The App Store lists **Apple** as seller, and the historical security presentation labels `ShazamHelper` with Apple Mac OS Application Signing. This is a **historical signer-name observation**, not a sampled current leaf certificate serial or fingerprint. Recheck the installed helper and main app signature before enforcing signer conditions.

## Company and iconography

The Store publisher **Apple** was founded in **1976 in the United States**, according to its [50-year company history](https://www.apple.com/ca/newsroom/2026/03/apple-to-celebrate-50-years-of-thinking-different/). The Shazam service predates Apple's acquisition and must not inherit Apple's founding year as its own product launch year. The [Store page](https://apps.apple.com/us/app/shazam-identify-songs/id897118787?mt=12) shows the recognizable white waveform symbol on a blue field. Verify Store ID and bundle rather than an icon alone.

## Analyst notes

`ShazamHelper` is optional and can be not loaded. The evidence spans a 2017 bundle inspection and a 2026 installed-helper inventory, so the current executable should be resampled before a high-confidence allow or block rule. The integrated macOS Music Recognition feature may generate Shazam-related activity without this App Store client.

## TPRM intake considerations

**Potential risk.** The application uses microphone or system audio to identify songs and may store discovery history linked to an Apple account. Audio capture permissions and result-sharing with music services are relevant to sensitive meetings and regulated workstations.

**Questions and evidence to request.** Confirm approved Mac package ID and version, microphone permissions, audio sampling and retention, account sync behavior, data processors, outbound destinations, login-item policy, update cadence, current signer, deletion of recognition history, and whether the built-in system feature is permitted separately.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:58:45Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No verified six-month malware or vulnerability research story was tied specifically to Mac App Store item 897118787. The older [macOS login-item analysis](https://papers.put.as/papers/macosx/2017/Patrick_Wardle_-_Oversight_-_Exposing_Spies_on_MacOS.pdf) is endpoint-footprint context, not a current threat finding.

## Sources

- [Exact Mac App Store listing and icon](https://apps.apple.com/us/app/shazam-identify-songs/id897118787?mt=12) (First party; reviewed 2026-12-10 UTC)
- [Apple Shazam for Mac guidance](https://support.apple.com/guide/shazam/identify-a-song-on-mac-devfa00a0eb5/1.0/web/1.0) (First party; reviewed 2026-12-10 UTC)
- [2026 App Store ShazamHelper inventory](https://www.macuser.de/threads/airplane-mode-bleibt-auch-nach-reboot-noch-aktiv-ja-nein.968259/) (Third party; reviewed 2026-12-10 UTC)
- [Historical Mac Shazam bundle inspection](https://papers.put.as/papers/macosx/2017/Patrick_Wardle_-_Oversight_-_Exposing_Spies_on_MacOS.pdf) (Third party; reviewed 2026-12-10 UTC)
- [NVD Shazam CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Shazam) (Third party; reviewed 2026-12-10 UTC)
