---
title: Kodi
slug: kodi
category: media
summary: Open-source media center for local, network, and internet video, music, and pictures.
vendor: Kodi Foundation / Team Kodi
website: https://kodi.tv/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:19:34Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://kodi.tv/download/
  source_party: first-party
- name: macOS
  scope: Kodi macOS GUI image reviewed in v21 and subsequent project issue updates.
  source: https://kodi.tv/download/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/tv.kodi.Kodi
  source_party: third-party
- name: Android
  scope: Official platform availability; endpoint indicators for this OS were not reviewed here.
  source: https://kodi.tv/download/
  source_party: first-party
- name: iOS
  scope: Official platform availability; endpoint indicators for this OS were not reviewed here.
  source: https://kodi.tv/download/
  source_party: first-party
- name: tvOS
  scope: Official platform availability; endpoint indicators for this OS were not reviewed here.
  source: https://kodi.tv/download/
  source_party: first-party
- name: webOS
  scope: Official platform availability; endpoint indicators for this OS were not reviewed here.
  source: https://kodi.tv/download/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Kodi
      role: Observed Kodi v21 and later macOS GUI image
      source: https://github.com/xbmc/xbmc/issues/25268
      source_party: third-party
    paths:
    - value: /Applications/Kodi.app/Contents/MacOS/Kodi
      role: Observed Kodi v21 and later macOS GUI image
      source: https://github.com/xbmc/xbmc/issues/25268
      source_party: third-party
  Linux:
    processes:
    - value: kodi.bin
      role: Reviewed Flathub launch process
      source: https://github.com/xbmc/xbmc/blob/21.3-Omega/cmake/scripts/linux/Install.cmake
      source_party: first-party
    paths:
    - value: /app/lib/kodi/kodi.bin
      role: Reviewed Flathub launch executable image
      source: https://github.com/xbmc/xbmc/blob/21.3-Omega/cmake/scripts/linux/Install.cmake
      source_party: first-party
    - source_party: third-party
      value: /app/bin/kodi
      detect: false
      source: https://github.com/flathub/tv.kodi.Kodi/blob/master/patches/kodi.sh.in.patch
      role: Flatpak launch shell script; it dispatches to the native kodi.bin image.
    - value: ~/.var/app/tv.kodi.Kodi/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: Kodi 22 "Piers" RC 2
  url: https://kodi.tv/article/kodi-22-piers-rc-2/
  published_utc: '2026-11-12'
  scope_note: First-party prerelease note says version 22 RC 2 fixed buffer overflows in SMB discovery
    and closed-caption processing and changed UPnP path handling. It does not assign a CVE or
    establish exposure or a fix in the reviewed stable 21.3-Omega Flatpak.
---

# Kodi

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:kodi:kodi:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kodi). NVD has the product family a:kodi:kodi; match affected versions to the installed Flathub build. Use NVD application family a:kodi:kodi for this media-center product. Exclude Kohana KodiCMS, NASA Kodiak, Kodi add-on-only records, kernel/codec dependencies, and unverified derivative products.

## Application brief

Kodi is a 10-foot-interface media center that indexes and plays user-supplied video, music, photos, podcasts, and streams from disks, network shares, and internet sources. It supports extensible Python and binary add-ons, library metadata and artwork, playback and remote-control services. The reviewed tv.kodi.Kodi Flathub manifest builds upstream Kodi 21.3-Omega from pinned commit a3a448d26b8d560a65655dab2cd122994dc4e146. The Flatpak command /app/bin/kodi is a shell launcher; Kodi’s Linux install script starts the native /app/lib/kodi/kodi.bin image. The package includes substantial media decoding and add-on dependencies. A media stream or add-on request alone cannot establish installed Kodi. [Official product](https://kodi.tv/) (First party); [exact Flathub listing](https://flathub.org/apps/tv.kodi.Kodi) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://kodi.tv/download/) (first-party).
- **macOS:** Kodi macOS GUI image reviewed in v21 and subsequent project issue updates. [Source](https://github.com/xbmc/xbmc/issues/25268) (Third party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/tv.kodi.Kodi) (third-party).
- **Android:** Official platform availability; endpoint indicators for this OS were not reviewed here. [Source](https://kodi.tv/download/) (first-party).
- **iOS:** Official platform availability; endpoint indicators for this OS were not reviewed here. [Source](https://kodi.tv/download/) (first-party).
- **tvOS:** Official platform availability; endpoint indicators for this OS were not reviewed here. [Source](https://kodi.tv/download/) (first-party).
- **webOS:** Official platform availability; endpoint indicators for this OS were not reviewed here. [Source](https://kodi.tv/download/) (first-party).

## Endpoint footprint

A [Kodi macOS issue with v21 and later nightly observations](https://github.com/xbmc/xbmc/issues/25268) invokes `/Applications/Kodi.app/Contents/MacOS/Kodi`; a [v21.1 crash report](https://github.com/xbmc/xbmc/issues/25761) records `Kodi` as the process at that path. The macOS GUI image is distinct from the Linux Flatpak `kodi.bin` image. Add-ons and user-selected media locations should be assessed separately.

The reviewed [Flatpak manifest](https://github.com/flathub/tv.kodi.Kodi/blob/master/tv.kodi.Kodi.yml) declares `kodi` as its launch command. The Linux process inventory includes `kodi.bin`, with executable path `/app/lib/kodi/kodi.bin`. The Flatpak per-app data and configuration root is `~/.var/app/tv.kodi.Kodi/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

Additional sourced paths (context only; excluded from detections):

- **Linux context path:** `~/.var/app/tv.kodi.Kodi/data` — Per-user Flatpak profile root for library databases, settings, add-ons, and cache; presence context only. [Source](https://kodi.wiki/view/Kodi_data_folder) (First party).

## Network telemetry

The reviewed Flatpak grants network access. Kodi can retrieve media streams, add-on and metadata updates, cover art, and content from SMB, NFS, UPnP, WebDAV, HTTP(S), and other configured sources. Optional local services include HTTP remote control (commonly TCP 8080, disabled by default), JSON-RPC TCP (default 9090 when enabled), EventServer (commonly UDP 9777), Avahi/Zeroconf discovery, UPnP, and AirPlay. Ports and destinations vary by settings and content, so pair traffic with /app/lib/kodi/kodi.bin, the exact Flatpak identity, service configuration, and the media source before treating it as Kodi presence. The manifest enables libmicrohttpd, Avahi, and AirTunes support but those build options alone do not prove a listener is active.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Team Kodi** [on the package listing](https://flathub.org/apps/tv.kodi.Kodi) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Kodi is developed by the volunteer Team Kodi and overseen by the Kodi Foundation, a US registered nonprofit founded as the XBMC Foundation in January 2009. The media-center project began as Xbox Media Player/XBMC in 2002 and was renamed Kodi for version 14. Its official website and exact Flathub listing show the angular blue Kodi mark; that icon is catalog metadata, not a signer certificate. The Foundation is separate from third-party add-on publishers and media services. [History source](https://kodi.tv/article/xbmc-foundation/) (First Party). [Flathub package and icon](https://flathub.org/apps/tv.kodi.Kodi) (Third party).

## Analyst notes

The Kodi/XBMC project traces to 2002, while the governing XBMC Foundation was established on 2009-01-16 as a US nonprofit; the top-level year and country describe the legal organization. The Foundation oversees trademarks, finances, and governance, while volunteer Team Kodi develops the code. The charted Flatpak is a Linux package at version 21.3-Omega; other platform binaries and paths differ. Kodi 22 Piers RC 2 release notes from 2026-11-12 mention SMB discovery and closed-caption buffer-overflow fixes, but do not assign CVEs or establish whether this stable 21.3 Flatpak is affected. NVD lists the exact cpe:2.3:a:kodi:kodi family and six older product CVEs, with none published in the six-month window. The recent keyword match CVE-2026-138914 is a Linux-kernel decoder issue, not a Kodi product CVE. A verified code-signing certificate for the reviewed Linux Flatpak was not established. The reviewed Linux and macOS executable inventories provide presence leads; confirm package provenance, version, and local context before attribution. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Record media ownership and licensed content sources, user profiles, media-library metadata, network-share credentials, backup and retention of the Kodi data folder, and who can install add-ons or repositories. Review Python/binary add-on provenance and patching because they extend the player with code; do not assume unofficial repositories have the same review as the official add-on catalog. Disable unused inbound HTTP, JSON-RPC, EventServer, and discovery features, require web authentication, and prevent internet exposure. The Linux Flatpak grants network, all devices, Bluetooth, music/pictures/videos, and common removable-media mount paths; assess that access against managed endpoint policy.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-06 through 2026-12-06 UTC and associated with the mapped CPE family; checked 2026-12-06T20:12:59Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

- [Kodi 22 "Piers" RC 2](https://kodi.tv/article/kodi-22-piers-rc-2/) (2026-11-12 UTC): First-party prerelease note says version 22 RC 2 fixed buffer overflows in SMB discovery and closed-caption processing and changed UPnP path handling. It does not assign a CVE or establish exposure or a fix in the reviewed stable 21.3-Omega Flatpak.

## Sources

- [Kodi Flathub package and icon](https://flathub.org/apps/tv.kodi.Kodi) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/tv.kodi.Kodi/blob/master/tv.kodi.Kodi.yml) (Third party)
- [Product-specific executable mapping](https://github.com/xbmc/xbmc/blob/21.3-Omega/cmake/scripts/linux/Install.cmake) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://kodi.tv/download/) (First party)
- [Publisher or project history](https://kodi.tv/article/xbmc-foundation/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kodi) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
