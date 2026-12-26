---
title: Celluloid
slug: celluloid
category: media
summary: GTK media player based on mpv for local and optional network video playback.
vendor: The Celluloid Developers
website: https://celluloid-player.github.io/
chart_aliases:
- source_type: linux
  source_id: io.github.celluloid_player.Celluloid
  name: Celluloid
  identity_source: https://flathub.org/apps/io.github.celluloid_player.Celluloid
  corroboration_source: https://github.com/celluloid-player/celluloid/blob/master/src/meson.build
  scope_note: Exact stable Flathub io.github.celluloid_player.Celluloid package. Distribution and other release
    channels need separate endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact io.github.celluloid_player.Celluloid Flathub desktop Flatpak; other packaging can use different executable
    paths.
  source: https://flathub.org/apps/io.github.celluloid_player.Celluloid
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: celluloid
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/io.github.celluloid_player.Celluloid/blob/master/io.github.celluloid_player.Celluloid.yaml
      source_party: third-party
    paths:
    - value: /app/bin/celluloid
      role: Upstream Meson builds and installs the celluloid executable to bindir
      source: https://github.com/celluloid-player/celluloid/blob/master/src/meson.build
      source_party: first-party
    - value: ~/.var/app/io.github.celluloid_player.Celluloid/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Celluloid

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Celluloid). The reviewed NVD search returned no exact current CPE for Celluloid scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/io.github.celluloid_player.Celluloid) and [exact package manifest](https://github.com/flathub/io.github.celluloid_player.Celluloid/blob/master/io.github.celluloid_player.Celluloid.yaml) establish the Linux desktop product identity. Celluloid is a GTK front end for mpv that plays audio and video, manages playlists, and exposes desktop media controls. It can load external mpv configuration files. The exact chart package is the verified `io.github.celluloid_player.Celluloid` Flatpak, distinct from mpv installed as a standalone player.

## Operating system support

This card covers the **Linux** desktop Flatpak `io.github.celluloid_player.Celluloid`. The [package listing](https://flathub.org/apps/io.github.celluloid_player.Celluloid) and [manifest](https://github.com/flathub/io.github.celluloid_player.Celluloid/blob/master/io.github.celluloid_player.Celluloid.yaml) establish that OS and channel. Other Linux distribution builds may differ. Native Windows and macOS endpoint indicators were not verified for this exact package and are not claimed here.

## Endpoint footprint

The current exact manifest declares `io.github.celluloid_player.Celluloid`, launch command `celluloid`, and a build of the upstream player. The expected application image is `/app/bin/celluloid`. mpv libraries and media codecs can be bundled, but their presence alone does not prove Celluloid. Verify the installed ref and executable path. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/io.github.celluloid_player.Celluloid/`; that folder is context rather than an executable indicator.

## Network telemetry

The manifest grants network access, and users can play remote media URLs. Stream hosts and redirects vary by content; no exclusive Celluloid service destination was established. Correlate the process, URL, and playback event rather than a generic media CDN.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/io.github.celluloid_player.Celluloid/blob/master/io.github.celluloid_player.Celluloid.yaml) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

The Celluloid Developers are credited on Flathub, which reports verified package-ID ownership through the project website. Its film-strip/play icon and screenshots are visible in the product listing. An incorporated vendor, founding year, and country were not established.

## Analyst notes

Use the exact Flatpak ID `io.github.celluloid_player.Celluloid` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** Untrusted media exercises mpv and decoder libraries. Remote URLs can expose IP address and viewing behavior; external mpv configuration can alter playback and network behavior.

**Questions and evidence to request.** Confirm approved media sources, remote-stream policy, external mpv config use, codec patching, local file scope, package origin, update owner, and privacy treatment of playback history.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://celluloid-player.github.io/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/io.github.celluloid_player.Celluloid) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/io.github.celluloid_player.Celluloid/blob/master/io.github.celluloid_player.Celluloid.yaml) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/celluloid-player/celluloid) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/celluloid-player/celluloid/blob/master/src/meson.build) (First party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
