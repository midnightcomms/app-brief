---
title: Hidamari
slug: hidamari
category: multimedia
summary: Linux video-wallpaper app supporting local files, streaming URLs, and web pages.
vendor: Jeff Shee
website: https://github.com/jeffshee/hidamari
updated: '2026-12-06'
updated_utc: '2026-12-06T20:12:59Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/io.github.jeffshee.Hidamari
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: hidamari
      role: Reviewed Flathub launch process
      source: https://github.com/jeffshee/hidamari/blob/v3.7/src/meson.build
      source_party: first-party
      command_line_marker: /app/bin/hidamari
    paths:
    - value: /app/bin/hidamari
      role: Reviewed Flathub launch executable image
      source: https://github.com/jeffshee/hidamari/blob/v3.7/src/meson.build
      source_party: first-party
    - value: ~/.var/app/io.github.jeffshee.Hidamari/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Hidamari

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Hidamari). No exact current NVD CPE was returned for the reviewed Hidamari product search; similar names and dependencies are excluded.

## Application brief

Hidamari turns videos or web pages into a Linux desktop wallpaper. Its Python/GTK application uses libVLC for local and streamed video, yt-dlp for selected streaming sources, and WebKitGTK for webpage wallpaper. It can autostart at login, pause on fullscreen or maximized windows, control volume, blur a video frame into a static GNOME wallpaper, and span multiple monitors. The reviewed io.github.jeffshee.Hidamari Flatpak builds upstream v3.7; Meson installs a Python launcher named hidamari under /app/bin. The interpreter may appear as python3 in process telemetry, so identify the full /app/bin/hidamari launcher command line. [Official product](https://github.com/jeffshee/hidamari) (First party); [exact Flathub listing](https://flathub.org/apps/io.github.jeffshee.Hidamari) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/io.github.jeffshee.Hidamari) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/io.github.jeffshee.Hidamari/blob/master/io.github.jeffshee.Hidamari.json) declares `hidamari` as its launch command. The Linux process inventory includes `hidamari`, with executable path `/app/bin/hidamari`. The Flatpak per-app data and configuration root is `~/.var/app/io.github.jeffshee.Hidamari/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The manifest grants network access. Destinations depend on the user-configured streaming video URL or webpage; upstream specifically mentions YouTube via yt-dlp, but the service, CDN hosts, and embedded third-party resources vary. WebKitGTK and libVLC requests may appear in helper or subprocess telemetry rather than under the launcher. No fixed Hidamari-operated telemetry or cloud endpoint was established; a YouTube connection alone is not evidence that Hidamari is installed.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Jeff Shee** [on the package listing](https://flathub.org/apps/io.github.jeffshee.Hidamari) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Jeff Shee publishes Hidamari as an open-source personal project. The public repository began in March 2020 and the README credits contributors and Freepik/Flaticon icon artwork. A company entity, headquarters, founder country, and Flatpak code-signing certificate were not established. [History source](https://api.github.com/repos/jeffshee/hidamari) (Third Party). [Flathub package and icon](https://flathub.org/apps/io.github.jeffshee.Hidamari) (Third party).

## Analyst notes

Exact chart identity is io.github.jeffshee.Hidamari. The manifest command hidamari and upstream v3.7 src/meson.build install /app/bin/hidamari from src/hidamari.in, a Python script. Python, VLC, ffprobe, and WebKit helper processes are context only and not product-specific rule names. The GitHub project was created 2020-03-01; its author's country of origin and an incorporated publisher were not established. The README credits Freepik/Flaticon for icons. No signing certificate was verified for this Flatpak. NVD exact Hidamari CPE and CVE keyword searches returned zero on 2026-12-06. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review persistent background media playback, bandwidth and CPU/GPU use, external streaming URLs, and the security of untrusted web pages rendered as wallpaper. The Flatpak can create xdg-videos/Hidamari, access DRI and X11/PulseAudio, and talk to GNOME Shell extensions, session managers, screensavers, and org.freedesktop.Flatpak. Upstream code invokes flatpak-spawn --host for a fixed GNOME wallpaper settings read; validate host-command access against endpoint policy and current runtime behavior. Review the bundled VLC, yt-dlp, WebKitGTK, and media codecs for updates and license terms.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:12:59Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Hidamari Flathub package and icon](https://flathub.org/apps/io.github.jeffshee.Hidamari) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/io.github.jeffshee.Hidamari/blob/master/io.github.jeffshee.Hidamari.json) (Third party)
- [Product-specific executable mapping](https://github.com/jeffshee/hidamari/blob/v3.7/src/meson.build) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/jeffshee/hidamari/blob/v3.7/README.md) (First party)
- [Publisher or project history](https://api.github.com/repos/jeffshee/hidamari) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Hidamari) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
