---
title: Clocks
slug: gnome-clocks
category: utilities
summary: GNOME desktop world clocks, alarms, stopwatch, and timer.
vendor: GNOME Foundation / GNOME Clocks contributors
website: https://apps.gnome.org/Clocks/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:37:50Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.gnome.clocks
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gnome-clocks
      role: Reviewed Flathub launch process
      source: https://github.com/GNOME/gnome-clocks/blob/51.0/src/meson.build
      source_party: first-party
    paths:
    - value: /app/bin/gnome-clocks
      role: Reviewed Flathub launch executable image
      source: https://github.com/GNOME/gnome-clocks/blob/51.0/src/meson.build
      source_party: first-party
      detect: true
    - value: ~/.var/app/org.gnome.clocks/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Clocks

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Clocks). No exact current NVD CPE was returned for the reviewed Clocks product search; similar names and dependencies are excluded. No exact NVD GNOME Clocks product CPE was returned. Do not substitute GNOME desktop, geocode-glib, libsoup, Fedora package CPEs, or a downstream package listing for product-specific vulnerability evidence.

## Application brief

GNOME Clocks is a local desktop utility for world clocks, alarms, a stopwatch, and timers. It searches a bundled GWeather locations database for cities, can request city-level location via GeoClue, and reverse-geocodes coordinates to find a nearby city. The reviewed org.gnome.clocks Flatpak builds GNOME Clocks 51.0 from source and installs the native /app/bin/gnome-clocks executable. Its Flatpak grants network, audio, Wayland/fallback X11, IPC, and GPU access. The exact reviewed desktop package is for Linux; a GNOME Foundation legal identity does not imply Windows or macOS availability for this package. [Official product](https://apps.gnome.org/Clocks/) (First party); [exact Flathub listing](https://flathub.org/apps/org.gnome.clocks) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.gnome.clocks) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.gnome.clocks/blob/master/org.gnome.clocks.json) declares `gnome-clocks` as its launch command. The Linux process inventory includes `gnome-clocks`, with executable path `/app/bin/gnome-clocks`. The Flatpak per-app data and configuration root is `~/.var/app/org.gnome.clocks/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

World-city lookup against the bundled GWeather locations list and timer/stopwatch work locally. When automatic location is used, [GNOME Clocks asks GeoClue](https://github.com/GNOME/gnome-clocks/blob/51.0/src/geocoding.vala) for city-level coordinates; its geocode-glib 3.26.4 dependency performs reverse geocoding through the [GNOME Nominatim default](https://github.com/GNOME/geocode-glib/blob/3.26.4/geocode-glib/geocode-nominatim.c) at https://nominatim.gnome.org. The manifest allows network, but that shared GNOME host is only a feature-level observation and does not prove Clocks installation. GeoClue itself may derive location through host services with separate telemetry. Correlate /app/bin/gnome-clocks, org.gnome.clocks, location permission, and the user action rather than treating a generic GNOME request as a detector.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The GNOME Project** [on the package listing](https://flathub.org/apps/org.gnome.clocks) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

GNOME Clocks is maintained by GNOME contributors, and the [GNOME Foundation](https://handbook.gnome.org/foundation.html) provides the project legal and financial support. The Foundation was [announced in 2000](https://lists.gnome.org/archives/foundation-announcement/2000-August/msg00132.html) and is registered in the United States. The GNOME Clocks app appears as a distinct core application in early 2010s GNOME releases. GNOME displays a Clocks icon and screenshots on its [official application page](https://apps.gnome.org/Clocks/); an icon or foundation name does not prove a code-signing subject for the reviewed Flatpak. [History source](https://lists.gnome.org/archives/foundation-announcement/2000-August/msg00132.html) (First Party). [Flathub package and icon](https://flathub.org/apps/org.gnome.clocks) (Third party).

## Analyst notes

The exact Flathub manifest pins GNOME Clocks 51.0 and names gnome-clocks as command. Tagged upstream src/meson.build installs executable gnome-clocks to the /app prefix. The Flatpak data root is ~/.var/app/org.gnome.clocks/ and the manifest migrates /org/gnome/clocks/ DConf settings. The tagged app source calls GeoClue and geocode-glib Reverse.resolve_async; the bundled geocode-glib 3.26.4 source sets https://nominatim.gnome.org as its default. NVD exact GNOME Clocks CPE and CVE keyword searches returned zero; CVE-2026-77014 is explicitly a libsoup SoupServer HTTP Range defect, not a Clocks product defect. The GNOME Foundation was publicly announced in August 2000 and is a US-registered California nonprofit; that is organization history, not the GNOME Clocks application launch year. No Linux Flatpak executable signing certificate was established. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review whether automatic location is appropriate for the workforce, how GeoClue obtains and shares coordinates, and whether Nominatim reverse geocoding discloses location-derived data. Check the effective Flatpak network and audio permissions, GNOME desktop notification and alarm reliability, and update ownership for the bundled GNOME runtime and geocode-glib dependency. A broad Fedora security update and a Red Hat CVE listing gnome-clocks as a downstream package refer to a libsoup HTTP-server component issue; no product-specific GNOME Clocks vulnerability or demonstrated exploit path in this Flatpak was verified.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:37:50Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Clocks Flathub package and icon](https://flathub.org/apps/org.gnome.clocks) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.gnome.clocks/blob/master/org.gnome.clocks.json) (Third party)
- [Product-specific executable mapping](https://github.com/GNOME/gnome-clocks/blob/51.0/src/meson.build) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://apps.gnome.org/Clocks/) (First party)
- [Publisher or project history](https://lists.gnome.org/archives/foundation-announcement/2000-August/msg00132.html) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Clocks) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
