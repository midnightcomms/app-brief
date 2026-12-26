---
title: SuperTuxKart
slug: supertuxkart
category: gaming
summary: Open-source 3D kart racing game with local and online multiplayer.
vendor: SuperTuxKart Team
website: https://supertuxkart.net/
chart_aliases:
- source_type: linux
  source_id: net.supertuxkart.SuperTuxKart
  name: SuperTuxKart
  identity_source: https://flathub.org/apps/net.supertuxkart.SuperTuxKart
  corroboration_source: https://github.com/supertuxkart/stk-code/blob/master/CMakeLists.txt
  scope_note: Exact stable Flathub net.supertuxkart.SuperTuxKart package. Distribution and other release channels
    need separate endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact net.supertuxkart.SuperTuxKart Flathub desktop Flatpak; other packaging can use different executable
    paths.
  source: https://flathub.org/apps/net.supertuxkart.SuperTuxKart
  source_party: third-party
- name: Windows
  scope: Upstream native release; executable and signer not covered by this Linux Flatpak selector.
  source: https://supertuxkart.net/Download
  source_party: first-party
- name: macOS
  scope: Upstream native release; executable and signer not covered by this Linux Flatpak selector.
  source: https://supertuxkart.net/Download
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: supertuxkart
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/net.supertuxkart.SuperTuxKart/blob/master/net.supertuxkart.SuperTuxKart.yml
      source_party: third-party
    paths:
    - value: /app/bin/supertuxkart
      role: Upstream CMake installs the supertuxkart executable into its bin install directory
      source: https://github.com/supertuxkart/stk-code/blob/master/CMakeLists.txt
      source_party: first-party
    - value: ~/.var/app/net.supertuxkart.SuperTuxKart/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# SuperTuxKart

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SuperTuxKart). The reviewed NVD search returned no exact current CPE for SuperTuxKart scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/net.supertuxkart.SuperTuxKart) and [exact package manifest](https://github.com/flathub/net.supertuxkart.SuperTuxKart/blob/master/net.supertuxkart.SuperTuxKart.yml) establish the Linux desktop product identity. SuperTuxKart is an open-source arcade kart racer with tracks, characters, and single-player or multiplayer modes. The exact ranked identity is the verified `net.supertuxkart.SuperTuxKart` Flatpak, not another game using its engine or media assets.

## Operating system support

This card covers the **Linux** desktop Flatpak `net.supertuxkart.SuperTuxKart`. The [package listing](https://flathub.org/apps/net.supertuxkart.SuperTuxKart) and [manifest](https://github.com/flathub/net.supertuxkart.SuperTuxKart/blob/master/net.supertuxkart.SuperTuxKart.yml) establish that OS and channel. Other Linux distribution builds may differ. The official download page lists Windows and macOS builds as well as Linux. This card’s endpoint selector covers the verified Linux Flatpak only; native installer images and signing need separate review.

## Endpoint footprint

The current manifest declares `net.supertuxkart.SuperTuxKart` and command `supertuxkart`, building the upstream CMake project. `/app/bin/supertuxkart` is the expected Flatpak image. The package grants network, audio, graphics, and input access; a Discord presence socket can be exposed when Discord is installed. Correlate image path and Flatpak ref to distinguish a distro build. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/net.supertuxkart.SuperTuxKart/`; that folder is context rather than an executable indicator.

The official macOS build is separate; its current bundle process and image path remain a research gap in this Linux Flatpak review.

## Network telemetry

Online multiplayer, server discovery, and game assets can generate network activity. Remote endpoints can vary by chosen server or game mode; no exclusive endpoint was established for presence. Correlate the game process, chosen server, and user session.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/net.supertuxkart.SuperTuxKart/blob/master/net.supertuxkart.SuperTuxKart.yml) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

The SuperTuxKart Team maintains the game and Flathub verifies the app ID using supertuxkart.net. Its kart-racing icon and gameplay screenshots are shown on Flathub. No incorporated company founding year or country was verified.

## Analyst notes

Use the exact Flatpak ID `net.supertuxkart.SuperTuxKart` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** Multiplayer connections expose the endpoint to external servers and other players. The game accesses graphics, audio, and input resources and may use Discord integration.

**Questions and evidence to request.** Confirm business need and acceptable use, multiplayer and server policy, voice/chat features, player account data, Discord integration, update ownership, and network egress controls.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://supertuxkart.net/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/net.supertuxkart.SuperTuxKart) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/net.supertuxkart.SuperTuxKart/blob/master/net.supertuxkart.SuperTuxKart.yml) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/supertuxkart/stk-code) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [Upstream desktop downloads](https://supertuxkart.net/Download) (First party; Windows and macOS support; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/supertuxkart/stk-code/blob/master/CMakeLists.txt) (First party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
