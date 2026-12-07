---
title: Epic Games Launcher
slug: epic-games-launcher
category: gaming
summary: Epic Games storefront, library, download, update, and game-launch client; this card tracks the Linux Flatpak
  edition.
vendor: Epic Games
website: https://store.epicgames.com/
chart_aliases:
- source_type: linux
  source_id: com.epicgames.launcher
  name: Epic Games Launcher
  identity_source: https://flathub.org/apps/com.epicgames.launcher
  corroboration_source: https://github.com/flathub/com.epicgames.launcher/blob/master/com.epicgames.launcher.yml
  scope_note: Community-maintained Flathub package com.epicgames.launcher wraps Epic’s native Linux DEB; exact manifest
    installs /app/bin/egl-bin and launcher wrapper.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:43:20Z'
supported_os:
- name: Linux
  scope: Flathub desktop Flatpak com.epicgames.launcher; community packaging of Epic’s Linux client, not a Windows
    Wine prefix.
  source: https://flathub.org/apps/com.epicgames.launcher
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
recent_research: []
platform_indicators:
  Linux:
    processes:
    - value: egl-bin
      role: Native Epic launcher ELF installed by exact Flathub manifest; wrapper sets argv[0] to EpicGamesLauncher
      source: https://github.com/flathub/com.epicgames.launcher/blob/master/com.epicgames.launcher.yml
      source_party: third-party
    paths:
    - value: /app/bin/egl-bin
      role: Native launcher binary installed by exact Flathub manifest
      source: https://github.com/flathub/com.epicgames.launcher/blob/master/com.epicgames.launcher.yml
      source_party: third-party
    - value: /app/bin/EpicGamesLauncher
      role: Flathub shell wrapper, not the final ELF process image
      source: https://github.com/flathub/com.epicgames.launcher/blob/master/com.epicgames.launcher.yml
      source_party: third-party
      detect: false
    - value: ~/.var/app/com.epicgames.launcher/
      role: Flatpak sandbox data root for this package, not an executable indicator
      source: https://github.com/flathub/com.epicgames.launcher/blob/master/epic-games-launcher.sh
      source_party: third-party
      detect: false
---

# Epic Games Launcher

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Epic%20Games%20Launcher%20Linux). No exact NVD CPE was verified for the community Flathub Linux package; Windows launcher and Epic Online Services findings are not automatically applicable.

## Application brief

The [Epic Games Store](https://store.epicgames.com/) client manages an account-linked game library, installations, updates, and launches. The ranked Linux item is the [Flathub Flatpak `com.epicgames.launcher`](https://flathub.org/apps/com.epicgames.launcher), maintained by a community packager. Its [manifest](https://github.com/flathub/com.epicgames.launcher/blob/master/com.epicgames.launcher.yml) downloads Epic’s native Linux DEB and wraps its launcher with Flatpak-specific Proton integration; distinguish this artifact from Epic’s official DEB, Windows client, and Heroic Games Launcher.

## Operating system support

This card covers **Linux** Flatpak desktop systems compatible with the Flathub runtime and the x86_64 vendor DEB in the reviewed manifest. Epic also distributes clients for other platforms, but their process and path identities are not asserted by this Linux package record.

## Endpoint footprint

The [exact Flathub manifest](https://github.com/flathub/com.epicgames.launcher/blob/master/com.epicgames.launcher.yml) declares command `EpicGamesLauncher`, installs the vendor executable from `usr/bin/EpicGamesLauncher` to `/app/bin/egl-bin`, and installs a wrapper at `/app/bin/EpicGamesLauncher`. The [wrapper source](https://github.com/flathub/com.epicgames.launcher/blob/master/epic-games-launcher.sh) ends by executing `/app/bin/egl-bin` with `argv[0]` set to `EpicGamesLauncher`; a process sensor may expose image basename `egl-bin` and a different command name. Pair process image path with Flatpak app ID `com.epicgames.launcher` and package version. The sandbox data root `~/.var/app/com.epicgames.launcher/` is contextual only.

## Network telemetry

Account authentication, storefront catalog, game downloads, telemetry, and CDN retrieval require network access. The [manifest](https://github.com/flathub/com.epicgames.launcher/blob/master/com.epicgames.launcher.yml) allows network sharing and pins a vendor download origin for packaging, but that build origin is not asserted as a runtime connection indicator. No stable destination uniquely proving this Flatpak installation was verified; correlate network events with `/app/bin/egl-bin`, Flatpak metadata, and user session.

## Signing certificates

The Flatpak manifest pins a SHA-256 for the downloaded Epic DEB, but a package checksum is not a leaf code-signing certificate. This community Flatpak is not published by Epic as a first-party Flathub artifact. Verify Flathub remote/ref metadata, manifest revision, binary hash, and the vendor package signature on a managed sample; signer subject is not established here.

## Company and iconography

[Epic says](https://www.epicgames.com/site/about/) it was founded in **1991** in the **United States** and is headquartered in Cary, North Carolina (First party). The official Epic shield/wordmark and Flathub’s package icon identify the marketed product; the Flathub listing is a separate distribution channel. An icon match does not prove the packaged binary is an Epic-signed build.

## Analyst notes

The manifest explicitly uses Epic’s native Linux package. Do not attribute Wine-based `EpicGamesLauncher.exe`, Heroic, Legendary, or random Flatpak containers to this exact package. Because a community wrapper mediates game launches and adds Proton hooks, assess it as a separate supply-chain dependency in addition to Epic’s service.

## TPRM intake considerations

**Potential risk.** The launcher accesses Epic account credentials or session tokens, payment and purchase history, game files, cloud saves, and potentially broad filesystem or device capabilities needed for gaming. The Flatpak grants network, display, audio, graphics, and input access; its community wrapper adds a second update and integrity boundary.

**Questions and evidence to request.** Confirm publisher of the installed Flatpak ref, vendor DEB origin and checksum, wrapper review and update cadence, sandbox permissions, account MFA and age controls, payment scope, game download and cloud-save retention, telemetry settings, regional processing, subprocessors, incident response, and offboarding of cached account data and games.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months before this review was verified for the **Linux Flathub package**. General Epic account phishing or Windows launcher reports are different scopes.

## Sources

- [Epic Games Store](https://store.epicgames.com/) (First party)
- [Flathub package com.epicgames.launcher](https://flathub.org/apps/com.epicgames.launcher) (Third party; exact desktop package)
- [Flathub manifest with binary paths and permissions](https://github.com/flathub/com.epicgames.launcher/blob/master/com.epicgames.launcher.yml) (Third party; package maintainer)
- [Flathub launch wrapper](https://github.com/flathub/com.epicgames.launcher/blob/master/epic-games-launcher.sh) (Third party; package maintainer)
- [Epic company history](https://www.epicgames.com/site/about/) (First party)
