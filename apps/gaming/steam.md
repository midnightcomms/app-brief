---
title: Steam
slug: steam
category: gaming
summary: Game storefront, launcher, updater, social platform, and runtime for downloaded games.
vendor: Valve Corporation
website: https://store.steampowered.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:15:19Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://store.steampowered.com/about/
  source_party: first-party
- name: macOS
  scope: Official desktop availability; the separate macOS image evidence below is scoped to an observed client build.
  source: https://store.steampowered.com/about/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.valvesoftware.Steam
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: steam_osx
      role: macOS client executable observed in a Steam community crash report; verify installed client build
      source: https://steamcommunity.com/discussions/forum/2/601914904286492058/
      source_party: third-party
    paths:
    - value: /Applications/Steam.app/Contents/MacOS/steam_osx
      role: macOS client path in the same crash report; package updates may alter internal layout
      source: https://steamcommunity.com/discussions/forum/2/601914904286492058/
      source_party: third-party
  Linux:
    processes:
    - value: steam
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.valvesoftware.Steam/blob/beta/com.valvesoftware.Steam.yml
      source_party: third-party
      command_line_marker: /app/bin/steam
    paths:
    - value: /app/bin/steam
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.valvesoftware.Steam/blob/beta/com.valvesoftware.Steam.yml
      source_party: third-party
    - value: ~/.var/app/com.valvesoftware.Steam/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: Turning the Valve - Exploiting RCE and LPE in the Steam Platform
  url: https://atredis.com/blog/2026/10/28/turning-the-valve/
  published_utc: '2026-10-28'
  scope_note: Atredis describes Steam platform RCE and local privilege escalation paths; the Windows
    service findings do not automatically apply to this Linux Flatpak.
---

# Steam

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:valvesoftware:steam_client:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Steam). NVD has the product family a:valvesoftware:steam_client; match affected versions to the installed Flathub build.

## Application brief

Steam authenticates users, manages game purchases and downloads, launches native games and Proton compatibility layers, and supplies chat, workshop, overlay, and cloud-save services. The Flathub package is a wrapper around Valve’s Linux client; the manifest creates /app/bin/steam as a symlink to a Python wrapper and invokes /app/lib/steam/bin_steam.sh. Game and client binaries downloaded after installation live under the per-user Steam data tree. [Official product](https://store.steampowered.com/) (First party); [exact Flathub listing](https://flathub.org/apps/com.valvesoftware.Steam) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://store.steampowered.com/about/) (first-party).
- **macOS:** Official desktop availability. A separately observed client image and path are listed below; their source is version scoped. [Source](https://store.steampowered.com/about/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.valvesoftware.Steam) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.valvesoftware.Steam/blob/beta/com.valvesoftware.Steam.yml) declares `steam` as its launch command. The Linux process inventory includes `steam`, with executable path `/app/bin/steam`. The Flatpak per-app data and configuration root is `~/.var/app/com.valvesoftware.Steam/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths. A [macOS Steam community crash report](https://steamcommunity.com/discussions/forum/2/601914904286492058/) (Third party) identifies `steam_osx` at `/Applications/Steam.app/Contents/MacOS/steam_osx` in the reported client build. The Mac path is distinct from the Linux Flatpak wrapper; verify the installed client and signer before attribution.

## Network telemetry

The client contacts Steam authentication, store, content-delivery, chat, and cloud services; downloaded games can contact unrelated publishers. Network events attributed to a steam process require the actual executable path, user, and destination context. No single stable hostname or IP range was promoted as a presence indicator.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Valve Corporation** [on the package listing](https://flathub.org/apps/com.valvesoftware.Steam) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Valve says it was founded in 1996 and is based in Bellevue, Washington. Steam launched later as Valve’s digital-distribution platform. Valve’s official site and the Flathub listing provide current branding; the Flathub icon is not evidence of a signed client binary. [History source](https://www.valvesoftware.com/en/press) (First party). [Flathub package and icon](https://flathub.org/apps/com.valvesoftware.Steam) (Third party).

## Analyst notes

The /app/bin/steam launcher is a Python wrapper, so EDR process-file naming can differ from the desktop command. Correlate FileName steam with the Flatpak app ID and ~/.var/app/com.valvesoftware.Steam/data/Steam; the generated path hunt is a launch-stage lead, not an exhaustive inventory of downloaded Steam binaries. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Assess account ownership, purchasing controls, game license terms, child-process execution, downloaded game and mod provenance, cloud-save data, and local-network remote-play policy. Steam game installers and Proton can execute additional code beyond the launch client.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-06 through 2026-12-06 UTC and associated with the mapped CPE family; checked 2026-12-06T19:18:02Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

- [Turning the Valve - Exploiting RCE and LPE in the Steam Platform](https://atredis.com/blog/2026/10/28/turning-the-valve/) (2026-10-28 UTC): Atredis describes Steam platform RCE and local privilege escalation paths; the Windows service findings do not automatically apply to this Linux Flatpak.

## Sources

- [Steam Flathub package and icon](https://flathub.org/apps/com.valvesoftware.Steam) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.valvesoftware.Steam/blob/beta/com.valvesoftware.Steam.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.valvesoftware.Steam/blob/beta/com.valvesoftware.Steam.yml) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://store.steampowered.com/about/) (First party)
- [Publisher or project history](https://www.valvesoftware.com/en/press) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Steam) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
