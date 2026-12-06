---
title: Minecraft Bedrock Launcher
slug: minecraft-bedrock-launcher
category: gaming
summary: Unofficial launcher for a purchased Android Minecraft Bedrock build on Linux and macOS.
vendor: minecraft-linux community
website: https://minecraft-linux.github.io/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:59Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/io.mrarm.mcpelauncher
  source_party: third-party
- name: macOS
  scope: Unofficial project macOS bundle; project builder and troubleshooting guide identify two distinct executables.
  source: https://minecraft-linux.github.io/getting_started/index.html
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: mcpelauncher-ui-qt
      role: Reviewed Flathub launch process
      source: https://raw.githubusercontent.com/minecraft-linux/mcpelauncher-ui-qt/024618fd554c9aedea3ad4ea1635cd60c9199df7/CMakeLists.txt
      source_party: first-party
    - source_party: first-party
      value: mcpelauncher-client
      detect: true
      source: https://raw.githubusercontent.com/minecraft-linux/mcpelauncher-client/78904982c13d7bcec7af4b572b18cac83d930d31/CMakeLists.txt
      role: Distinct native compatibility and game-client executable installed by the reviewed
        build.
    paths:
    - value: /app/bin/mcpelauncher-ui-qt
      role: Reviewed Flathub launch executable image
      source: https://raw.githubusercontent.com/minecraft-linux/mcpelauncher-ui-qt/024618fd554c9aedea3ad4ea1635cd60c9199df7/CMakeLists.txt
      source_party: first-party
    - source_party: first-party
      value: /app/bin/mcpelauncher-client
      detect: true
      source: https://raw.githubusercontent.com/minecraft-linux/mcpelauncher-client/78904982c13d7bcec7af4b572b18cac83d930d31/CMakeLists.txt
      role: Installed native game-client executable in the exact Flatpak build.
    - value: ~/.var/app/io.mrarm.mcpelauncher/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: "mcpelauncher-ui-qt"
      role: "Main Qt launcher executable named by the project macOS bundle builder"
      source: https://github.com/minecraft-linux/macos-builder/blob/main/__main__.py
      source_party: first-party
    - value: "mcpelauncher-client"
      role: "Separate native game-client compatibility executable documented for the macOS bundle"
      source: https://mcpelauncher.readthedocs.io/en/latest/troubleshooting/
      source_party: first-party
    paths:
    - value: "/Applications/Minecraft Bedrock Launcher.app/Contents/MacOS/mcpelauncher-ui-qt"
      role: "Main macOS bundle executable path observed in a project issue; upstream builder fixes CFBundleExecutable to this name"
      source: https://github.com/minecraft-linux/mcpelauncher-manifest/issues/1347
      source_party: third-party
    - value: "/Applications/Minecraft Bedrock Launcher.app/Contents/MacOS/mcpelauncher-client"
      role: "Separate game-client executable in project macOS troubleshooting instructions"
      source: https://mcpelauncher.readthedocs.io/en/latest/troubleshooting/
      source_party: first-party
recent_research: []
---

# Minecraft Bedrock Launcher

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=mcpelauncher). No exact current NVD CPE was returned for the reviewed Minecraft Bedrock Launcher product search; similar names and dependencies are excluded. NVD CPE searches for mcpelauncher returned no exact product CPE. Do not substitute Minecraft Bedrock, Mojang, or Microsoft Launcher CPEs.

## Application brief

This is the minecraft-linux community launcher for the Android edition of Minecraft Bedrock, not the official Microsoft Minecraft Launcher and not the game itself. The reviewed Linux Flatpak identifies as io.mrarm.mcpelauncher and runs the native Qt GUI /app/bin/mcpelauncher-ui-qt. Its pinned build also installs /app/bin/mcpelauncher-client, which supplies the compatibility/JNI layer used to start the downloaded Android game code. The launcher manages supported versions and APK retrieval from Google Play; the project documentation says ownership of the Google Play version is required. [Official product](https://minecraft-linux.github.io/) (First party); [exact Flathub listing](https://flathub.org/apps/io.mrarm.mcpelauncher) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/io.mrarm.mcpelauncher) (third-party).
- **macOS:** Unofficial project macOS bundle; project builder and troubleshooting guide identify two distinct executables. [Source](https://minecraft-linux.github.io/getting_started/index.html) (first-party).

## Endpoint footprint

**macOS inventory:** The [project macOS builder](https://github.com/minecraft-linux/macos-builder/blob/main/__main__.py) (first party) names `Minecraft Bedrock Launcher.app` and sets `mcpelauncher-ui-qt` as its bundle executable. The project [troubleshooting guide](https://mcpelauncher.readthedocs.io/en/latest/troubleshooting/) (first party) documents `/Applications/Minecraft Bedrock Launcher.app/Contents/MacOS/mcpelauncher-client` as a separate game-client executable. These are launcher components for the unofficial Android compatibility layer, not the official Minecraft Launcher or a Minecraft game binary. The bundle may be placed outside `/Applications`.

The reviewed [Flatpak manifest](https://github.com/flathub/io.mrarm.mcpelauncher/blob/master/io.mrarm.mcpelauncher.json) declares `mcpelauncher-ui-qt` as its launch command. The Linux process inventory includes `mcpelauncher-ui-qt`, with executable path `/app/bin/mcpelauncher-ui-qt`. The Flatpak per-app data and configuration root is `~/.var/app/io.mrarm.mcpelauncher/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

Additional sourced paths (context only; excluded from detections):

- **Linux context path:** `~/.var/app/io.mrarm.mcpelauncher/data/mcpelauncher` — Observed per-user Flatpak launcher and game-data root; data contents and subpaths vary. [Source](https://github.com/flathub/io.mrarm.mcpelauncher/issues/90) (First party).

## Network telemetry

The Flatpak grants network access. Launcher flows can authenticate to Google Play, check available Android game versions, and download purchased APK assets. Subsequent Microsoft/Xbox sign-in, worlds, or multiplayer are game/client activity and may use separate destinations. Correlate mcpelauncher-ui-qt, mcpelauncher-client, user account flow, and downloaded APK before attributing traffic; a generic minecraft.net or Xbox destination alone does not prove this launcher.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **minecraft-linux** [on the package listing](https://flathub.org/apps/io.mrarm.mcpelauncher) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

minecraft-linux is a community open-source project, distinct from Mojang Studios and Microsoft. Its main public repository dates to June 2018; a legal corporate publisher and national origin were not verified. The exact Flathub listing displays launcher iconography and states the lack of affiliation; the Minecraft brand alone does not identify the package signer. [History source](https://api.github.com/repos/minecraft-linux/mcpelauncher-manifest) (Third Party). [Flathub package and icon](https://flathub.org/apps/io.mrarm.mcpelauncher) (Third party).

## Analyst notes

The public main repository was created in June 2018; no incorporated publisher or country of origin was established. The same project documents Linux and macOS support, while the charted package identity is Linux Flatpak only. The pinned build installs both a Qt launcher and a distinct native game-client binary. The Flathub metadata currently lists launcher v1.8.5. No exact mcpelauncher CPE or six-month product-scoped NVD CVE was found; Minecraft Bedrock game CVEs must not be assigned to this launcher. No verified publisher code-signing certificate was established for the Linux Flatpak. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review whether an unofficial launcher and Android APK execution on desktop are acceptable, how Google Play ownership and account credentials are handled, what game data or worlds are stored, and who can install mods or alternate APKs. Confirm package and downloaded game provenance, update compatibility, and supported-version limits. The project disclaims affiliation with Minecraft, Mojang, and Microsoft; obtain licensing guidance where needed and avoid representing this community project as a Microsoft vendor intake.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:05:38Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Minecraft Bedrock Launcher macOS bundle builder](https://github.com/minecraft-linux/macos-builder/blob/main/__main__.py) (First party)
- [Minecraft Bedrock Launcher Flathub package and icon](https://flathub.org/apps/io.mrarm.mcpelauncher) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/io.mrarm.mcpelauncher/blob/master/io.mrarm.mcpelauncher.json) (Third party)
- [Product-specific executable mapping](https://raw.githubusercontent.com/minecraft-linux/mcpelauncher-ui-qt/024618fd554c9aedea3ad4ea1635cd60c9199df7/CMakeLists.txt) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://minecraft-linux.github.io/getting_started/index.html) (First party)
- [Publisher or project history](https://api.github.com/repos/minecraft-linux/mcpelauncher-manifest) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=mcpelauncher) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
