---
title: Compressor
slug: compressor
category: photo-video
summary: Apple's Mac batch media encoder for video conversion, captions, HDR delivery, and Final Cut Pro output.
vendor: Apple
website: https://www.apple.com/final-cut-pro/compressor/
first_party_domains:
- support.apple.com
updated: '2026-12-29'
updated_utc: '2026-12-29T23:59:50Z'
supported_os:
- name: macOS
  scope: Ranked Mac App Store item 6746516157; Apple's current guide documents the Compressor binary in either standalone or Creator Studio app bundles.
  source: https://apps.apple.com/us/app/compressor-encode-media/id6746516157?mt=12
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Compressor
      role: Main application command documented in Apple's current Compressor 6.0 guide; guarded to the standalone app bundle.
      source: https://support.apple.com/en-lamr/guide/compressor/cpsr9be73312/mac
      source_party: first-party
      image_path_guard: /Applications/Compressor.app/Contents/MacOS/Compressor
    paths:
    - value: /Applications/Compressor.app/Contents/MacOS/Compressor
      role: Standalone Mac application image documented by Apple for command-line job submission.
      source: https://support.apple.com/en-lamr/guide/compressor/cpsr9be73312/mac
      source_party: first-party
      detect: false
    - value: /Applications/Compressor Creator Studio.app/Contents/MacOS/Compressor
      role: Alternate Creator Studio bundle image documented by Apple; context only until the ranked package's installed bundle is measured.
      source: https://support.apple.com/en-lamr/guide/compressor/cpsr9be73312/mac
      source_party: first-party
      detect: false
recent_research: []
chart_aliases:
- source_type: macos
  source_id: '6746516157'
  name: 'Compressor: Encode Media'
  identity_source: https://apps.apple.com/cy/app/compressor-encode-media/id6746516157
  corroboration_source: https://support.apple.com/en-lamr/guide/compressor/cpsr9be73312/mac
  scope_note: The ranked item is Apple's Mac Compressor 6.0. The current Apple guide names the Compressor executable in standalone Compressor.app and Compressor Creator Studio.app bundles. The active detector guards only the standalone /Applications/Compressor.app image; the exact installed bundle and App Store receipt of item 6746516157 were not independently measured. Check package channel, bundle ID, version, and signature on the endpoint.
---

# Compressor

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:apple:compressor:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Apple%20Compressor). NVD identifies historical Apple Compressor releases. Current 6.0 Store and Creator Studio package applicability to each historical CPE version or CVE requires explicit version and package review.

## Application brief

[Compressor](https://apps.apple.com/us/app/compressor-encode-media/id6746516157?mt=12) is Apple's batch encoder for video, audio, captions, HDR, spatial video, and Final Cut Pro/Motion workflows. It can transcode watched folders, apply custom presets, package movies for delivery, and run multiple jobs. [Apple's current user guide](https://support.apple.com/en-lamr/guide/compressor/cpsr9be73312/mac) documents command-line job submission and two bundle-name variants for standalone and Creator Studio installations. An analyst should distinguish the front-end app, background processing, watch folders, source media, output destinations, and sharing channels.

## Operating system support

The ranked item is **macOS only**. The Mac App Store listing and Apple's guide support the desktop scope; no Windows or Linux Compressor binary is claimed. Preserve the installed version and distribution channel because the bundle can be named `Compressor.app` or `Compressor Creator Studio.app`.

## Endpoint footprint

The [current Apple Compressor guide](https://support.apple.com/en-lamr/guide/compressor/cpsr9be73312/mac) names executable `Compressor` under `/Applications/Compressor.app/Contents/MacOS/Compressor` or `/Applications/Compressor Creator Studio.app/Contents/MacOS/Compressor`, depending on the installed edition. The active process hunt requires the standalone full image path; the Creator Studio path is listed as context but is not an active selector until the ranked package is measured. Apple's guide also shows local preset files under `~/Library/Application Support/Compressor/Settings` and jobs reading and writing user-selected media paths. Confirm bundle ID, App Store receipt, version, and code signature before assigning a hit to chart item **6746516157**.

## Network telemetry

The [Store listing](https://apps.apple.com/us/app/compressor-encode-media/id6746516157?mt=12) describes iTunes Store package creation and delivery through certified partners, while Apple documents optional distributed or background processing. Destinations depend on the configured export and delivery workflow. No fixed Compressor-exclusive hostname, port, or TLS identity was verified, so the profile does not emit a destination detector. Correlate any upload or remote processing with the guarded image, job, destination, and user approval.

## Signing certificates

The Store seller is **Apple Inc.** Apple's product guide documents binary paths, but neither it nor the Store listing gives a leaf code-signing subject, Team ID, certificate serial, or fingerprint for the installed build. Collect local bundle signature telemetry before a signer-only hunt.

## Company and iconography

[Apple's corporate history](https://www.apple.com/ca/newsroom/2026/03/apple-to-celebrate-50-years-of-thinking-different/) dates the company to **1976 in the United States**. Compressor's Store card uses Apple creative-app branding and identifies it as part of Creator Studio. Iconography can help a reviewer distinguish the intended product from similarly named compression utilities, but cannot authenticate a process.

## Analyst notes

Compressor can be installed but idle, run jobs from the command line, or process watched folders without an analyst seeing an interactive window. Capture process start, bundle metadata, source media path, output path, and preset together. A process hit at the standalone path should not be silently labeled as the Creator Studio edition or current Store item without a package receipt.

## TPRM intake considerations

**Potential risk.** Source video and audio may contain confidential material, faces, voices, or licensed content. Watch folders and delivery presets can move assets automatically. Third-party codecs, media extensions, and distributed processing add separate trust and patch surfaces.

**Questions and evidence to request.** Confirm approved editions, media classifications, source and output storage, watch-folder controls, destination partners, distributed-processing peers, caption and metadata handling, retention, update cadence, media-extension approval, incident notification, and current bundle signature.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-29 through 2026-12-29 UTC and associated with the mapped CPE family; checked 2026-12-29T23:59:50Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No six-month security or malware story was verified as specific to the current Compressor 6.0 Mac App Store edition. Historical product-family CVEs require version review and are not current-window findings.

## Sources

- [Compressor Mac App Store item](https://apps.apple.com/us/app/compressor-encode-media/id6746516157?mt=12) (Third-party platform; exact chart identity, Mac support, seller and feature scope; GET reviewed 2026-12-29 UTC)
- [Apple Compressor 6.0 command-line guide](https://support.apple.com/en-lamr/guide/compressor/cpsr9be73312/mac) (First party; exact executable and two Mac bundle paths; GET reviewed 2026-12-29 UTC)
- [Apple corporate history](https://www.apple.com/ca/newsroom/2026/03/apple-to-celebrate-50-years-of-thinking-different/) (First party; publisher origin; GET reviewed 2026-12-29 UTC)
- [NVD Compressor CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Apple%20Compressor) (Third party; product family and historical versions; GET reviewed 2026-12-29 UTC)
- [NVD Compressor CPE-family CVEs](https://services.nvd.nist.gov/rest/json/cves/2.0?virtualMatchString=cpe%3A2.3%3Aa%3Aapple%3Acompressor%3A%2A) (Third party; no six-month publication; GET reviewed 2026-12-29 UTC)
