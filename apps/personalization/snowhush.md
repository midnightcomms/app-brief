---
title: Snowhush
slug: snowhush
category: personalization
summary: Open-source desktop weather overlay that draws snow, leaves, rain, and blossoms over windows and wallpaper.
vendor: Snowhush project (Mykhailo Bezruchko)
website: https://snowhush.app/
chart_aliases:
- source_type: windows
  source_id: 9P00NQMGBKGP
  name: Snowhush
  identity_source: https://www.microsoft.com/lt-lt/p/snowhush/9p00nqmgbkgp
  corroboration_source: https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9P00NQMGBKGP?market=US&locale=en-US&deviceFamily=Windows.Desktop
  scope_note: Microsoft's live Store catalog maps exact product 9P00NQMGBKGP to MykhailoBezruchko.Snowhush_ks8epqzdw1a72, matching the first-party MSIX manifest and root-level Snowhush.exe staging rule; the current installed versioned leaf is not sampled.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:10:21Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Windows 10 and 11 desktop tray app; Store product 9P00NQMGBKGP uses the MykhailoBezruchko.Snowhush MSIX package, distinct from the unsigned direct installer.
  source: https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9P00NQMGBKGP?market=US&locale=en-US&deviceFamily=Windows.Desktop
  source_party: third-party
- name: macOS
  scope: Native menu-bar app distributed as a signed and notarized DMG; macOS 14 or later according to the project.
  source: https://github.com/mbezruchko/Snowhush
  source_party: first-party
- name: Linux
  scope: Native Wayland app packaged as AppImage, DEB, RPM, and tarball for KDE Plasma 6, Hyprland, Sway, and niri.
  source: https://github.com/mbezruchko/Snowhush/blob/main/RELEASING.md
  source_party: first-party
indicators:
  binaries:
  - value: Snowhush.exe
    role: Main Windows full-trust application and optional startup task in the exact Store MSIX manifest
    source: https://github.com/mbezruchko/Snowhush/blob/main/windows/store/AppxManifest.xml
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\MykhailoBezruchko.Snowhush_
    role: Version-independent Store package prefix derived from Microsoft's exact product-to-family catalog record, the first-party MSIX identity, and its root-level executable staging rule; current installed leaf unsampled.
    source: https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9P00NQMGBKGP?market=US&locale=en-US&deviceFamily=Windows.Desktop
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Snowhush
      role: Main native macOS process, shown in project maintainer's diagnostic guidance
      source: https://github.com/mbezruchko/Snowhush/issues/104
      source_party: first-party
    paths:
    - value: /Applications/Snowhush.app/Contents/MacOS/Snowhush
      role: Installed macOS app executable used in the maintainer's diagnostic guidance
      source: https://github.com/mbezruchko/Snowhush/issues/104
      source_party: first-party
  Linux:
    processes:
    - value: snowhush
      role: Native Linux executable laid down by the project's release packaging script
      source: https://github.com/mbezruchko/Snowhush/blob/main/linux/packaging/package.sh
      source_party: first-party
    paths:
    - value: /usr/bin/snowhush
      role: DEB/RPM/tarball packaged executable; AppImage contains this path under its mounted AppDir
      source: https://github.com/mbezruchko/Snowhush/blob/main/linux/packaging/package.sh
      source_party: first-party
recent_research: []
---

# Snowhush

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Snowhush). No exact Snowhush product CPE was verified. This does not establish that the product has no vulnerabilities.

## Application brief

[Snowhush](https://snowhush.app/) draws configurable snow, rain, leaves, and blossoms across the desktop, window edges, and wallpaper. The [project's product description](https://github.com/mbezruchko/Snowhush/blob/main/PRODUCT.md) identifies native menu-bar/tray clients for macOS, Windows, and Linux. It is a visual overlay, not a remote-management tool. The Windows Store package is a full-trust desktop application and can register an optional startup task, as its [MSIX manifest](https://github.com/mbezruchko/Snowhush/blob/main/windows/store/AppxManifest.xml) states. This distinction matters for endpoint allowlisting: a Store package record and its image path are more specific than a process name alone.

## Endpoint footprint

The [Store MSIX manifest](https://github.com/mbezruchko/Snowhush/blob/main/windows/store/AppxManifest.xml) names package identity `MykhailoBezruchko.Snowhush` and `Snowhush.exe` as both the foreground app and optional startup executable. The [staging script](https://github.com/mbezruchko/Snowhush/blob/main/windows/store/stage.sh) places that executable at the package root. Microsoft's [live catalog response for the exact Store product](https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9P00NQMGBKGP?market=US&locale=en-US&deviceFamily=Windows.Desktop) lists package family `MykhailoBezruchko.Snowhush_ks8epqzdw1a72`, matching the first-party manifest. The staged executable is at the MSIX package root, so the version-independent `C:\Program Files\WindowsApps\MykhailoBezruchko.Snowhush_` prefix is a build-rule-derived image-path hunt when paired with `Snowhush.exe`; no current installed versioned leaf was sampled. Confirm the package family, version, actual image path, and signature with `Get-AppxPackage` and endpoint telemetry. The separate [direct installer](https://github.com/mbezruchko/Snowhush/blob/main/RELEASING.md) is a per-user `Snowhush-Setup.exe` and can use a different install path. It is not silently equated with Store ID `9P00NQMGBKGP`.

On macOS, the [maintainer's diagnostic instructions](https://github.com/mbezruchko/Snowhush/issues/104) invoke `/Applications/Snowhush.app/Contents/MacOS/Snowhush` and filter logs for process `Snowhush`. The [Linux packaging script](https://github.com/mbezruchko/Snowhush/blob/main/linux/packaging/package.sh) installs `snowhush` at `/usr/bin/snowhush` in DEB/RPM/tarball layouts; the AppImage runs the same binary under its mounted AppDir. These observations are platform-specific and should be corroborated with package identity and version.

## Operating system support

The [project release guide](https://github.com/mbezruchko/Snowhush/blob/main/RELEASING.md) describes Windows MSIX/direct installer, a signed and notarized macOS DMG, and Linux Wayland packages. These are separate distributions with different update and signing paths. Mac and Linux process inventories above apply to their native builds, not the Windows chart record.

## Network telemetry

The [release guide](https://github.com/mbezruchko/Snowhush/blob/main/RELEASING.md) says the direct Windows app checks GitHub releases and the macOS app uses a Sparkle appcast. No stable Snowhush-specific endpoint hostname was verified, so broad GitHub traffic is not emitted as a detection indicator. Review process-bound network events only when troubleshooting update behavior; Store-managed updates have a different path.

## Signing certificates

The [maintainer states](https://github.com/mbezruchko/Snowhush/blob/main/RELEASING.md) that the direct Windows installer is unsigned, while Microsoft signs the Store MSIX. The project signs and notarizes its macOS DMG with Developer ID. A current certificate subject, serial, fingerprint, and installed `Snowhush.exe` signature have not been independently verified. Treat these distribution-specific claims separately when assessing a downloaded installer or an installed Store package.

## Company and iconography

Snowhush is an open-source [project by Mykhailo Bezruchko](https://github.com/mbezruchko/Snowhush), published under the MIT license. Its public repository was created in October 2026; that is a project start date, not a company incorporation date. A legal entity and country of origin have not been established from the reviewed sources. The [official website](https://snowhush.app/) and [Store manifest assets](https://github.com/mbezruchko/Snowhush/tree/main/windows/store/Assets) are the current iconography references; this catalog does not copy the artwork.

## Analyst notes

Correlate `Snowhush.exe` with package identity, installed path, owner, and the optional startup task. A copied binary or unsigned direct installer may share the same filename. An overlay can affect screenshots and screen sharing depending on its settings; verify the device owner's intended use and the current [project behavior](https://github.com/mbezruchko/Snowhush/blob/main/PRODUCT.md) before treating it as suspicious. The process and package observations establish presence, not network abuse.

## TPRM intake considerations

**Potential risk.** This full-trust desktop overlay can observe window geometry and display content context, persist at login when enabled, and update through different Store and direct-download channels. It is not described as a remote-access product. The direct Windows installer lacks an Authenticode signature according to the maintainer, creating a stronger provenance check for enterprise deployment.

**Questions and evidence to request.** Confirm the business owner and approved distribution (Store, direct installer, macOS DMG, or Linux package); record package ID, version, source, hash, actual signer or unsigned disposition, update behavior, and rollback plan. Assess whether screenshot and screen-sharing settings affect sensitive workflows. Review the project's data handling, build provenance, vulnerability disclosure, incident contact, support continuity, and offboarding steps. The public repository documents code and packaging but does not establish a contractual service level or company controls.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

A [November 2026 user report](https://github.com/mbezruchko/Snowhush/issues/120) says 28 of 71 antivirus engines flagged a specific `Snowhush-Setup.exe` direct-installer hash. That report concerns the unsigned installer, not the Microsoft Store MSIX; the detection count is the reporter's observation, not an independent malware verdict. In an [earlier installer report](https://github.com/mbezruchko/Snowhush/issues/10), the maintainer attributed a different hash's detection to a false positive. Neither issue verifies the current Store package's signature or endpoint path.

## Sources

- [Official website](https://snowhush.app/) (First party)
- [Project repository and license](https://github.com/mbezruchko/Snowhush) (First party)
- [Project product description](https://github.com/mbezruchko/Snowhush/blob/main/PRODUCT.md) (First party)
- [Release and signing guide](https://github.com/mbezruchko/Snowhush/blob/main/RELEASING.md) (First party)
- [Store MSIX manifest](https://github.com/mbezruchko/Snowhush/blob/main/windows/store/AppxManifest.xml) (First party)
- [Store package staging script](https://github.com/mbezruchko/Snowhush/blob/main/windows/store/stage.sh) (First party)
- [Microsoft Store catalog mapping of product 9P00NQMGBKGP to package family](https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9P00NQMGBKGP?market=US&locale=en-US&deviceFamily=Windows.Desktop) (Third party catalog, checked 2026-12-28 UTC)
- [Linux packaging paths](https://github.com/mbezruchko/Snowhush/blob/main/linux/packaging/package.sh) (First party)
- [macOS process and path diagnostic](https://github.com/mbezruchko/Snowhush/issues/104) (First party maintainer, user report)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Snowhush) (Third party)
- [November direct-installer antivirus report](https://github.com/mbezruchko/Snowhush/issues/120) (Third-party user report in first-party repository)
- [Earlier direct-installer detection and maintainer response](https://github.com/mbezruchko/Snowhush/issues/10) (Third-party user report and first-party maintainer response)
