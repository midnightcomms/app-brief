---
title: Minecraft Launcher
slug: minecraft-launcher
category: gaming
summary: Official Minecraft PC launcher for account sign-in, game versions, downloads and play.
vendor: Mojang Studios (Microsoft)
website: https://www.minecraft.net/en-us/download
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:59Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://www.minecraft.net/en-us/download
  source_party: first-party
- name: macOS
  scope: Official macOS desktop build; the bootstrap image name is generic and the bundle path is product scoped.
  source: https://www.minecraft.net/en-us/download
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.mojang.Minecraft
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: minecraft-launcher
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.mojang.Minecraft/blob/master/minecraft
      source_party: third-party
      command_line_marker: /app/extra/minecraft-launcher/minecraft-launcher
    paths:
    - value: /app/extra/minecraft-launcher/minecraft-launcher
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.mojang.Minecraft/blob/master/minecraft
      source_party: third-party
    - value: ~/.var/app/com.mojang.Minecraft/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: "launcher"
      role: "macOS bootstrap process for official Minecraft Launcher; generic image name, context only"
      source: https://minecraft.wiki/w/Minecraft_Launcher
      source_party: third-party
      detect: false
    paths:
    - value: "/Applications/Minecraft.app/Contents/MacOS/launcher"
      role: "Documented official macOS launcher bootstrap path; installed app can be relocated"
      source: https://minecraft.wiki/w/Minecraft_Launcher
      source_party: third-party
recent_research:
- title: 'Minecraft2Shell: Security Flaw in Server Resource Packs'
  url: https://craftcontrol.org/news/minecraft2shell-resource-pack-vulnerability/
  published_utc: '2026-12-01'
  scope_note: Third-party technical research on a FreeType issue reachable through Minecraft Java
    Edition resource packs; the official launcher can refresh affected game dependencies, but
    this is not an assigned Minecraft Launcher CVE and the Flathub build needs separate version
    verification.
---

# Minecraft Launcher

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Minecraft+Launcher). No exact current NVD CPE was returned for the reviewed Minecraft Launcher product search; similar names and dependencies are excluded.

## Application brief

The Minecraft Launcher signs the user into a Microsoft/Minecraft account, manages game installations and version selection, downloads runtime and game assets, presents news/profile controls, and launches Minecraft Java Edition as a separate process. The reviewed com.mojang.Minecraft Flatpak is an independently maintained Flathub wrapper around Mojang’s Linux launcher archive, not the Windows Microsoft Store package. Its /app/bin/minecraft shell script ultimately execs the proprietary native /app/extra/minecraft-launcher/minecraft-launcher with a work directory under ~/.minecraft. Java game processes, worlds, mods and resource packs are downstream of the launcher and must be assessed separately. [Official product](https://www.minecraft.net/en-us/download) (First party); [exact Flathub listing](https://flathub.org/apps/com.mojang.Minecraft) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://www.minecraft.net/en-us/download) (first-party).
- **macOS:** Official macOS desktop build; the bootstrap image name is generic and the bundle path is product scoped. [Source](https://www.minecraft.net/en-us/download) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.mojang.Minecraft) (third-party).

## Endpoint footprint

**macOS inventory:** The official Minecraft download page includes macOS. The [Minecraft Wiki launcher guide](https://minecraft.wiki/w/Minecraft_Launcher) (third party) documents `/Applications/Minecraft.app/Contents/MacOS/launcher`; a [Mojang issue report](https://bugs.mojang.com/browse/MCL-26895) also identifies the `Minecraft.app/Contents/MacOS/launcher` bootstrap on Mac. The bare `launcher` image name is generic and context only. The launcher may load a versioned UI component under user application support and start Java game processes; do not treat those as the bootstrap image without separate evidence.

The reviewed [Flatpak manifest](https://github.com/flathub/com.mojang.Minecraft/blob/master/com.mojang.Minecraft.yml) declares `minecraft` as its launch command. The Linux process inventory includes `minecraft-launcher`, with executable path `/app/extra/minecraft-launcher/minecraft-launcher`. The Flatpak per-app data and configuration root is `~/.var/app/com.mojang.Minecraft/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Expected traffic includes Microsoft identity sign-in, Minecraft launcher and game manifest downloads, version assets, optional Realms, and user-selected multiplayer servers. Hostnames and game-server IPs vary by account, edition and version; generic Microsoft identity traffic or a Java server connection alone does not prove this Flatpak. Correlate the native launcher path and com.mojang.Minecraft ID with authenticated launch, game-asset downloads, ~/.minecraft writes and child Java process creation.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Mojang AB** [on the package listing](https://flathub.org/apps/com.mojang.Minecraft) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Mojang began in Stockholm in 2009 and was acquired by Microsoft in 2014. The official Minecraft site describes its Stockholm origin and the download page identifies the launcher’s PC role; third-party company data supports 2009 as the studio founding year. The official game/launcher icon and Flathub artwork are product branding rather than certificate proof. The Flathub chart card is the Linux launcher package com.mojang.Minecraft, not every Minecraft product edition. [History source](https://www.minecraft.net/en-us/article/meet-mojang-studios) (First Party). [Flathub package and icon](https://flathub.org/apps/com.mojang.Minecraft) (Third party).

## Analyst notes

The exact Flathub shell wrapper execs /app/extra/minecraft-launcher/minecraft-launcher; the manifest obtains Mojang’s Linux archive as extra-data with a pinned SHA-256. The launcher path is a Linux Flatpak indicator only. No package-specific signing certificate subject or fingerprint was verified, and Mojang AB as a publisher is not equivalent to a signer. NVD keyword matches for Minecraft Launcher included CVEs in unrelated XianYuLauncher and GravitLauncher, which are excluded. No exact official launcher CPE or six-month launcher CVE was established. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review Microsoft account protection, game entitlement, mod and resource-pack provenance, downloaded Java runtimes, child process execution, arbitrary multiplayer servers, chat and game data, and update ownership. The Flatpak grants network, graphics, audio, X11, read-only Downloads and Discord IPC access, and persists ~/.minecraft. Distinguish the trusted Mojang archive from the Flathub wrapper and inspect the installed revision/hash. Recent Minecraft2Shell research concerns Java Edition and a bundled library, not a vulnerability in the launcher executable; old game versions and offline caches need separate review.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:05:38Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Minecraft2Shell: Security Flaw in Server Resource Packs](https://craftcontrol.org/news/minecraft2shell-resource-pack-vulnerability/) (2026-12-01 UTC): Third-party technical research on a FreeType issue reachable through Minecraft Java Edition resource packs; the official launcher can refresh affected game dependencies, but this is not an assigned Minecraft Launcher CVE and the Flathub build needs separate version verification.

## Sources

- [Minecraft Launcher macOS executable path](https://minecraft.wiki/w/Minecraft_Launcher) (Third party)
- [Minecraft Launcher Flathub package and icon](https://flathub.org/apps/com.mojang.Minecraft) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.mojang.Minecraft/blob/master/com.mojang.Minecraft.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.mojang.Minecraft/blob/master/minecraft) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://www.minecraft.net/en-us/download) (First party)
- [Publisher or project history](https://www.minecraft.net/en-us/article/meet-mojang-studios) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Minecraft+Launcher) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
