---
title: Luanti
slug: luanti
category: gaming
summary: Open-source block-based game platform with local worlds, mods, and multiplayer servers.
vendor: Luanti Team
website: https://www.luanti.org/
chart_aliases:
- source_type: linux
  source_id: org.luanti.luanti
  name: Luanti
  identity_source: https://flathub.org/apps/org.luanti.luanti
  corroboration_source: https://github.com/flathub/org.luanti.luanti/blob/master/org.luanti.luanti.yaml
  scope_note: Exact stable Flathub org.luanti.luanti package. Distribution and other release channels need separate
    endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact org.luanti.luanti Flathub desktop Flatpak; other packaging can use different executable paths.
  source: https://flathub.org/apps/org.luanti.luanti
  source_party: third-party
- name: Windows
  scope: Upstream native release; executable and signer not covered by this Linux Flatpak selector.
  source: https://www.luanti.org/downloads/
  source_party: first-party
- name: macOS
  scope: Upstream native release; executable and signer not covered by this Linux Flatpak selector.
  source: https://www.luanti.org/downloads/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: luanti.bin
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/org.luanti.luanti/blob/master/org.luanti.luanti.yaml
      source_party: third-party
    paths:
    - value: /app/bin/luanti.bin
      role: Exact package manifest moves the native binary to /app/bin/luanti.bin
      source: https://github.com/flathub/org.luanti.luanti/blob/master/org.luanti.luanti.yaml
      source_party: third-party
    - value: /app/bin/luanti
      role: Flatpak launcher wrapper setting a per-app user data path; context only
      source: https://github.com/flathub/org.luanti.luanti/blob/master/org.luanti.luanti.yaml
      source_party: third-party
      detect: false
    - value: ~/.var/app/org.luanti.luanti/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Luanti

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Luanti). The reviewed NVD search returned no exact current CPE for Luanti scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/org.luanti.luanti) and [exact package manifest](https://github.com/flathub/org.luanti.luanti/blob/master/org.luanti.luanti.yaml) establish the Linux desktop product identity. Luanti, formerly Minetest, is a block-based game platform where users install games and mods, build local worlds, or join multiplayer servers. The exact ranked identity is the verified `org.luanti.luanti` Flatpak. A Luanti game or mod is not identical to the desktop engine package.

## Operating system support

This card covers the **Linux** desktop Flatpak `org.luanti.luanti`. The [package listing](https://flathub.org/apps/org.luanti.luanti) and [manifest](https://github.com/flathub/org.luanti.luanti/blob/master/org.luanti.luanti.yaml) establish that OS and channel. Other Linux distribution builds may differ. Luanti publishes Windows and macOS desktop builds in addition to Linux. This card’s endpoint selector covers the verified Linux Flatpak wrapper/native-image arrangement only.

## Endpoint footprint

The exact manifest declares `org.luanti.luanti` and command `luanti`, but its post-install step moves the native binary to `/app/bin/luanti.bin` and adds an `/app/bin/luanti` shell wrapper. The wrapper sets `MINETEST_USER_PATH` under this Flatpak’s per-user data directory before executing the binary. The native process image is therefore `luanti.bin`; the wrapper is context only. Confirm the installed ref and full image path. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/org.luanti.luanti/`; that folder is context rather than an executable indicator.

The official macOS build is a separate distribution; its bundle process and path remain a research gap for this Linux Flatpak review.

## Network telemetry

Joining multiplayer servers, browsing content, and downloading games or mods can reach user-selected or catalog hosts. The manifest grants network access. No single remote host is sufficient to prove installation; correlate the engine process, server choice, and content download activity.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/org.luanti.luanti/blob/master/org.luanti.luanti.yaml) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

The Luanti Team maintains the open-source project, and Flathub shows verified ownership of the package ID through luanti.org. The block-world logo and screenshots appear on the product listing. No separate incorporated publisher, founding year, or country was verified.

## Analyst notes

Use the exact Flatpak ID `org.luanti.luanti` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** Third-party games and mods can execute within the game environment and contact external servers. User-generated worlds, chat, and account data can leave managed networks.

**Questions and evidence to request.** List approved servers and mods, content vetting process, multiplayer and chat policy, saved world ownership, package update owner, network controls, and removal/backup procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://www.luanti.org/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.luanti.luanti) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/org.luanti.luanti/blob/master/org.luanti.luanti.yaml) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/luanti-org/luanti) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [Upstream desktop downloads](https://www.luanti.org/downloads/) (First party; Windows and macOS support; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/flathub/org.luanti.luanti/blob/master/org.luanti.luanti.yaml) (Third party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
