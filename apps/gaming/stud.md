---
title: Stud
slug: stud
category: gaming
summary: Independent Linux launcher that downloads and runs Roblox's macOS desktop client through Rosemary.
vendor: CatPieLeaf
website: https://github.com/CatPieLeaf/Stud
updated: '2026-12-29'
updated_utc: '2026-12-29T23:41:55Z'
supported_os:
- name: Linux
  scope: Exact Flathub desktop package io.github.catpieleaf.Stud; the developer also distributes other Linux packaging formats.
  source: https://flathub.org/apps/io.github.catpieleaf.Stud
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: stud
      role: Main Flatpak launcher command
      source: https://github.com/flathub/io.github.catpieleaf.Stud/blob/master/io.github.catpieleaf.Stud.yml
      source_party: third-party
    - value: rosemary
      role: Bundled client runtime started by Stud
      source: https://github.com/CatPieLeaf/Stud/blob/main/README.md
      source_party: first-party
    paths:
    - value: /app/bin/stud
      role: Expected sandbox entry point derived from the manifest command and CMake install
      source: https://github.com/flathub/io.github.catpieleaf.Stud/blob/master/io.github.catpieleaf.Stud.yml
      source_party: third-party
    - value: /app/libexec/stud/rosemary
      role: Bundled runtime explicitly installed by the Flathub manifest
      source: https://github.com/flathub/io.github.catpieleaf.Stud/blob/master/io.github.catpieleaf.Stud.yml
      source_party: third-party
    - value: ~/.var/app/io.github.catpieleaf.Stud/
      role: Per-user Flatpak state root documented by the developer; context only because home paths expand per account
      source: https://github.com/CatPieLeaf/Stud/blob/main/README.md
      source_party: first-party
      detect: false
recent_research: []
---

# Stud

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=CatPieLeaf%20Stud). No exact CatPieLeaf Stud product CPE was established; Roblox and Rosemary have separate applicability.

## Application brief

[Stud](https://github.com/CatPieLeaf/Stud) is an independent Linux desktop launcher for Roblox Player and Studio. Its developer says it downloads the unmodified macOS client from Roblox servers, runs the client through its Rosemary compatibility layer, and manages updates, settings, deep links, game history, logs, and optional Discord Rich Presence. The chart identity is the verified [Flathub `io.github.catpieleaf.Stud` package](https://flathub.org/apps/io.github.catpieleaf.Stud), not the Roblox client itself. The project expressly says it is unaffiliated with Roblox Corporation.

## Operating system support

The [developer's installation guide](https://github.com/CatPieLeaf/Stud/blob/main/README.md) documents Linux Flatpak, AppImage, Debian, Fedora, Arch, Gentoo, and Nix distributions. Stud runs a macOS client through Rosemary on Linux; that does not make Stud a native macOS application. The reviewed endpoint indicators are for the Linux Flatpak only.

## Endpoint footprint

The [Flathub manifest](https://github.com/flathub/io.github.catpieleaf.Stud/blob/master/io.github.catpieleaf.Stud.yml) declares the exact app ID and `command: stud`, builds the launcher with CMake, and explicitly installs `rosemary` into `/app/libexec/stud/`. The [developer documents](https://github.com/CatPieLeaf/Stud/blob/main/README.md) the `stud` parent and `rosemary` child processes and per-user state under `~/.var/app/io.github.catpieleaf.Stud/`. Validate the Flatpak ID, remote, installed commit, process tree, and expanded home path before attributing a generic `stud` process.

## Network telemetry

The launcher downloads client releases from Roblox's own servers and can fetch assets, game sessions, and updates. The manifest grants network access. The reviewed sources do not establish a stable, exclusive hostname for Stud itself, so no DNS detection is published. Process-linked connections to Roblox should be interpreted together with the Flatpak identity and user activity; they do not prove which launcher was used.

## Signing certificates

No product-specific executable signer or leaf certificate was verified for the Linux Flatpak. The verified Flathub app ID indicates ownership of the package namespace, not a code-signing certificate for `stud` or `rosemary`. Capture installed repository and commit metadata for supply-chain review.

## Company and iconography

The [Flathub listing](https://flathub.org/apps/io.github.catpieleaf.Stud) names **CatPieLeaf** and says ownership of the app ID was verified by that GitHub account. The developer describes Stud as a one-person, independent project. No incorporated company, founding date, or country of origin was established from reviewed sources. The distinctive Stud launcher logo is separate from Roblox branding; neither icon alone proves which executable is running.

## Analyst notes

Stud can open `roblox://` links and `.rbxl` or `.rbxlx` project files, download the Roblox client, and store client state and logs. Treat a `stud` process as a presence lead only when paired with the Flatpak app ID or observed image path. The client on Rosemary is separate from the launcher and may have a different vulnerability and update timeline.

## TPRM intake considerations

**Potential risk.** This is a third-party launcher that obtains and runs another company's desktop client and stores login-related client state in a compatibility prefix. Game assets, Studio projects, optional Discord activity sharing, and session logs may expose account or project information. The project's own documentation says Roblox terms still apply.

**Questions and evidence to request.** Confirm whether gaming and Studio use is permitted, who approves this unofficial distribution channel, how the downloaded client is verified and patched, the Flatpak remote and permissions, account and project data location, optional Discord Rich Presence settings, and handling of local logs and client state after offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:41:15Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No verified Stud-specific security or malware research story was established in the reviewed six-month window. Security claims about Roblox or other launchers are separate scope.

## Sources

- [Stud project README](https://github.com/CatPieLeaf/Stud/blob/main/README.md) (First party; architecture, processes, network behavior, file locations, licensing and affiliation)
- [Flathub Stud listing](https://flathub.org/apps/io.github.catpieleaf.Stud) (Third party; exact chart identity, verified namespace, desktop package)
- [Flathub build manifest](https://github.com/flathub/io.github.catpieleaf.Stud/blob/master/io.github.catpieleaf.Stud.yml) (Third party; command, bundled runtime path, permissions)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=CatPieLeaf%20Stud) (Third party; reviewed 2026-12-29 UTC)
