---
title: PhotoScape X
slug: photoscape-x
category: graphics
summary: Desktop photo editor with batch processing, RAW viewing, collages, animated GIF creation, and screenshot tools.
vendor: Mooii Tech
website: https://www.photoscape.org/ps/main/index.php
chart_aliases:
- source_type: macos
  source_id: '929507092'
  name: PhotoScape X - Photo Editor
  identity_source: https://apps.apple.com/us/app/photoscape-x-photo-editor/id929507092
  corroboration_source: https://itunes.apple.com/lookup?id=929507092&country=us
  scope_note: Apple lookup identifies exact Mac item 929507092 as org.photoscape.PhotoScapeX from Mooii Tech; inspected v4.1.1 Mac bundle reports that ID and CFBundleExecutable PhotoScapeX. Bundle image path is derived from historical metadata and should be checked on current v4.3.1.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 929507092, bundle org.photoscape.PhotoScapeX; current listing requires macOS 13 or later.
  source: https://itunes.apple.com/lookup?id=929507092&country=us
  source_party: third-party
- name: Windows
  scope: Separate PhotoScape X desktop edition sold through Microsoft Store; its Windows endpoint image is not reviewed in this Mac chart card.
  source: https://www.photoscape.org/ps/main/index.php
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: PhotoScapeX
      role: Main executable in inspected v4.1.1 bundle matching exact App Store bundle ID
      source: https://develop.doesitarm.com/app/photoscapex/
      source_party: third-party
    paths:
    - value: /Applications/PhotoScape X.app/Contents/MacOS/PhotoScapeX
      role: Main image path derived from inspected CFBundleName and CFBundleExecutable
      source: https://develop.doesitarm.com/app/photoscapex/
      source_party: third-party
recent_research: []
---

# PhotoScape X

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PhotoScape+X). NVD search did not establish an exact CPE for the reviewed PhotoScape X product. Similar names and other editions are excluded.

## Application brief

[PhotoScape X](https://apps.apple.com/us/app/photoscape-x-photo-editor/id929507092) combines a viewer, photo editor, cut-out tool, batch editor, collage and GIF creation, RAW support, screenshots, and color picking. The current Mac listing supports optional Pro features. [Apple lookup](https://itunes.apple.com/lookup?id=929507092&country=us) binds exact chart item `929507092` to bundle `org.photoscape.PhotoScapeX`, seller Mooii Tech, and version 4.3.1 at review. This is the Mac App Store PhotoScape X app, not the older PhotoScape 3.7 product.

## Operating system support

The charted Mac app currently requires **macOS 13 or later**. The [publisher's PhotoScape site](https://www.photoscape.org/ps/main/index.php) directs Windows 10 and Mac users to PhotoScape X; the Windows edition is a separate distribution and is not covered by this Mac endpoint selector. Linux support for **PhotoScape X** was not established; references to the older PhotoScape product or compatibility layers do not establish a native Linux edition.

## Endpoint footprint

An [independent inspection of v4.1.1](https://develop.doesitarm.com/app/photoscapex/) records `CFBundleIdentifier=org.photoscape.PhotoScapeX`, `CFBundleName=PhotoScape X`, and `CFBundleExecutable=PhotoScapeX`. The matching current Apple bundle ID supports the image lead `/Applications/PhotoScape X.app/Contents/MacOS/PhotoScapeX` when installed under Applications. This is a bundle-layout derivation from an older inspected version, not a current v4.3.1 installed-file scan. Confirm the app's actual location and signature before using the process/path pair for enforcement. No durable support or container directory was independently verified.

## Network telemetry

PhotoScape X edits local files and can share output through other applications, but no product-exclusive destination hostname was verified for this Store edition. A browser visit to a PhotoScape page does not prove installation. Attribute any app-origin network flow to the signed bundle, feature, user action, and destination purpose.

## Signing certificates

Apple lists **Mooii Tech** as seller. No current Mac App Store Team ID, signing leaf, serial, or fingerprint was sampled for `org.photoscape.PhotoScapeX`; do not treat a certificate from an old Windows PhotoScape 3.x installer as the Mac app signer.

## Company and iconography

The [Apple listing](https://apps.apple.com/us/app/photoscape-x-photo-editor/id929507092) names Mooii Tech as seller. A [third-party record of the PHOTOSCAPE trademark](https://uspto.report/TM/85250763) names **Mooii Tech Co., Ltd.** with a **South Korea** address in Cheonan; its 2007 first-use and 2011 trademark dates are not proof of incorporation. A reliable company founding year was not established. The Apple listing shows PhotoScape X's colorful camera-style icon, which is visual context and cannot authenticate a copied bundle.

## Analyst notes

Batch edits, screenshots, and RAW imports can touch many files or expose confidential image content. Review input provenance, export location, screenshot destination, metadata handling, and whether a user enabled sharing through another application. Old PhotoScape installers and lookalike download sites should not be conflated with this exact Apple bundle.

## TPRM intake considerations

**Potential risk.** Photos can carry customer, location, or proprietary design data in pixels and EXIF metadata. Batch transformations may overwrite originals, and untrusted image parsers create a version-dependent attack surface.

**Questions and evidence to request.** Confirm supported image formats and patch channel, retention and backup of originals, metadata stripping policy, Photos library permission, screenshot use, external sharing, license and Pro purchase controls, app signature, vulnerability disclosure, and offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:39:24Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific, dated security or malware research story about the official PhotoScape X Mac App Store package was verified in the past six months.

## Sources

- [Exact Mac App Store listing and capabilities](https://apps.apple.com/us/app/photoscape-x-photo-editor/id929507092) (Third party; reviewed 2026-12-28 UTC)
- [Apple lookup for seller, version, and bundle ID](https://itunes.apple.com/lookup?id=929507092&country=us) (Third party; exact Mac item; reviewed 2026-12-28 UTC)
- [Inspected PhotoScape X v4.1.1 bundle metadata](https://develop.doesitarm.com/app/photoscapex/) (Third party; historical endpoint observation; reviewed 2026-12-28 UTC)
- [Publisher PhotoScape site directing Mac and Windows 10 users to X](https://www.photoscape.org/ps/main/index.php) (First party; reviewed 2026-12-28 UTC)
- [Mooii Tech company and South Korea trademark record](https://uspto.report/TM/85250763) (Third party; legal address, no founding date; reviewed 2026-12-28 UTC)
