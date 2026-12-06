---
title: Rufin
slug: rufin
category: media
summary: Native music player for local libraries, shares, and media servers.
vendor: screwy and Rufin contributors
website: https://rufin.app/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:25:10Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://github.com/rufin-app/rufin/blob/v0.21.0/README.md
  source_party: first-party
- name: macOS
  scope: Official macOS app bundle; project Info.plist identifies the executable name.
  source: https://github.com/rufin-app/rufin/blob/v0.21.0/README.md
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/app.rufin.rufin
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: rufin
      role: Main macOS executable named by project CFBundleExecutable
      source: https://github.com/rufin-app/rufin/blob/master/packaging/macos/Info.plist.in
      source_party: first-party
    paths:
    - value: /Applications/Rufin.app/Contents/MacOS/rufin
      role: Official bundle executable when installed in Applications
      source: https://github.com/rufin-app/rufin/blob/master/packaging/macos/Info.plist.in
      source_party: first-party
  Linux:
    processes:
    - value: rufin
      role: Reviewed Flathub launch process
      source: https://github.com/rufin-app/rufin/blob/v0.21.0/CMakeLists.txt
      source_party: first-party
    paths:
    - value: /app/bin/rufin
      role: Reviewed Flathub launch executable image
      source: https://github.com/rufin-app/rufin/blob/v0.21.0/CMakeLists.txt
      source_party: first-party
      detect: true
    - value: ~/.var/app/app.rufin.rufin/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Rufin

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Rufin+music+player). No exact current NVD CPE was returned for the reviewed Rufin product search; similar names and dependencies are excluded. No exact NVD CPE was returned for this Rufin music player. Avoid homonymous people/products and separate media-server or GStreamer dependency identifiers.

## Application brief

Rufin is a GTK4/libadwaita music player with a Rust core and GStreamer playback. It combines local folders, WebDAV/Nextcloud, SMB, Jellyfin, Emby, Navidrome/OpenSubsonic, and Plex libraries, with metadata editing, lyrics/artwork lookup, scrobbling, internet radio, UPnP/Chromecast output, and optional shared listening. Rufin Connect can synchronize source credentials, playlists, preferences, and history between paired devices; it also has a headless mode and web-control surface. The reviewed app.rufin.rufin Flatpak builds upstream v0.21.0 from source. Its tagged CMake installs the native /app/bin/rufin executable; this is the exact current Flatpak ID. The former io.github.screwys.Rufin identity and paths are historical and must not be used as current package evidence. [Official product](https://rufin.app/) (First party); [exact Flathub listing](https://flathub.org/apps/app.rufin.rufin) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://github.com/rufin-app/rufin/blob/v0.21.0/README.md) (first-party).
- **macOS:** Official macOS app bundle; project Info.plist identifies the executable name. [Source](https://github.com/rufin-app/rufin/blob/v0.21.0/README.md) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/app.rufin.rufin) (third-party).

## Endpoint footprint

The current [project macOS Info.plist template](https://github.com/rufin-app/rufin/blob/master/packaging/macos/Info.plist.in) sets `CFBundleExecutable` to `rufin`. Its [installation instructions](https://github.com/rufin-app/rufin/blob/v0.21.0/README.md) identify `Rufin.app` under `/Applications` for the DMG route, yielding `/Applications/Rufin.app/Contents/MacOS/rufin`. This refers to the current rufin-app project, not the former screwys Flatpak identity. (First party).

The reviewed [Flatpak manifest](https://github.com/flathub/app.rufin.rufin/blob/master/app.rufin.rufin.json) declares `rufin` as its launch command. The Linux process inventory includes `rufin`, with executable path `/app/bin/rufin`. The Flatpak per-app data and configuration root is `~/.var/app/app.rufin.rufin/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Rufin can access user-configured WebDAV/Nextcloud, SMB, Jellyfin, Emby, Navidrome/OpenSubsonic, and Plex servers; local library playback need not contact a remote server. Optional lyrics, artwork, radio, scrobbling, Discord Rich Presence, UPnP/Chromecast, Rufin Connect, and Rooms add network flows. The project says Rufin Connect/Rooms use end-to-end encrypted Iroh peer links and a chosen relay when direct connectivity fails; it can synchronize through local, WebDAV, or SMB storage. Its headless/web-control mode may expose a local service if enabled. There is no one fixed FQDN for presence: correlate /app/bin/rufin and app.rufin.rufin with configured servers, chosen relays, local data, and enabled features.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **screwy** [on the package listing](https://flathub.org/apps/app.rufin.rufin) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Rufin is a GPL-3.0 open-source project led by the developer screwy and a contributor community, with no verified incorporated publisher or country of origin. The first public GitHub repository dates to 2026. The first-party README credits Commenter25 with its distinctive icon, licensed CC-BY-SA-3.0. Rufin is independent from the music-server vendors whose APIs it uses. The release-tag GPG key, icon credit, and Flathub developer display name do not establish a Linux executable certificate subject. [History source](https://api.github.com/repos/rufin-app/rufin) (Third Party). [Flathub package and icon](https://flathub.org/apps/app.rufin.rufin) (Third party).

## Analyst notes

The app.rufin.rufin Flathub manifest pins upstream tag v0.21.0 at commit 0f61c246180d94bdf60119e294ee1312f7b60cea, sets CMAKE_INSTALL_PREFIX=/app, and runs cmake --install. Tagged CMake installs the rufin executable to CMAKE_INSTALL_BINDIR, giving /app/bin/rufin. The source also builds rufin-controller but does not install it in this Flatpak, so it is excluded from process indicators. First-party README lists ~/.var/app/app.rufin.rufin/ as the Flatpak data root. NVD exact Rufin music-player CPE and six-month product-name CVE queries returned zero records. Repository metadata shows creation on May 15, 2026, consistent with first Flathub appearance in May; it is not an incorporated-company founding date. The old io.github.screwys.Rufin package and its data folder are a historical migration, not a synonym for this chart identity. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review source-server and SMB/WebDAV credentials, library file write permissions, metadata and listening-history disclosure, remote and relay choices, Rufin Connect pairing and encryption claims, shared-room invitations, optional web-control authentication and bind address, local network discovery/casting, third-party metadata/scrobble services, and update provenance. The current Flatpak grants network, audio, graphics, and a Discord IPC directory. The upstream security policy describes GPG-signed release tags and verification before builds; that is supply-chain provenance, not proof that this Flatpak binary has a conventional code-signing certificate. The README says macOS users must clear quarantine for direct builds, which is relevant to intake but not this Linux package. No product-specific CVE or six-month security advisory was verified.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:28:18Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Rufin Flathub package and icon](https://flathub.org/apps/app.rufin.rufin) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/app.rufin.rufin/blob/master/app.rufin.rufin.json) (Third party)
- [Product-specific executable mapping](https://github.com/rufin-app/rufin/blob/v0.21.0/CMakeLists.txt) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/rufin-app/rufin/blob/v0.21.0/README.md) (First party)
- [Publisher or project history](https://api.github.com/repos/rufin-app/rufin) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Rufin+music+player) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
