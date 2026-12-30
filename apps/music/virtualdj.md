---
title: VirtualDJ
slug: virtualdj
category: music
summary: Atomix Development's Mac DJ workstation for mixing audio, video, karaoke, effects, controllers, and streamed tracks.
vendor: Atomix Development FZE
website: https://www.virtualdj.com/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:42:06Z'
supported_os:
- name: macOS
  scope: Mac App Store desktop item 1061963639; vendor-download Mac and Windows builds may differ in packaging, version, entitlements, and paths.
  source: https://apps.apple.com/us/app/virtualdj/id1061963639?mt=12
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: VirtualDJ
      role: macOS application image observed in a user crash report on the vendor forum; require the exact app-bundle image path.
      source: https://virtualdj.com/forums/261163/VirtualDJ_Technical_Support/my_VDJ_is_opening_and_shutting_down_immediately____any_idea_.html
      source_party: third-party
      image_path_guard: /Applications/VirtualDJ.app/Contents/MacOS/VirtualDJ
    paths:
    - value: /Applications/VirtualDJ.app/Contents/MacOS/VirtualDJ
      role: Exact application image path from the vendor-hosted crash report; version and installation channel should be corroborated on the endpoint.
      source: https://virtualdj.com/forums/261163/VirtualDJ_Technical_Support/my_VDJ_is_opening_and_shutting_down_immediately____any_idea_.html
      source_party: third-party
      detect: false
    - value: /Users/Shared/VirtualDJ
      role: Possible legacy shared-data directory; omitted from active detection because it was not verified for the current App Store package.
      source: https://www.virtualdj.com/wiki/MAC%20User%20Folder.html
      source_party: first-party
      detect: false
recent_research: []
chart_aliases:
- source_type: macos
  source_id: '1061963639'
  name: VirtualDJ
  identity_source: https://apps.apple.com/bg/app/virtualdj/id1061963639
  corroboration_source: https://virtualdj.com/forums/261163/VirtualDJ_Technical_Support/my_VDJ_is_opening_and_shutting_down_immediately____any_idea_.html
  scope_note: The ranked Mac App Store item is VirtualDJ by Atomix Development FZE. A same-product Mac crash report gives the exact VirtualDJ process and /Applications/VirtualDJ.app/Contents/MacOS/VirtualDJ image, but it does not establish an App Store receipt. Confirm bundle ID, installed channel, version, and signature before Store-specific attribution.
---

# VirtualDJ

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=VirtualDJ). The reviewed NVD name search did not establish a current Atomix VirtualDJ macOS application CPE tied to App Store item 1061963639. Historical Virtual DJ VDJ records under another publisher must not be mapped to this build by name alone.

## Application brief

[VirtualDJ](https://www.virtualdj.com/) is a DJ workstation that mixes audio, music video, and karaoke, with beat matching, effects, recording, broadcasting, controller support, and optional plugins. The [Mac App Store item 1061963639](https://apps.apple.com/us/app/virtualdj/id1061963639?mt=12) describes stems separation, controller integration, scripted skins and effects, live streaming connections, and playlist/library features. These capabilities can open local media, invoke downloaded plugins, and transmit mixes, so installation and behavior should be evaluated together.

## Operating system support

The reviewed chart identity is **macOS**. Atomix also [publishes a Windows build](https://virtualdj.com/download/), but this Mac image evidence does not establish a Windows path or a Windows Store package. Vendor-download and Mac App Store editions may have different entitlements and update channels.

## Endpoint footprint

A [2024 vendor-forum crash report](https://virtualdj.com/forums/261163/VirtualDJ_Technical_Support/my_VDJ_is_opening_and_shutting_down_immediately____any_idea_.html) records process `VirtualDJ`, bundle ID `com.atomixproductions.virtualdj`, and image `/Applications/VirtualDJ.app/Contents/MacOS/VirtualDJ` on macOS 15. The active Mac hunt requires that full image path, not the common word `VirtualDJ` alone. A [2026 technical review of the Mac bundle](https://github.com/monomadic/virtualdj-api-reference/blob/master/docs/Plugin%20SDK.md) describes a Mac App Store-style VirtualDJ application, but it is third-party local observation rather than proof of the current ranked package's exact executable. Verify App Store receipt or bundle metadata on the endpoint for channel attribution.

## Network telemetry

The app can connect to licensed music services and broadcast streams, and some features may check licenses or download assets. No fixed hostname was established as exclusive to Mac App Store item 1061963639. A hit on a music provider or VirtualDJ web domain alone is insufficient for installation; correlate with the guarded image and application activity.

## Signing certificates

The App Store lists **Atomix Development FZE** as developer. No current Developer ID or Mac App Store leaf certificate subject, serial, or fingerprint was established for the reviewed binary. Obtain code-signing details from the installed Mac bundle before a signer-based hunt.

## Company and iconography

[Atomix Development's company history](https://www.virtualdj.com/atomixproductions/) says the organization was established in **1996 as a French startup** and names Stephane Clavel as founder. The current Mac App Store seller is **Atomix Development FZE**; that current legal seller's incorporation date and jurisdiction are distinct from the original organization's origin and were not independently established here. Its recognizable dark turntable and waveform branding appears on the official product site and App Store card, but artwork is not an endpoint identifier.

## Analyst notes

Review whether this software is authorized for media work, and distinguish benign mixing from use of unapproved plugins, local media import, or public broadcasting. The full-image predicate reduces unrelated process-name matches. A missing process hit cannot rule out an installed but closed app. Confirm installed version, bundle ID, channel, and license on the endpoint.

## TPRM intake considerations

**Potential risk.** Plugins, skins, media decoders, and streaming integrations expand the content and supplier footprint. Broadcast and recording functions can transmit or retain sensitive audio and video. Controller and device permissions may be unnecessary on general office endpoints.

**Questions and evidence to request.** Confirm update channel and patch cadence, supported macOS releases, plugin review process, media parsing security, license telemetry, streaming and broadcast destinations, user data storage, recording retention, privacy terms, incident notification, and whether Mac App Store builds receive the same fixes as vendor-download builds.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:42:06Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security story published in the six-month window was verified as specific to this Mac App Store edition. Evaluate any future advisory against installed version and package channel before attributing it to the chart item.

## Sources

- [Mac App Store VirtualDJ](https://apps.apple.com/us/app/virtualdj/id1061963639?mt=12) (Third-party platform; exact chart identity, features, developer, macOS scope; GET reviewed 2026-12-29 UTC)
- [VirtualDJ download page](https://virtualdj.com/download/) (First party; current Windows and macOS availability; GET reviewed 2026-12-29 UTC)
- [VirtualDJ macOS crash report](https://virtualdj.com/forums/261163/VirtualDJ_Technical_Support/my_VDJ_is_opening_and_shutting_down_immediately____any_idea_.html) (Third-party user report hosted by vendor; exact process, bundle ID, and full image path; GET reviewed 2026-12-29 UTC)
- [VirtualDJ Mac technical review](https://github.com/monomadic/virtualdj-api-reference/blob/master/docs/Plugin%20SDK.md) (Third party; 2026 app bundle and distribution context; GET reviewed 2026-12-29 UTC)
- [Atomix Development company history](https://www.virtualdj.com/atomixproductions/) (First party; original French startup and timeline; GET reviewed 2026-12-29 UTC)
- [Atomix press page](https://virtualdj.com/press/wmc2010.html) (First party; alternate 2000 organization milestone; GET reviewed 2026-12-29 UTC)
