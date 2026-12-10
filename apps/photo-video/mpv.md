---
title: mpv
slug: mpv
category: photo-video
summary: Open-source command-line video and audio player with GPU output, scripting, streaming, and a Linux Flatpak edition.
vendor: mpv player contributors
website: https://mpv.io/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Linux
  scope: Exact ranked io.mpv.Mpv Flatpak, built from mpv 0.42.0 source; other distribution packages have different paths.
  source: https://raw.githubusercontent.com/flathub/io.mpv.Mpv/master/io.mpv.Mpv.yaml
  source_party: third-party
- name: Windows
  scope: Upstream player supports Windows 10 1607 or later; binary builds are generally third party and are not covered by the Linux path.
  source: https://raw.githubusercontent.com/mpv-player/mpv/master/README.md
  source_party: first-party
- name: macOS
  scope: Upstream player supports macOS 10.15 or later; bundle and Homebrew paths vary and are not covered by the Linux path.
  source: https://raw.githubusercontent.com/mpv-player/mpv/master/README.md
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: mpv
      role: Player process execed by exact io.mpv.Mpv Flatpak wrapper
      source: https://raw.githubusercontent.com/flathub/io.mpv.Mpv/master/mpv-wrapper.sh
      source_party: third-party
    - value: mpv-wrapper
      role: Transient Flatpak entry wrapper; it execs mpv
      detect: false
      source: https://raw.githubusercontent.com/flathub/io.mpv.Mpv/master/io.mpv.Mpv.yaml
      source_party: third-party
    paths:
    - value: /app/bin/mpv
      role: Flatpak internal player image built by Meson and invoked by the wrapper
      source: https://raw.githubusercontent.com/flathub/io.mpv.Mpv/master/modules/mpv.yaml
      source_party: third-party
    - value: /app/bin/mpv-wrapper
      role: Flatpak entry wrapper installed by the manifest; context after exec replacement
      detect: false
      source: https://raw.githubusercontent.com/flathub/io.mpv.Mpv/master/io.mpv.Mpv.yaml
      source_party: third-party
recent_research:
- title: mpv 0.29.0 before 0.42.0 Playlist Entry Injection via ytdl_hook Newlines
  url: https://www.vulncheck.com/advisories/mpv-0.29.0-before-0.42.0-playlist-entry-injection-via-ytdl-hook-newlines
  published_utc: '2026-11-05'
  scope_note: Third-party research for CVE-2026-123095 affecting mpv before 0.42.0; the reviewed Flatpak pins fixed 0.42.0, but installed commit and version require checking.
---

# mpv

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:mpv:mpv:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=mpv). Upstream mpv application family; Flatpak io.mpv.Mpv is a packaging channel and version must be checked separately. Product-specific 2026 CVE is recorded from OSV and VulnCheck.

## Application brief

[mpv](https://mpv.io/) is a scriptable media player for video, audio, subtitles, local files, and network streams. The [upstream README](https://raw.githubusercontent.com/mpv-player/mpv/master/README.md) describes Linux, Windows, and macOS support. The exact ranked Linux package is the [Flathub `io.mpv.Mpv` build](https://flathub.org/apps/io.mpv.Mpv), which currently builds upstream tag `v0.42.0` and adds a Flatpak wrapper and optional tools. Third-party player front ends such as IINA, Celluloid, and mpv.net are separate applications; an `mpv` process can also arise outside this Flatpak.

## Endpoint footprint

The [Flatpak manifest](https://raw.githubusercontent.com/flathub/io.mpv.Mpv/master/io.mpv.Mpv.yaml) declares `mpv-wrapper` as its command and installs `/app/bin/mpv-wrapper`. Its [wrapper](https://raw.githubusercontent.com/flathub/io.mpv.Mpv/master/mpv-wrapper.sh) executes `mpv`; the [source module](https://raw.githubusercontent.com/flathub/io.mpv.Mpv/master/modules/mpv.yaml) builds the command-line player with Meson, yielding `/app/bin/mpv` inside the Flatpak runtime. The wrapper may be transient. Correlate process telemetry with Flatpak app ID `io.mpv.Mpv` or an installed package record; `/app/bin/mpv` by itself is an internal sandbox path shared by other mpv packaging. Windows and Mac binary placements vary by third-party build, so no unsupported path or signer is generated for them.

## Network telemetry

The manifest grants network access, and mpv can open remote media URLs. There is no stable mpv-only service destination: playback hosts are supplied by users, playlists, and scripts. Network telemetry should be tied to the `mpv` process, command line, loaded script set, and media source. A destination alone is not an installation indicator.

## Signing certificates

The Linux package is a Flathub rebuild of upstream source. Neither the manifest nor the upstream repository identifies a current executable signing certificate for the running Flatpak image. Windows and Mac binary builds may come from separate distributors, so signer review must use the installed artifact and channel.

## Company and iconography

mpv is a community-maintained open-source project, not a single incorporated publisher. The [upstream project](https://github.com/mpv-player/mpv) and [project site](https://mpv.io/) use a purple circular mpv mark and credit contributors. The site copyright begins **2012**, which is project-history context, not a legal company founding year or country of origin; both corporate fields remain unestablished. The Flathub package renames the upstream icon to its app ID.

## Analyst notes

A presence hit proves neither that a particular video was played nor that a remote feed was opened. For CVE-2026-123095, verify the installed package version and whether untrusted feed URLs reach the bundled `ytdl_hook`; the reviewed Flatpak source pins fixed `0.42.0`.

## TPRM intake considerations

**Potential risk.** mpv parses untrusted media, playlists, and subtitle files; its scripting and external media helpers can reach network and local data. The Flatpak has network, GPU, audio, broad read-only host filesystem access, and writable user media folders. User-added scripts and package provenance materially affect the risk. The November 2026 playlist injection issue illustrates exposure from attacker-controlled feeds in vulnerable versions.

**Questions and evidence to request.** Establish allowed media sources, scripting policy, yt-dlp/helper use, installed Flatpak commit, update cadence, sandbox exceptions, access to sensitive folders, media retention, and incident response for malicious media. Verify current version against upstream advisories and prohibit unauthorized helper plugins.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T13:54:00Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-123095](https://nvd.nist.gov/vuln/detail/CVE-2026-123095) | 2026-11-05 | Crafted playlist URLs containing newlines can bypass ytdl_hook checks in mpv versions before 0.42.0 and permit local-file reads or code execution in the player's user context. | 7.7 (v4.0, HIGH) |

## Threat intelligence and security research

- [mpv 0.29.0 before 0.42.0 Playlist Entry Injection via ytdl_hook Newlines](https://www.vulncheck.com/advisories/mpv-0.29.0-before-0.42.0-playlist-entry-injection-via-ytdl-hook-newlines) (VulnCheck, 2026-11-05; vulnerability in media feed handling before the 0.42.0 fix.)

## Sources

- [Upstream README](https://raw.githubusercontent.com/mpv-player/mpv/master/README.md) (First party; product and OS support)
- [Upstream installation guide](https://mpv.io/installation/) (First party; package provenance caveats)
- [Flathub package manifest](https://raw.githubusercontent.com/flathub/io.mpv.Mpv/master/io.mpv.Mpv.yaml) (Third party; exact ID, wrapper, permissions)
- [Flathub wrapper](https://raw.githubusercontent.com/flathub/io.mpv.Mpv/master/mpv-wrapper.sh) (Third party; exec behavior)
- [Flathub upstream source module](https://raw.githubusercontent.com/flathub/io.mpv.Mpv/master/modules/mpv.yaml) (Third party; version and build)
- [OSV CVE record](https://osv.dev/vulnerability/CVE-2026-123095) (Third party; date, score, affected range)
- [Historical NVD mpv CPE mapping](https://nvd.nist.gov/vuln/detail/CVE-2021-30145) (Third party; upstream product family)
