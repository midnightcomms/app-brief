---
title: Jellyfin Desktop
slug: jellyfin-desktop
category: media
summary: Qt WebEngine and libmpv desktop client for a user-selected Jellyfin media server.
vendor: Jellyfin Project
website: https://github.com/jellyfin/jellyfin-desktop
updated: '2026-12-06'
updated_utc: '2026-12-06T20:00:05Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://github.com/jellyfin/jellyfin-desktop/blob/master/README.md
  source_party: first-party
- name: macOS
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://github.com/jellyfin/jellyfin-desktop/blob/master/README.md
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.jellyfin.JellyfinDesktop
  source_party: third-party
indicators:
  binaries:
  - value: Jellyfin Desktop.exe
    role: Upstream CMake Windows output name at manifest-pinned source tag; verify installed build
    source: https://github.com/jellyfin/jellyfin-desktop/blob/v2.1.0-pre2/CMakeModules/NameConfiguration.cmake
    source_party: first-party
    detect: false
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: jellyfin-desktop
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.jellyfin.JellyfinDesktop/blob/master/org.jellyfin.JellyfinDesktop.yml
      source_party: third-party
    paths:
    - value: /app/bin/jellyfin-desktop
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.jellyfin.JellyfinDesktop/blob/master/org.jellyfin.JellyfinDesktop.yml
      source_party: third-party
    - value: ~/.var/app/org.jellyfin.JellyfinDesktop/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: Jellyfin Desktop
      role: Upstream CMake macOS bundle executable name at manifest-pinned source tag; verify
        installed build
      source: https://github.com/jellyfin/jellyfin-desktop/blob/v2.1.0-pre2/CMakeModules/NameConfiguration.cmake
      source_party: first-party
      detect: false
    paths: []
recent_research: []
---

# Jellyfin Desktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Jellyfin+Desktop). No exact current NVD CPE was returned for the reviewed Jellyfin Desktop product search; similar names and dependencies are excluded.

## Application brief

Jellyfin Desktop renders the Jellyfin server interface through Qt WebEngine and plays server media through libmpv. It supports hardware decoding, audio passthrough, and formats that might otherwise require server transcoding. The reviewed org.jellyfin.JellyfinDesktop Flatpak builds the Qt client from the jellyfin/jellyfin-desktop repository and launches /app/bin/jellyfin-desktop. Its process establishes client presence, not a local Jellyfin server or ownership of the media library. [Official product](https://github.com/jellyfin/jellyfin-desktop) (First party); [exact Flathub listing](https://flathub.org/apps/org.jellyfin.JellyfinDesktop) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://github.com/jellyfin/jellyfin-desktop/blob/master/README.md) (first-party).
- **macOS:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://github.com/jellyfin/jellyfin-desktop/blob/master/README.md) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.jellyfin.JellyfinDesktop) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.jellyfin.JellyfinDesktop/blob/master/org.jellyfin.JellyfinDesktop.yml) declares `jellyfin-desktop` as its launch command. The Linux process inventory includes `jellyfin-desktop`, with executable path `/app/bin/jellyfin-desktop`. The Flatpak per-app data and configuration root is `~/.var/app/org.jellyfin.JellyfinDesktop/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

Additional sourced paths (context only; excluded from detections):

- **Windows context path:** `%LOCALAPPDATA%\Jellyfin Desktop\profiles\` — Upstream-documented profile config/cache/log tree; context only [Source](https://github.com/jellyfin/jellyfin-desktop/blob/master/README.md) (First party).
- **macOS context path:** `~/Library/Application Support/Jellyfin Desktop/profiles/` — Upstream-documented profile configuration tree; context only [Source](https://github.com/jellyfin/jellyfin-desktop/blob/master/README.md) (First party).
- **macOS context path:** `~/Library/Caches/Jellyfin Desktop/profiles/` — Upstream-documented profile cache tree; context only [Source](https://github.com/jellyfin/jellyfin-desktop/blob/master/README.md) (First party).
- **macOS context path:** `~/Library/Logs/Jellyfin Desktop/` — Upstream-documented profile logs tree; context only [Source](https://github.com/jellyfin/jellyfin-desktop/blob/master/README.md) (First party).
- **Linux context path:** `~/.var/app/org.jellyfin.JellyfinDesktop/data/jellyfin-desktop/profiles/` — Upstream-documented Flatpak profile data/cache tree; context only [Source](https://github.com/jellyfin/jellyfin-desktop/blob/master/README.md) (First party).
- **Linux context path:** `~/.var/app/org.jellyfin.JellyfinDesktop/cache/jellyfin-desktop/profiles/` — Upstream-documented Flatpak profile data/cache tree; context only [Source](https://github.com/jellyfin/jellyfin-desktop/blob/master/README.md) (First party).

## Network telemetry

The client connects to a user-configured self-hosted Jellyfin server for authentication, library metadata, artwork, and streamed media. Jellyfin server defaults are HTTP 8096/TCP and optional HTTPS 8920/TCP, but a reverse proxy or custom server can use another port and hostname. The Flatpak grants network access; no fixed Jellyfin-operated client telemetry domain was verified. Attribute connections to the client process and configured server URL; do not treat server-side 7359/UDP discovery as proof this particular client sends those broadcasts.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Jellyfin** [on the package listing](https://flathub.org/apps/org.jellyfin.JellyfinDesktop) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Jellyfin is a volunteer-led open-source project formed in early December 2018 after an Emby fork; it is not a commercial media hosting provider and says it runs no servers for ordinary users. Its contributors are international, so a single country of origin and incorporated publisher were not established. The jellyfish icon and product name are documented by the project and Flathub, but neither establishes a code-signing identity. [History source](https://jellyfin.org/docs/general/about/) (First Party). [Flathub package and icon](https://flathub.org/apps/org.jellyfin.JellyfinDesktop) (Third party).

## Analyst notes

Exact chart identity is org.jellyfin.JellyfinDesktop. The reviewed Flathub manifest pins a Qt client source tag and invokes jellyfin-desktop; upstream CMake sets the Linux output to jellyfin-desktop and Windows/macOS output to Jellyfin Desktop. The upstream README documents per-profile configuration, cache, and log locations. Windows/macOS links are development builds; no signing certificate for them was verified. Do not merge this card with Jellyfin Server, Jellium Desktop, the CEF rewrite, or Jellyfin MPV Shim. The NVD exact product CPE and CVE text searches returned no product-specific matches on 2026-12-06; this is not proof of no defects. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review server ownership and exposure, TLS and certificate validation, account permissions, media licensing, client-side profile/cache/log retention, browser engine and codec update cadence, remote content rendering, and compatibility with server security changes. Jellyfin is volunteer governed, so assess maintenance continuity and the installed build provenance, especially given multiple desktop-client branches and renames.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:00:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Jellyfin Desktop Flathub package and icon](https://flathub.org/apps/org.jellyfin.JellyfinDesktop) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.jellyfin.JellyfinDesktop/blob/master/org.jellyfin.JellyfinDesktop.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/org.jellyfin.JellyfinDesktop/blob/master/org.jellyfin.JellyfinDesktop.yml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/jellyfin/jellyfin-desktop/blob/master/README.md) (First party)
- [Publisher or project history](https://jellyfin.org/docs/general/about/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Jellyfin+Desktop) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
