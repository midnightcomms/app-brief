---
title: Hand Mirror
slug: hand-mirror
category: utilities
summary: Mac menu bar camera preview and microphone check utility for preparing for video calls.
vendor: Rafael Conde
website: https://handmirror.app/
chart_aliases:
- source_type: macos
  source_id: '1502839586'
  name: Hand Mirror
  identity_source: https://apps.apple.com/us/app/hand-mirror/id1502839586
  corroboration_source: https://doesitarm.com/app/hand-mirror/
  scope_note: Exact Mac App Store listing for Rafael Conde's Hand Mirror; bundle net.rafaelconde.Hand-Mirror and its Hand Mirror executable, not other mirror or camera apps.
updated: '2026-12-30'
updated_utc: '2026-12-30T00:08:49Z'
supported_os:
- name: macOS
  scope: Mac App Store app ID 1502839586, bundle net.rafaelconde.Hand-Mirror; currently requires macOS 14.4 or later. Older direct downloads are separate distribution versions.
  source: https://apps.apple.com/us/app/hand-mirror/id1502839586
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Hand Mirror
      role: Native macOS bundle executable; require the matching application image path because the display name alone is generic
      source: https://doesitarm.com/app/hand-mirror/
      source_party: third-party
      image_path_guard: /Applications/Hand Mirror.app/Contents/MacOS/Hand Mirror
    paths:
    - value: /Applications/Hand Mirror.app/Contents/MacOS/Hand Mirror
      role: Expected system-wide Applications location derived from the inspected bundle name and CFBundleExecutable; context for the guarded process
      source: https://doesitarm.com/app/hand-mirror/
      source_party: third-party
      detect: false
recent_research: []
---

# Hand Mirror

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Hand%20Mirror). No exact Hand Mirror product mapping was established. The NVD API was unavailable from this research environment at review; absence of an indexed match is not proof of no CPE. Other mirror products are excluded.

## Application brief

[Hand Mirror](https://handmirror.app/) is Rafael Conde's macOS menu bar utility for seeing a live camera preview before a meeting or recording. Clicking its menu bar icon opens the preview without launching a full meeting client. The optional Hand Mirror Plus purchase adds a movable camera window, window masks, microphone level checking, reactions, snapshots, icon choices, and a notch trigger. The [exact Mac App Store listing](https://apps.apple.com/us/app/hand-mirror/id1502839586) describes these functions and identifies Rafael Conde as developer. This is a camera and microphone utility, not a screen-mirroring or remote-access agent.

## Operating system support

- **macOS:** Apple labels app ID **1502839586** “Only for Mac” and currently requires macOS **14.4 or later**. The developer's [site](https://handmirror.app/) offers an older macOS build for legacy systems; its receipt and signing channel must be distinguished from the current Store package. No Windows or Linux build was established for this product.

## Endpoint footprint

The [inspected app Info.plist](https://doesitarm.com/app/hand-mirror/) records bundle identifier `net.rafaelconde.Hand-Mirror`, display name `Hand Mirror`, and `CFBundleExecutable` value `Hand Mirror` for a current 4.0.x macOS build. A conventional system-wide install would launch `/Applications/Hand Mirror.app/Contents/MacOS/Hand Mirror`; the outer `/Applications` placement is an expected location, **not** a directly observed path in the source. The detection therefore requires the process name and that exact image path and remains an inventory lead until the bundle identifier, receipt, and signature are checked on the endpoint. Users may install the app under a different application directory, causing this strict rule to miss it.

## Network telemetry

The [developer's Store description](https://apps.apple.com/us/app/hand-mirror/id1502839586) says the app does not record, collect, or send user data, and Apple displays a developer-declared “Data Not Collected” privacy label. This is a declaration, not a packet capture. No fixed runtime destination unique to the Mac app was verified, so no domain indicator or network detection is published. Apple Store update and purchase traffic is shared platform traffic and cannot establish this app's presence.

## Signing certificates

The Store listing names **Rafael Conde** as developer, and the inspected bundle names the same copyright holder. Neither source gives a verified leaf signing certificate subject, Team ID, serial number, expiry, or fingerprint for the installed build. Treat Rafael Conde as a **publisher name**, not a cryptographic signer claim. Validate `codesign` and the App Store receipt on a known-good installation before creating signer rules.

## Company and iconography

Hand Mirror is an independent side project of designer and developer Rafael Conde. His [site](https://rafa.design/) says he built it in a weekend in **2020**, and the [press kit](https://handmirror.app/press) gives **18 March 2020** as the original release date. In a [developer interview](https://indiedevmonday.com/issue-118), Conde says he is originally from **Portugal** and was based in Amsterdam; the App Store currently lists a Netherlands trader address. Those facts do not prove the app's development country, which remains unestablished. The product's mirror-themed icon has changed over time; a [2026 icon gallery entry](https://www.macosicongallery.com/icons/hand-mirror-2026-02-05/) and current App Store listing are visual references, not installation proof.

## Analyst notes

The guarded executable image is a high-signal Mac presence lead only when the bundle ID and Store receipt also match. Camera or microphone permission records may show whether a user granted access, but they do not show active capture or exfiltration. A process hit should not be interpreted as a video-call session, and a missing hit may reflect installation in `~/Applications` or a legacy direct build.

## TPRM intake considerations

**Potential risk.** The utility can access live camera video, microphone levels, and optionally save snapshots. Those permissions and any saved images merit review on managed devices. The Store's no-data-collection claim should be checked against the organization's camera/microphone policy and any observed network behavior.

**Questions and evidence to request.** Record the business owner, approved distribution channel and version, camera/microphone permission need, snapshot storage and retention, privacy statement, support and vulnerability reporting contact, update path, code-signing evidence, and uninstall procedure. Check whether the paid Plus features are allowed and whether users can move the app outside the managed Applications directory.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-30 through 2026-12-30 UTC; checked 2026-12-30T00:06:11Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story for this exact Hand Mirror Mac app was verified in the six-month review window. Reports about other “mirror” products are excluded.

## Sources

- [Mac App Store listing: exact ID, functions, OS, developer and privacy label](https://apps.apple.com/us/app/hand-mirror/id1502839586) (Third party)
- [Developer product site and feature description](https://handmirror.app/) (First party)
- [Current bundle metadata including executable and bundle ID](https://doesitarm.com/app/hand-mirror/) (Third party)
- [Developer site: project launch account](https://rafa.design/) (First party)
- [Developer press kit: original release and iconography](https://handmirror.app/press) (First party)
- [Developer interview: personal origin and location](https://indiedevmonday.com/issue-118) (Third party)
- [App icon gallery entry](https://www.macosicongallery.com/icons/hand-mirror-2026-02-05/) (Third party)
- [NVD CPE search endpoint; unavailable at review](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Hand%20Mirror) (Third party; no result asserted)
