---
title: darktable
slug: darktable
category: graphics
summary: Non-destructive raw photo processing and collection management for photographers.
vendor: darktable developers
website: https://www.darktable.org/
chart_aliases:
- source_type: linux
  source_id: org.darktable.Darktable
  name: darktable
  identity_source: https://flathub.org/apps/org.darktable.Darktable
  corroboration_source: https://github.com/darktable-org/darktable/blob/master/src/CMakeLists.txt
  scope_note: Exact stable Flathub org.darktable.Darktable package. Distribution and other release channels need
    separate endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact org.darktable.Darktable Flathub desktop Flatpak; other packaging can use different executable paths.
  source: https://flathub.org/apps/org.darktable.Darktable
  source_party: third-party
- name: Windows
  scope: Upstream native release; executable and signer not covered by this Linux Flatpak selector.
  source: https://www.darktable.org/install/
  source_party: first-party
- name: macOS
  scope: Upstream native release; executable and signer not covered by this Linux Flatpak selector.
  source: https://www.darktable.org/install/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: darktable
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/org.darktable.Darktable/blob/master/org.darktable.Darktable.json
      source_party: third-party
    paths:
    - value: /app/bin/darktable
      role: Upstream CMake installs the darktable target to CMAKE_INSTALL_BINDIR
      source: https://github.com/darktable-org/darktable/blob/master/src/CMakeLists.txt
      source_party: first-party
    - value: ~/.var/app/org.darktable.Darktable/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# darktable

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=darktable). The reviewed NVD search returned no exact current CPE for darktable scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/org.darktable.Darktable) and [exact package manifest](https://github.com/flathub/org.darktable.Darktable/blob/master/org.darktable.Darktable.json) establish the Linux desktop product identity. darktable manages a photo library and develops camera raw files in lighttable and darkroom workflows. It includes catalog, metadata, tethering, geotagging, print, and slideshow functions. The exact chart identity is the `org.darktable.Darktable` Flatpak; Flathub explicitly calls this a community package unverified by the upstream developers.

## Operating system support

This card covers the **Linux** desktop Flatpak `org.darktable.Darktable`. The [package listing](https://flathub.org/apps/org.darktable.Darktable) and [manifest](https://github.com/flathub/org.darktable.Darktable/blob/master/org.darktable.Darktable.json) establish that OS and channel. Other Linux distribution builds may differ. The upstream download page lists native Windows and macOS builds alongside Linux. This card’s endpoint selector is limited to the unverified community Flathub package; no Windows or macOS process path was admitted.

## Endpoint footprint

The exact manifest declares `org.darktable.Darktable` and launch command `darktable` and builds the upstream desktop application. `/app/bin/darktable` is the expected Flatpak launch image. The manifest grants host filesystem, network, device, color manager, and desktop file-service access. Camera tethering or import helper processes are not distinctive proof of the GUI; validate the installed ref and executable path. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/org.darktable.Darktable/`; that folder is context rather than an executable indicator.

The official macOS application is a separate distribution; its bundle process and image path remain a research gap for this Linux Flatpak review.

## Network telemetry

Some workflows can fetch geolocation or online resources or access network-mounted photo libraries, and the manifest grants network access. Destinations depend on settings and user data. No exclusive darktable endpoint was verified; correlate process, selected feature, and remote host.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/org.darktable.Darktable/blob/master/org.darktable.Darktable.json) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

The upstream project is maintained by the darktable developer community. Flathub’s camera-aperture icon and screenshots identify the software visually, but the package is marked unverified by upstream. An incorporated vendor, founding date, and country were not established.

## Analyst notes

Use the exact Flatpak ID `org.darktable.Darktable` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** The application can read and write a broad photo library, including sensitive images and location metadata. Raw parsers and import paths process untrusted files; camera-device access adds host exposure.

**Questions and evidence to request.** Record approved image repositories, geotag handling, camera-device permissions, host filesystem scope, third-party presets/plugins, package origin, update owner, and retention of raw originals and exports.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://www.darktable.org/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.darktable.Darktable) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/org.darktable.Darktable/blob/master/org.darktable.Darktable.json) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/darktable-org/darktable) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [Upstream desktop downloads](https://www.darktable.org/install/) (First party; Windows and macOS support; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/darktable-org/darktable/blob/master/src/CMakeLists.txt) (First party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
