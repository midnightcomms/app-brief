---
title: PrimeHack
slug: primehack
category: gaming
summary: Dolphin emulator fork with Metroid Prime mouse, keyboard, and dual-stick controls.
vendor: PrimeHack Contributors
website: https://github.com/shiiion/dolphin
updated: '2026-12-06'
updated_utc: '2026-12-06T19:54:41Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/io.github.shiiion.primehack
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: primehack-wrapper
      role: Product-specific Flathub launch script; interpreter command-line marker
      source: https://github.com/flathub/io.github.shiiion.primehack/blob/master/io.github.shiiion.primehack.yml
      source_party: third-party
      command_line_marker: /app/bin/primehack-wrapper
    - value: dolphin-emu
      role: Native child image shared with other Dolphin variants; context only
      source: https://github.com/flathub/io.github.shiiion.primehack/blob/master/io.github.shiiion.primehack.yml
      source_party: third-party
      detect: false
    paths:
    - value: /app/bin/primehack-wrapper
      role: Product-specific Flathub launcher
      source: https://github.com/flathub/io.github.shiiion.primehack/blob/master/io.github.shiiion.primehack.yml
      source_party: third-party
    - value: /app/bin/dolphin-emu
      role: Native child executable shared with other Dolphin variants; context only
      source: https://github.com/flathub/io.github.shiiion.primehack/blob/master/io.github.shiiion.primehack.yml
      source_party: third-party
      detect: false
    - value: ~/.var/app/io.github.shiiion.primehack/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# PrimeHack

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PrimeHack). No exact current NVD CPE was returned for the reviewed PrimeHack product search; similar names and dependencies are excluded.

## Application brief

PrimeHack is a Dolphin Emulator fork tuned for the Metroid Prime games. The reviewed Flatpak invokes the shell-generated primehack-wrapper, which creates Discord IPC links before starting the native dolphin-emu image. The executable name overlaps ordinary Dolphin builds, so a process or /app/bin path hit alone cannot establish PrimeHack presence; verify the Flatpak application ID and revision. The manifest grants host filesystem read access, all devices, network access, and a Discord runtime directory. [Official product](https://github.com/shiiion/dolphin) (First party); [exact Flathub listing](https://flathub.org/apps/io.github.shiiion.primehack) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/io.github.shiiion.primehack) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/io.github.shiiion.primehack/blob/master/io.github.shiiion.primehack.yml) declares `primehack-wrapper` at `/app/bin/primehack-wrapper` as its launch command. That script starts the native `dolphin-emu` image at `/app/bin/dolphin-emu`. The latter name is shared with other Dolphin builds, so it is listed as context only. The Flatpak per-app data and configuration root is `~/.var/app/io.github.shiiion.primehack/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The manifest grants network access, and the fork inherits Dolphin networking features such as Netplay and online game services. Destinations depend on enabled emulator features, configured peers, and accounts; a connection is not a fixed PrimeHack service indicator. Correlate the dolphin-emu process with the io.github.shiiion.primehack Flatpak identity and game activity.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Shiiion, SirMangler** [on the package listing](https://flathub.org/apps/io.github.shiiion.primehack) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The public shiiion/dolphin fork repository was created in November 2017. PrimeHack is a community fork credited to Shiiion and SirMangler in Flathub metadata; the repository date establishes project activity, not a legal company founding date. No incorporated publisher or country of origin was verified. The icon on Flathub is package identity metadata, not proof of executable signing. [History source](https://api.github.com/repos/shiiion/dolphin) (Third Party). [Flathub package and icon](https://flathub.org/apps/io.github.shiiion.primehack) (Third party).

## Analyst notes

The manifest constructs primehack-wrapper as a script whose final command is dolphin-emu; the fork CMake file installs dolphin-emu in the app binary directory. The generated hunts use the distinctive wrapper path and command line; the native child image remains context only because it is shared with other Dolphin variants. Corroborate a hit with the Flatpak ID. A [September 2026 upstream Dolphin advisory](https://github.com/dolphin-emu/dolphin/security/advisories/GHSA-4q28-hhjv-hf3f) may require fork-specific version analysis and is not asserted to affect PrimeHack. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review provenance and licensing of game images and firmware, controller and device permissions, host-read file scope, Discord IPC integration, Netplay peers, and the fork patch cadence against upstream Dolphin security fixes. Inspect the installed Flatpak ID before attributing generic dolphin-emu telemetry to PrimeHack.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:54:41Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [PrimeHack Flathub package and icon](https://flathub.org/apps/io.github.shiiion.primehack) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/io.github.shiiion.primehack/blob/master/io.github.shiiion.primehack.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/io.github.shiiion.primehack/blob/master/io.github.shiiion.primehack.yml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://flathub.org/apps/io.github.shiiion.primehack) (Third party)
- [Publisher or project history](https://api.github.com/repos/shiiion/dolphin) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PrimeHack) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
