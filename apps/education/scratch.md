---
title: Scratch
slug: scratch
category: education
summary: Scratch Foundation's offline block-programming editor for creating and sharing interactive projects.
vendor: Scratch Foundation
website: https://scratchfoundation.org/tools
chart_aliases:
- source_type: windows
  source_id: 9PFGJ25JL6X3
  name: Scratch 3
  identity_source: https://www.microsoft.com/bg-bg/p/scratch-3/9pfgj25jl6x3
  corroboration_source: https://displaycatalog.mp.microsoft.com/v7.0/products/9PFGJ25JL6X3?market=US&languages=en-US
  scope_note: Microsoft catalog ID 9PFGJ25JL6X3 maps to ScratchFoundation.ScratchDesktop_wmbdy4q6dbx4t; a 2020 installation and file inventory show the matching x86 WindowsApps family and Scratch Desktop.exe. The current 3.32.1.0 AppX image layout and signer require endpoint verification; the official build matrix now names Scratch.exe.
- source_type: macos
  source_id: '1446785996'
  name: Scratch
  identity_source: https://apps.apple.com/hr/app/scratch/id1446785996
  corroboration_source: https://github.com/scratchfoundation/scratch-desktop/blob/develop/electron-builder.yaml
  scope_note: Apple lookup for item 1446785996 reports bundle ID edu.mit.scratch.scratch-desktop, matching the official Mac App Store build config. A third-party bundle inventory names Scratch 3 as CFBundleExecutable; verify current installed image and signer.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:10:42Z'
supported_os:
- name: Windows
  scope: Official Scratch App for Windows 10 or later. The reviewed Store AppX family has an observed historical x86 installation; current AppX process layout needs endpoint verification. Direct-download editions are separate.
  source: https://scratchfoundation.org/tools
  source_party: first-party
- name: macOS
  scope: Exact Mac App Store item 1446785996, current listing minimum macOS 12.0; its bundle ID matches the official mas build target.
  source: https://itunes.apple.com/lookup?id=1446785996&country=bg
  source_party: third-party
indicators:
  binaries:
  - value: Scratch.exe
    role: Current first-party documented foreground process for Windows Store AppX and other build channels; validate against the installed package family
    source: https://github.com/scratchfoundation/scratch-desktop/blob/develop/docs/windows-build-matrix.md
    source_party: first-party
  - value: Scratch Desktop.exe
    role: Historical 3.6.0.0 x86 Store image observed under the exact ScratchFoundation.ScratchDesktop package family; current image name may differ
    source: https://processchecker.com/file/Scratch%20Desktop.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\ScratchFoundation.ScratchDesktop_
    role: Version-independent prefix of the observed 3.6.0.0 x86 Microsoft Store family; verify version and image on endpoint
    source: https://forospyware.com/t/hace-unos-d%C3%ADas-mi-pc-se-puso-terriblemente-lenta/18669
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Scratch 3
      role: Main Mach-O image named by inspected CFBundleExecutable for the matching Scratch bundle ID
      source: https://doesitarm.com/app/scratch-3/
      source_party: third-party
    paths:
    - value: /Applications/Scratch 3.app/Contents/MacOS/Scratch 3
      role: Bundle image path based on inspected CFBundleExecutable and official Mac App Store productName
      source: https://doesitarm.com/app/scratch-3/
      source_party: third-party
    - value: /Applications/Scratch 3.app
      role: User-reported macOS Scratch Desktop app bundle, not verified against exact Mac App Store item
      source: https://github.com/scratchfoundation/scratch-desktop/issues/570
      source_party: third-party
      detect: false
recent_research: []
windows_process_path_guard: true
---

# Scratch

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Scratch%20Desktop). No exact CPE for the official Scratch Desktop Windows or Mac App Store packages was verified; online Scratch, ScratchJr, and forks are excluded.

## Application brief

[Scratch](https://scratchfoundation.org/tools) is the Scratch Foundation's block-based creative coding environment for stories, games, and animations. The desktop app lets users create projects offline and save or load `.sb3` project files. The [official source repository](https://github.com/scratchfoundation/scratch-desktop) documents an Electron desktop build. Microsoft catalog item `9PFGJ25JL6X3` maps to Windows Store family `ScratchFoundation.ScratchDesktop_wmbdy4q6dbx4t`, current package version 3.32.1.0 for x86 and x64 as reviewed on 2026-12-22 UTC. The historical process and path evidence below is specific to that family, while the present process name comes from the current build documentation. [Apple product lookup](https://itunes.apple.com/lookup?id=1446785996&country=bg) ties Mac App Store item `1446785996` to the official build's `edu.mit.scratch.scratch-desktop` bundle ID.

## Operating system support

The [Foundation's tools page](https://scratchfoundation.org/tools) lists Windows 10+ and macOS 10.13+ for the Scratch App, while the current [Mac App Store item](https://itunes.apple.com/lookup?id=1446785996&country=bg) requires macOS 12.0. Check the channel and version before deploying. ChromeOS and Android support are separate app/distribution modes, and Linux forks or unofficial packages are not attributed to the official desktop app.

## Endpoint footprint

The [official Windows build matrix](https://github.com/scratchfoundation/scratch-desktop/blob/develop/docs/windows-build-matrix.md) identifies `Scratch.exe` as the foreground process for its current AppX, MSI, and NSIS builds. A [2020 system inventory](https://forospyware.com/t/hace-unos-d%C3%ADas-mi-pc-se-puso-terriblemente-lenta/18669) records `C:\Program Files\WindowsApps\ScratchFoundation.ScratchDesktop_3.6.0.0_x86__wmbdy4q6dbx4t`. A [separate file inventory](https://processchecker.com/file/Scratch%20Desktop.exe.html) places `Scratch Desktop.exe` in that exact package's `app` directory. The Microsoft catalog now confirms the same package family for chart item `9PFGJ25JL6X3`. The historical image name and subdirectory must not be projected onto the 3.32.1.0 build without an endpoint check. Correlate a process with package full name, path prefix, version, and signature; a same-named file alone is insufficient.

For Mac, the [official Electron packaging config](https://github.com/scratchfoundation/scratch-desktop/blob/develop/electron-builder.yaml) declares product name `Scratch 3`, app ID `edu.mit.scratch.scratch-desktop`, and a Mac App Store target. [Apple lookup](https://itunes.apple.com/lookup?id=1446785996&country=bg) reports the same bundle ID for the ranked item. A [third-party inspected bundle inventory](https://doesitarm.com/app/scratch-3/) records `CFBundleExecutable` as `Scratch 3` for that ID; an [issue in the official repository](https://github.com/scratchfoundation/scratch-desktop/issues/570) corroborates `/Applications/Scratch 3.app`. The resulting `/Applications/Scratch 3.app/Contents/MacOS/Scratch 3` image selector is product-specific but the inspected inventory is an older version, so verify the current installed path. The [repository README](https://github.com/scratchfoundation/scratch-desktop) documents sandbox telemetry data at `~/Library/Containers/edu.mit.scratch.scratch-desktop/Data/Library/Application Support/Scratch/telemetry.json` for a Mac App Store build; this is a configuration/data lead, not an executable detector.

## Network telemetry

The editor can run offline. Online project sharing, update checks, and optional telemetry may create network events, but no stable hostname unique to the desktop executable was verified. A visit to `scratch.mit.edu` can be browser activity and does not prove the app is installed. Correlate any network events with package identity and a reviewed process path.

## Signing certificates

The [Windows build matrix](https://github.com/scratchfoundation/scratch-desktop/blob/develop/docs/windows-build-matrix.md) says the Store AppX is re-signed by Microsoft Store after submission; a leaf certificate for an installed `Scratch.exe` or `Scratch Desktop.exe` was not verified. The Store listing and installed inventory name Scratch Foundation as publisher, but that is not an Authenticode signer assertion. The Mac App Store listing names Scratch Foundation as seller, but no current macOS Developer ID or Mac App Store certificate fingerprint was established. Verify signatures locally by build and channel.

## Company and iconography

The Scratch Foundation [describes its 2013 founding as Code-to-Learn Foundation](https://medium.com/scratchteam-blog/we-re-changing-our-name-5150e73c6dd9) and 2015 name change; it is a **U.S. nonprofit** with a [Boston-area address in its public materials](https://www.scratchfoundation.org/s/Scratch-15th-Anniversary-Sponsor-Deck.pdf). The [official tools page](https://scratchfoundation.org/tools) and [Store listing](https://apps.apple.com/hr/app/scratch/id1446785996) show the current orange Scratch cat imagery. The icon identifies branding only, not package provenance.

## Analyst notes

The historical WindowsApps observation and current catalog package family support the Windows chart link for item `9PFGJ25JL6X3`. Current AppX image layout and signing remain verification tasks when deploying a rule. The Mac chart item `1446785996` shares its bundle ID with the official build config and inspected image name, but current installed image and signer should still be checked. Keep classroom and child accounts and local files distinct from browser service telemetry.

## TPRM intake considerations

**Potential risk.** Project files can include student names, images, audio, and custom extensions. The desktop editor can be used offline, but projects shared online enter Scratch's moderated service; understand the boundary between local authoring and account-linked publication.

**Questions and evidence to request.** Confirm age/parental consent requirements, school account administration, student-data retention and deletion, project visibility and moderation, extension permissions, telemetry opt-in defaults, incident notification, subprocessors, update channel, offline deployment controls, and how projects and accounts are exported or removed. Request current Store package and signature evidence before approving endpoint detections.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story published in the six months before this review was verified for the official Scratch Desktop packages.

## Sources

- [Scratch Foundation tools and desktop OS requirements](https://scratchfoundation.org/tools) (First party)
- [Scratch Desktop official repository](https://github.com/scratchfoundation/scratch-desktop) (First party)
- [Official Windows build matrix](https://github.com/scratchfoundation/scratch-desktop/blob/develop/docs/windows-build-matrix.md) (First party)
- [Microsoft display catalog product 9PFGJ25JL6X3](https://displaycatalog.mp.microsoft.com/v7.0/products/9PFGJ25JL6X3?market=US&languages=en-US) (Third party; exact Store package identity and version; reviewed 2026-12-22 UTC)
- [Historical installed Scratch Store package family](https://forospyware.com/t/hace-unos-d%C3%ADas-mi-pc-se-puso-terriblemente-lenta/18669) (Third party; 3.6.0.0 x86 WindowsApps path)
- [Historical Scratch Desktop.exe path inventory](https://processchecker.com/file/Scratch%20Desktop.exe.html) (Third party; 3.6.0.0 x86 exact family and image path)
- [Official Electron packaging config](https://github.com/scratchfoundation/scratch-desktop/blob/develop/electron-builder.yaml) (First party)
- [macOS installation path user report](https://github.com/scratchfoundation/scratch-desktop/issues/570) (Third party)
- [Windows Store item 9PFGJ25JL6X3](https://www.microsoft.com/bg-bg/p/scratch-3/9pfgj25jl6x3) (Third party)
- [Mac App Store item 1446785996](https://apps.apple.com/hr/app/scratch/id1446785996) (Third party)
- [Apple lookup for exact Mac bundle ID and current OS minimum](https://itunes.apple.com/lookup?id=1446785996&country=bg) (Third party; reviewed 2026-12-28 UTC)
- [Inspected Scratch 3 macOS bundle metadata](https://doesitarm.com/app/scratch-3/) (Third party; older version, matching bundle ID and executable name; reviewed 2026-12-28 UTC)
- [Foundation founding history](https://medium.com/scratchteam-blog/we-re-changing-our-name-5150e73c6dd9) (First party)
