---
title: RetroDECK
slug: retrodeck
category: gaming
summary: Flatpak gaming platform that organizes ROMs, BIOS files, emulators, saves, and ES-DE
  on Linux.
vendor: RetroDECK Team
website: https://retrodeck.net/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:37:50Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/net.retrodeck.retrodeck
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: es-de
      role: Reviewed Flathub launch process
      source: https://github.com/RetroDECK/components/blob/4b678a5bf4eac87c108cb9a5065f7daf4de92ff8/es-de/component_launcher.sh
      source_party: first-party
      command_line_marker: /app/retrodeck/components/es-de/bin/es-de
      require_marker: true
    - source_party: first-party
      value: retroarch
      detect: false
      source: https://retrodeck.readthedocs.io/en/cooker/wiki_development/general/debug-mode/
      role: Packaged emulator component; generic image and only product context with the RetroDECK
        Flatpak identity.
    - source_party: third-party
      value: rclone
      detect: false
      source: https://github.com/flathub/net.retrodeck.retrodeck/blob/master/net.retrodeck.retrodeck.yml
      role: Optional bundled cloud-file utility; not a standalone RetroDECK presence indicator.
    paths:
    - value: /app/retrodeck/components/es-de/bin/es-de
      role: Reviewed runtime image path; context only with a required product command-line marker
      source: https://github.com/RetroDECK/components/blob/4b678a5bf4eac87c108cb9a5065f7daf4de92ff8/es-de/component_launcher.sh
      source_party: first-party
      detect: false
    - source_party: third-party
      value: /app/bin/retrodeck
      detect: false
      source: https://github.com/flathub/net.retrodeck.retrodeck/blob/master/net.retrodeck.retrodeck.yml
      role: Product-specific Bash entry point installed from retrodeck.sh; not the sustained native
        image.
    - source_party: first-party
      value: /app/retrodeck/components/es-de/component_launcher.sh
      detect: false
      source: https://github.com/RetroDECK/components/blob/4b678a5bf4eac87c108cb9a5065f7daf4de92ff8/es-de/component_launcher.sh
      role: ES-DE component shell launcher called by RetroDECK.
    - source_party: third-party
      value: /app/bin/rclone
      detect: false
      source: https://github.com/flathub/net.retrodeck.retrodeck/blob/master/net.retrodeck.retrodeck.yml
      role: Bundled optional cloud utility, shared with other applications.
    - value: ~/.var/app/net.retrodeck.retrodeck/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# RetroDECK

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RetroDECK). No exact current NVD CPE was returned for the reviewed RetroDECK product search; similar names and dependencies are excluded. NVD exact RetroDECK keyword queries returned no CPE family or product CVE. Do not count vulnerabilities in bundled emulators, ES-DE, rclone, the Flatpak runtime, or unrelated same-name products as a RetroDECK CVE.

## Application brief

RetroDECK is an integrated Linux and Steam Deck retro-gaming Flatpak. It launches the ES-DE frontend, configures and updates packaged emulator and game-engine components, and maintains ROM, BIOS, save, artwork, theme, controller and Steam-integration data. The exact net.retrodeck.retrodeck manifest installs /app/bin/retrodeck by renaming retrodeck.sh; that command is a Bash launcher, not a native image. Its start_retrodeck function calls start_esde, which invokes /app/retrodeck/components/es-de/component_launcher.sh; that script execs the native /app/retrodeck/components/es-de/bin/es-de image with --home pointing to the Flatpak config directory. Bundled emulator images, RetroArch and rclone can also execute, but are components shared with other products and need the Flatpak identity or package path for attribution. [Official product](https://retrodeck.net/) (First party); [exact Flathub listing](https://flathub.org/apps/net.retrodeck.retrodeck) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/net.retrodeck.retrodeck) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/net.retrodeck.retrodeck/blob/master/net.retrodeck.retrodeck.yml) declares `retrodeck` as its launch command. The Linux process inventory includes `es-de`, with executable path `/app/retrodeck/components/es-de/bin/es-de`. The Flatpak per-app data and configuration root is `~/.var/app/net.retrodeck.retrodeck/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

Additional sourced paths (context only; excluded from detections):

- **Linux context path:** `~/retrodeck/` — Typical movable ROM, BIOS, save, artwork and backup data root; may live elsewhere. [Source](https://retrodeck.readthedocs.io/en/latest/wiki_general/faq/) (First party).

## Network telemetry

The Flatpak grants network. ES-DE artwork and metadata scraping, optional RetroAchievements, update checks, component downloads and optional cloud or Steam/Discord integrations can generate traffic to different services based on configuration; a destination alone is weak application-presence evidence. The manifest bundles /app/bin/rclone for optional cloud-file workflows. Correlate network events with the exact Flatpak ID, ES-DE native image path, launcher ancestry and user action. ROM file sources and arbitrary user-configured endpoints should not be promoted to universal RetroDECK indicators.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **RetroDECK Team** [on the package listing](https://flathub.org/apps/net.retrodeck.retrodeck) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

RetroDECK is a volunteer community project founded by Xargon, initially named 351EDECK. Its first-party history places the project origin in Kyoto in 2022. The team publishes documentation, a component build pipeline and Flatpak updates; no separate legal entity or corporate incorporation was established. The branded RetroDECK logo appears in the package and project site, but artwork and a store label are not signature evidence. [History source](https://retrodeck.readthedocs.io/en/latest/wiki_about/story-goals/) (First Party). [Flathub package and icon](https://flathub.org/apps/net.retrodeck.retrodeck) (Third party).

## Analyst notes

The founder says the project began as 351EDECK on 2022-03-04 in Kyoto, Japan and was renamed RetroDECK. The current publisher is a community team, not a verified Japanese-incorporated company. The exact Flatpak uses KDE Platform 6.11 and a manifest-pinned ES-DE component archive; the first-party component launcher shows the product-specific ES-DE image path. The docs confirm ~/.var/app/net.retrodeck.retrodeck/ for Flatpak state and a movable retrodeck/ data tree. NVD exact-name CPE/CVE keyword queries returned zero entries; ES-DE, RetroArch, rclone and individual emulators must be assessed as distinct components. Do not confuse this gaming product with unrelated RetroDeck AI, Android or iOS products. No Linux Flatpak signing subject was verified. The generated Defender KQL, Sigma, and LogScale process templates require both the ES-DE native process image and the product-specific command-line marker; the runtime and wrapper paths remain context only.

## TPRM intake considerations

**Potential risk.** Review provenance and update cadence for the main Flatpak and its many separately built emulator, engine, frontend, codec and utility components. Define rules for ROM/BIOS licensing and ingestion, untrusted game content, emulator plugins, scripts, cloud-sync credentials, account logins, backups and external storage. The reviewed manifest grants host filesystem access, all devices, Bluetooth, Steam data paths, Discord runtime access and network; inspect local overrides and avoid assuming strong isolation from home files. Game saves and BIOS files can contain sensitive user data or licensed material. The application can place its data directory on removable media or NAS, which changes retention and backup scope.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:37:50Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [RetroDECK Flathub package and icon](https://flathub.org/apps/net.retrodeck.retrodeck) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/net.retrodeck.retrodeck/blob/master/net.retrodeck.retrodeck.yml) (Third party)
- [Product-specific executable mapping](https://github.com/RetroDECK/components/blob/4b678a5bf4eac87c108cb9a5065f7daf4de92ff8/es-de/component_launcher.sh) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://retrodeck.readthedocs.io/en/latest/wiki_general/supported-devices/) (First party)
- [Publisher or project history](https://retrodeck.readthedocs.io/en/latest/wiki_about/story-goals/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RetroDECK) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
