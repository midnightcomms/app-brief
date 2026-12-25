---
title: Haruna
slug: haruna
category: media
summary: KDE graphical video player built on mpv with local and online playback controls.
vendor: KDE community / KDE e.V.
website: https://haruna.kde.org/
chart_aliases:
- source_type: linux
  source_id: org.kde.haruna
  name: Haruna
  identity_source: https://flathub.org/apps/org.kde.haruna
  corroboration_source: https://haruna.kde.org/download/
  scope_note: Exact stable Flathub org.kde.haruna build; distro packages and KDE nightly Flatpaks need separate endpoint review.
updated: '2026-12-25'
updated_utc: '2026-12-25T16:33:16Z'
supported_os:
- name: Linux
  scope: Exact stable Flathub org.kde.haruna Flatpak; distro packages and KDE nightly Flatpaks have separate release channels.
  source: https://flathub.org/apps/org.kde.haruna
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: haruna
      role: Exact Flatpak launch command and KDE media player executable
      source: https://github.com/flathub/org.kde.haruna/blob/master/org.kde.haruna.yml
      source_party: third-party
    paths:
    - value: /app/bin/haruna
      role: Expected stable Flatpak launch image from KDE executable install rule, manifest command, and Flatpak app prefix
      source: https://github.com/flathub/org.kde.haruna/blob/master/org.kde.haruna.yml
      source_party: third-party
    - value: ~/.var/app/org.kde.haruna/
      role: Flatpak per-user app data root, context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Haruna

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Haruna+media+player). NVD exact Haruna media player keyword search returned zero CPEs on 2026-12-10. The mpv playback engine and KDE runtime have separate vulnerability identities and must not be counted as Haruna CVEs.

## Application brief

Haruna is a KDE video player using the mpv playback engine. Its [KDE app page](https://apps.kde.org/haruna/) describes playlist overlays, configurable shortcuts and mouse controls, chapter skipping, and video playback options. The [Flathub listing](https://flathub.org/apps/org.kde.haruna) adds online video and playlist playback via youtube-dl-compatible tooling. The exact chart item is the Linux Flatpak `org.kde.haruna`, distinct from the underlying mpv library, KDE Platform runtime, and KDE nightly channel.

## Operating system support

The [official Haruna download page](https://haruna.kde.org/download/) describes Linux distribution packages and the Flathub build. KDE's download archive also contains [Windows archive artifacts](https://download.kde.org/stable/haruna/1.9.1/), but the reviewed product page does not establish a supported Windows installer or endpoint footprint; they are outside this card's detected OS scope. No macOS build was verified.

## Endpoint footprint

The exact [Flatpak manifest](https://github.com/flathub/org.kde.haruna/blob/master/org.kde.haruna.yml) declares `app-id: org.kde.haruna` and `command: haruna`, builds Haruna 1.9.1 with CMake, and uses the KDE 6.11 runtime. The [upstream build rule](https://github.com/KDE/haruna/blob/master/src/CMakeLists.txt) creates and installs the `haruna` executable; Flatpak's [application prefix](https://docs.flatpak.org/en/latest/conventions.html) is `/app`. Together these establish `/app/bin/haruna` as the expected image in the stable Flathub package. Confirm it with the installed ref and commit because distribution and nightly builds can differ. User-specific app data typically resides under `~/.var/app/org.kde.haruna/` and is not a process image.

## Network telemetry

Local media playback need not reach the Internet. Haruna can play online videos and YouTube playlists, and the [Flatpak manifest](https://github.com/flathub/org.kde.haruna/blob/master/org.kde.haruna.yml) grants `--share=network`. Requested stream URLs, redirects, and media hosts are content dependent; no exclusive Haruna endpoint was established. Network traffic from a shared media host does not prove installation. Correlate the `haruna` process, Flatpak ref, user-selected URL, and playback activity before attributing traffic.

## Signing certificates

No product-specific executable signer subject or certificate fingerprint was verified for this Linux Flatpak. The [Flathub manifest](https://github.com/flathub/org.kde.haruna/blob/master/org.kde.haruna.yml) and KDE project page establish package/source identity, not code-signing identity. Validate the configured Flatpak remote and package origin on the endpoint.

## Company and iconography

The [Flathub listing](https://flathub.org/apps/org.kde.haruna) credits **George Florea Bănuș** as developer, while [KDE](https://apps.kde.org/haruna/) presents the application in its community catalog. KDE e.V. is a Germany-based nonprofit formed in 1997 according to the [KDE timeline](https://timeline.kde.org/); the individual author's incorporation status and country were not established. The [Flathub page](https://flathub.org/apps/org.kde.haruna) shows Haruna's player icon and screenshots. Branding alone cannot distinguish Haruna from another app using mpv.

## Analyst notes

`haruna` is a short, potentially colliding process name, so require the exact Flatpak application ID and installed package metadata before concluding presence. Distinguish the stable Flathub build from distro and nightly packages. Media decoding vulnerabilities in mpv, FFmpeg, Qt, or the KDE runtime require dependency-specific version assessment; they are not automatically Haruna CVEs.

## TPRM intake considerations

**Potential risk.** The [Flatpak permissions](https://github.com/flathub/org.kde.haruna/blob/master/org.kde.haruna.yml) include network, graphics/audio sockets, home filesystem access, and read-only host access. Untrusted media files and online streams can exercise decoding libraries, and external video services can log requests. The app can read broad local media locations, so validate approved usage on sensitive endpoints.

**Questions and evidence to request.** Record business need, authorized media sources, local file locations, package channel and update owner, Flatpak permissions, mpv/Qt dependency versions, URL logging and privacy impact, network restrictions, endpoint signature/origin checks, and uninstall or rollback process. Ask whether online-video features are needed on managed devices.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:54:40Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware research was verified as specifically targeting Haruna. A [FreeBSD package audit](https://portstatus.bsdproject.de/multimedia/haruna/) reports no outstanding package advisories for its tracked build, which is a separate platform/package scope and not a guarantee for Flathub.

## Sources

- [KDE Haruna product page](https://apps.kde.org/haruna/) (First party)
- [KDE Haruna downloads](https://haruna.kde.org/download/) (First party)
- [Exact Flathub application](https://flathub.org/apps/org.kde.haruna) (Third party)
- [Exact Flatpak manifest and permissions](https://github.com/flathub/org.kde.haruna/blob/master/org.kde.haruna.yml) (Third party; reviewed 2026-12-25 UTC)
- [Upstream executable build and install rule](https://github.com/KDE/haruna/blob/master/src/CMakeLists.txt) (First party; reviewed 2026-12-25 UTC)
- [Flatpak application prefix conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; reviewed 2026-12-25 UTC)
- [KDE archive Windows artifact listing](https://download.kde.org/stable/haruna/1.9.1/) (First party)
- [KDE e.V. founding timeline](https://timeline.kde.org/) (First party)
- [NVD exact Haruna media player CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Haruna+media+player) (Third party)
