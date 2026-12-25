---
title: Strawberry Music Player
slug: strawberry-music-player
category: music
summary: Open-source desktop music library and playback application with local collection management and optional online metadata and streaming integrations.
vendor: Strawberry Music Player project
website: https://www.strawberrymusicplayer.org/
updated: '2026-12-25'
updated_utc: '2026-12-25T16:40:36Z'
supported_os:
- name: Linux
  scope: Community-maintained Flathub desktop package org.strawberrymusicplayer.strawberry; the reviewed process and paths apply to this Flatpak build.
  source: https://flathub.org/apps/org.strawberrymusicplayer.strawberry
  source_party: third-party
- name: Windows
  scope: Project offers separate sponsor-supported builds; no Windows image or installer layout is asserted by this Linux Flatpak brief.
  source: https://www.strawberrymusicplayer.org/
  source_party: first-party
- name: macOS
  scope: Project offers separate sponsor-supported builds; no macOS executable or bundle layout is asserted by this Linux Flatpak brief.
  source: https://www.strawberrymusicplayer.org/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: strawberry
      role: Main player executable installed by the reviewed Flathub build; the launcher wrapper replaces itself with this process.
      source: https://github.com/flathub/org.strawberrymusicplayer.strawberry/blob/master/strawberry-wrapper
      source_party: third-party
    paths:
    - value: /app/bin/strawberry
      role: Main Flatpak image; upstream installs the strawberry runtime target to bin under the Flathub /app prefix.
      source: https://github.com/strawberrymusicplayer/strawberry/blob/master/CMakeLists.txt
      source_party: first-party
    - value: /app/bin/strawberry-wrapper
      role: Flathub launch wrapper installed in the package bin directory; it execs strawberry and may be short-lived.
      source: https://github.com/flathub/org.strawberrymusicplayer.strawberry/blob/master/org.strawberrymusicplayer.strawberry.yaml
      source_party: third-party
      detect: false
    - value: ~/.var/app/org.strawberrymusicplayer.strawberry/
      role: Flatpak per-user data and configuration root; context, not an executable presence selector.
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Strawberry Music Player

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Strawberry+Music+Player). The reviewed NVD keyword search for Strawberry Music Player returned no exact current application CPE. Similar names, distribution wrappers, and dependencies are excluded.

## Application brief

[Strawberry Music Player](https://www.strawberrymusicplayer.org/) plays and organizes a local music collection. Its [project repository](https://github.com/strawberrymusicplayer/strawberry) describes a Qt/C++ player for collectors with library search, playback controls, tagging, and optional online services. This card tracks the **community-maintained** Linux Flatpak `org.strawberrymusicplayer.strawberry`, not every Linux package or the separately distributed Windows and macOS builds. The [upstream README](https://github.com/strawberrymusicplayer/strawberry) explicitly says the project does not maintain the Flatpak package, so triage should distinguish upstream application code from the Flathub packaging maintainer and revision.

## Operating system support

The [project site](https://www.strawberrymusicplayer.org/) provides Linux releases and separately describes macOS and Windows builds for sponsors. The reviewed chart identity is the [Flathub Linux package](https://flathub.org/apps/org.strawberrymusicplayer.strawberry). Windows and macOS builds are supported release channels, but their process names, paths, and signing identities are not inferred from the Flatpak. Linux distro packages can also differ from this `/app` layout.

## Endpoint footprint

The [Flathub manifest](https://github.com/flathub/org.strawberrymusicplayer.strawberry/blob/master/org.strawberrymusicplayer.strawberry.yaml) sets app ID `org.strawberrymusicplayer.strawberry`, command `strawberry-wrapper`, and explicitly installs that wrapper under `/app/bin`. Its [wrapper script](https://github.com/flathub/org.strawberrymusicplayer.strawberry/blob/master/strawberry-wrapper) executes `strawberry`, replacing the wrapper process. The [upstream CMake build](https://github.com/strawberrymusicplayer/strawberry/blob/master/CMakeLists.txt) installs the `strawberry` runtime target to `bin`; in this Flatpak the prefix is `/app`, yielding `/app/bin/strawberry`. Match that image with the Flatpak app ID and revision before assigning a presence hit to this distribution. The user data root `~/.var/app/org.strawberrymusicplayer.strawberry/` is a Flatpak convention and is context only. The macOS build has no verified bundle or process path in this review; capture a Mac installation before adding an endpoint selector for it.

## Network telemetry

The [project README](https://github.com/strawberrymusicplayer/strawberry) lists optional radio, metadata, and streaming integrations, while the [Flathub manifest](https://github.com/flathub/org.strawberrymusicplayer.strawberry/blob/master/org.strawberrymusicplayer.strawberry.yaml) grants network access. Destinations depend on user-selected services, streams, artwork, and release configuration. No stable product-exclusive hostname was verified for a network detector; correlate connections with the guarded process, user configuration, and actual destination instead of treating a shared music-service domain as installation proof.

## Signing certificates

No product-specific executable signing certificate subject, serial, or fingerprint was verified for this Linux Flatpak. The project and Flathub display names are publisher context, not observed code-signing identities. Record the installed Flatpak remote, app ID, commit, package hash, and relevant signatures during endpoint review.

## Company and iconography

Strawberry is an independent open-source project rather than an identified incorporated software vendor. Its [first-party release announcement](https://forum.strawberrymusicplayer.org/topic/401/version-1-0-0-released) dates the first Strawberry release to **April 2018**; it is a fork of Clementine. A corporate founding date or country of origin was not established from the reviewed sources. The [official website](https://www.strawberrymusicplayer.org/) and [project repository](https://github.com/strawberrymusicplayer/strawberry) provide the current strawberry icon and project identity. Flathub packages this application separately from the upstream release channel.

## Analyst notes

The `strawberry` name alone can also identify a distro build, developer build, or unrelated binary. The generated Linux process and path searches are presence leads; corroborate the Flatpak app ID, installed commit, command line, parent process, and package origin. The wrapper can disappear from a process list after `exec`, and optional streaming traffic is user-dependent.

## TPRM intake considerations

**Potential risk.** Music files and tags can contain personal information; optional streaming and metadata integrations may transmit library, account, or listening information to external services. The reviewed Flatpak requests network, audio, music-directory, and mounted-media access in its [manifest](https://github.com/flathub/org.strawberrymusicplayer.strawberry/blob/master/org.strawberrymusicplayer.strawberry.yaml). These are package permissions, not evidence that a given user enabled an integration.

**Questions and evidence to request.** Identify the approved package channel and Flathub remote, update and rollback owner, effective Flatpak permission overrides, use of streaming credentials, media-library locations, telemetry and privacy requirements, licensing, vulnerability response, support route, and removal of local caches and tokens at offboarding. Confirm who maintains the community package and how its revision is reviewed against upstream source.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-25 through 2026-12-25 UTC; checked 2026-12-25T16:29:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware-research story in the reviewed six-month window was verified. This is a research disposition, not a claim that the product or its dependencies have no security issues.

## Sources

- [Official Strawberry site](https://www.strawberrymusicplayer.org/) (First party; functions and release channels; reviewed 2026-12-25 UTC)
- [Upstream project repository](https://github.com/strawberrymusicplayer/strawberry) (First party; project and Flatpak maintainer scope)
- [Upstream CMake install target](https://github.com/strawberrymusicplayer/strawberry/blob/master/CMakeLists.txt) (First party; Linux executable name and bin destination)
- [Flathub package listing](https://flathub.org/apps/org.strawberrymusicplayer.strawberry) (Third party; exact Linux identity)
- [Flathub package manifest](https://github.com/flathub/org.strawberrymusicplayer.strawberry/blob/master/org.strawberrymusicplayer.strawberry.yaml) (Third party; ID, launch wrapper, permissions, and /app path)
- [Flathub launch wrapper](https://github.com/flathub/org.strawberrymusicplayer.strawberry/blob/master/strawberry-wrapper) (Third party; exec target)
- [First release date from project forum](https://forum.strawberrymusicplayer.org/topic/401/version-1-0-0-released) (First party)
- [Flatpak per-user directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party; context only)
