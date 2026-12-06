---
title: Shortwave
slug: shortwave
category: multimedia
summary: GNOME internet-radio player with station discovery, recording and network-device playback.
vendor: Felix Häcker / GNOME community
website: https://apps.gnome.org/Shortwave/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:05:38Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/de.haeckerfelix.Shortwave
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: shortwave
      role: Reviewed Flathub launch process
      source: https://gitlab.gnome.org/World/Shortwave/-/blob/5.1.0/src/meson.build
      source_party: first-party
    paths:
    - value: /app/bin/shortwave
      role: Reviewed Flathub launch executable image
      source: https://gitlab.gnome.org/World/Shortwave/-/blob/5.1.0/src/meson.build
      source_party: first-party
    - value: ~/.var/app/de.haeckerfelix.Shortwave/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Shortwave

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Shortwave+internet+radio). No exact current NVD CPE was returned for the reviewed Shortwave product search; similar names and dependencies are excluded.

## Application brief

Shortwave is a Rust/GTK GNOME internet-radio client. It searches a large station directory, plays selected station streams through GStreamer, saves favorite stations, recognizes or records tracks, and can cast audio to compatible network devices. The reviewed de.haeckerfelix.Shortwave Flatpak builds tagged source 5.1.0 from GNOME GitLab. Its first-party Meson source installs the Cargo-built native shortwave executable to the prefix bindir, yielding /app/bin/shortwave for the Flatpak. The package grants network and audio access and scoped XDG Music/GVFS filesystem access. [Official product](https://apps.gnome.org/Shortwave/) (First party); [exact Flathub listing](https://flathub.org/apps/de.haeckerfelix.Shortwave) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/de.haeckerfelix.Shortwave) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/de.haeckerfelix.Shortwave/blob/master/de.haeckerfelix.Shortwave.json) declares `shortwave` as its launch command. The Linux process inventory includes `shortwave`, with executable path `/app/bin/shortwave`. The Flatpak per-app data and configuration root is `~/.var/app/de.haeckerfelix.Shortwave/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The maintainer documents radio-browser.info as the station directory service; media streams connect to station-controlled URLs and may redirect through CDN hosts. Optional Chromecast-style playback adds local-network discovery and receiver traffic. Correlate /app/bin/shortwave and exact Flatpak ID with station lookup, radio stream, local cast destination and recording writes. A radio-browser or station connection alone is not sufficient to establish this app.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Felix Häcker** [on the package listing](https://flathub.org/apps/de.haeckerfelix.Shortwave) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Shortwave is a GNOME community application maintained by Felix Häcker, whose GNOME app page lists Germany. The public GNOME GitLab project was created in December 2018; a first stable release was announced in March 2020. No separate incorporated publisher or certificate signer was established. The GNOME catalog and Flathub display the app icon; that icon is not binary authentication. [History source](https://gitlab.gnome.org/api/v4/projects/World%2FShortwave) (Third Party). [Flathub package and icon](https://flathub.org/apps/de.haeckerfelix.Shortwave) (Third party).

## Analyst notes

The first-party Shortwave 5.1.0 src/meson.build sets custom_target output to meson.project_name() and installs it to bindir; the top-level Meson file sets the Flatpak prefix and bindir. This establishes a native /app/bin/shortwave image. The repository dates to December 2018; first stable release followed in 2020. GNOME lists maintainer Felix Häcker in Germany, which supports creator location, not legal company domicile. No exact product CPE, six-month CVE, or Linux code-signing certificate was verified. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review outbound connections to independently operated radio stations, visibility of the user IP and listening habits, content and music-recording rules, retention of saved tracks, casting to untrusted LAN devices, and codecs/GStreamer updates for untrusted media parsing. The Flatpak grants XDG Music, GVFS, audio and network access; capture user overrides and update ownership. Do not infer a GNOME corporate signer from the app’s GNOME listing.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:05:38Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Shortwave Flathub package and icon](https://flathub.org/apps/de.haeckerfelix.Shortwave) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/de.haeckerfelix.Shortwave/blob/master/de.haeckerfelix.Shortwave.json) (Third party)
- [Product-specific executable mapping](https://gitlab.gnome.org/World/Shortwave/-/blob/5.1.0/src/meson.build) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://flathub.org/apps/de.haeckerfelix.Shortwave) (Third party)
- [Publisher or project history](https://gitlab.gnome.org/api/v4/projects/World%2FShortwave) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Shortwave+internet+radio) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
