---
title: Video Player
slug: gnome-showtime
category: multimedia
summary: GNOME desktop video player with subtitles, playback-speed control, and screenshots.
vendor: The GNOME Project
website: https://apps.gnome.org/Showtime/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:20:13Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.gnome.Showtime
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: showtime
      role: Reviewed Flathub launch process
      source: https://github.com/GNOME/showtime/blob/50.1.1/showtime/meson.build
      source_party: first-party
      command_line_marker: /app/bin/showtime
    paths:
    - value: /app/bin/showtime
      role: Reviewed Flathub launch executable image
      source: https://github.com/GNOME/showtime/blob/50.1.1/showtime/meson.build
      source_party: first-party
    - value: ~/.var/app/org.gnome.Showtime/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Video Player

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Showtime). No exact current NVD CPE was returned for the reviewed Video Player product search; similar names and dependencies are excluded.

## Application brief

Showtime is displayed as Video Player in GNOME. It uses Python, GTK4/libadwaita, and GStreamer GstPlay to open videos in a minimal window. The GNOME app page documents fullscreen, playback speed, multiple audio and subtitle tracks, and screenshots; project documentation also describes optional resume position and file-manager or command-line opening. The reviewed org.gnome.Showtime Flatpak builds GNOME source 50.1.1. Its Meson build installs the Python entry script showtime in the application bindir, yielding /app/bin/showtime. Python and GStreamer helper processes are dependencies, not product-specific names. [Official product](https://apps.gnome.org/Showtime/) (First party); [exact Flathub listing](https://flathub.org/apps/org.gnome.Showtime) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.gnome.Showtime) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.gnome.Showtime/blob/master/org.gnome.Showtime.json) declares `showtime` as its launch command. The Linux process inventory includes `showtime`, with executable path `/app/bin/showtime`. The Flatpak per-app data and configuration root is `~/.var/app/org.gnome.Showtime/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed Flatpak grants no --share=network permission, and no fixed GNOME-hosted playback or telemetry endpoint was established. It accepts media supplied by the user or file manager and relies on GStreamer for decoding; network-mounted files may involve the host mount service rather than a direct Showtime connection. A user override or alternative distro package can change effective access. Do not attribute general network media traffic to Showtime without process, package, and user-action correlation.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The GNOME Project** [on the package listing](https://flathub.org/apps/org.gnome.Showtime) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Showtime is maintained in the GNOME project; the GNOME app page names Laura Kramolis as maintainer and provides its video-player icon. GNOME was founded in 1997 by Mexican developers Miguel de Icaza and Federico Mena, is now a global contributor community, and is supported by the separate GNOME Foundation. The app build is GPL-3.0-or-later and no Flatpak-specific corporate signer was established. [History source](https://www.gnome.org/about/) (First Party). [Flathub package and icon](https://flathub.org/apps/org.gnome.Showtime) (Third party).

## Analyst notes

Exact chart identity is org.gnome.Showtime, rendered as Video Player. The Flatpak manifest command showtime and source tag 50.1.1 showtime/meson.build install /app/bin/showtime; showtime/showtime.in is a Python shebang script. Some process telemetry may show python3, so use the unique /app/bin/showtime launcher name or full command-line marker, not generic Python. The manifest has DRI, Wayland, fallback-X11, PulseAudio and IPC grants but no network grant. No code-signing certificate for this Flatpak was verified. GNOME began in 1997 with Mexican founders and now operates internationally. NVD exact GNOME Showtime CPE search returned zero. Product-name CVE search found CVE-2026-64590, but that NVD record explicitly concerns Linux kernel udmabuf and merely mentions Showtime as an example playback workload; it is excluded from the Showtime product CVE count. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review intake of untrusted media and subtitle files, GStreamer codec and runtime patch cadence, local screenshot storage, resume-history privacy, file-manager portal access, and GPU/DRI exposure. Confirm whether workstation policy permits playback of restricted content and whether the installed Flatpak has local permission overrides. GNOME is a community project backed by a separate nonprofit foundation; procurement should identify the distribution/support channel and its update owner.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:20:13Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Video Player Flathub package and icon](https://flathub.org/apps/org.gnome.Showtime) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.gnome.Showtime/blob/master/org.gnome.Showtime.json) (Third party)
- [Product-specific executable mapping](https://github.com/GNOME/showtime/blob/50.1.1/showtime/meson.build) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://apps.gnome.org/Showtime/) (First party)
- [Publisher or project history](https://www.gnome.org/about/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Showtime) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
