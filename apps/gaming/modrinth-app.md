---
title: Modrinth App
slug: modrinth-app
category: gaming
summary: Minecraft launcher and Modrinth content manager for mods, modpacks, instances and servers.
vendor: Rinth, Inc. / Modrinth
website: https://modrinth.com/app
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:59Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://modrinth.com/app
  source_party: first-party
- name: macOS
  scope: Official macOS desktop build; upstream Tauri configuration and a Mac execution report identify the image.
  source: https://modrinth.com/app
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.modrinth.ModrinthApp
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: modrinth-app-wrapped
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.modrinth.ModrinthApp/blob/master/com.modrinth.ModrinthApp.yml
      source_party: third-party
      command_line_marker: /app/bin/modrinth-app-wrapped
    paths:
    - value: /app/bin/modrinth-app-wrapped
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.modrinth.ModrinthApp/blob/master/com.modrinth.ModrinthApp.yml
      source_party: third-party
    - value: ~/.var/app/com.modrinth.ModrinthApp/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: "Modrinth App"
      role: "Main macOS binary name declared by the upstream Tauri application configuration"
      source: https://github.com/modrinth/code/blob/main/apps/app/tauri.conf.json
      source_party: first-party
    paths:
    - value: "/Applications/Modrinth App.app/Contents/MacOS/Modrinth App"
      role: "macOS executable path observed in a 2025 user report; upstream Tauri configuration corroborates the image name"
      source: https://hypixel.net/threads/modrinth-app-quitting-unexpectedly.6000631/
      source_party: third-party
recent_research:
- title: We found malware in 34 Minecraft projects that were still online
  url: https://modgrade.com/articles/modrinth-curseforge-malware-october-2026
  published_utc: '2026-10-27'
  scope_note: Independent research found nine malicious hosted projects on Modrinth among 34 across
    Modrinth and CurseForge; the projects were removed. This concerns downloaded third-party content,
    not a demonstrated compromise of the launcher binary.
- title: 'Sandboxing: A safer way to play with mods'
  url: https://modrinth.com/news/article/sandboxing/
  published_utc: '2026-12-01'
  scope_note: First-party security announcement describes optional per-instance sandboxing in
    Modrinth App and says it was disabled by default at initial release. Verify the installed
    app revision and the instance setting before relying on it.
---

# Modrinth App

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Modrinth+App). No exact current NVD CPE was returned for the reviewed Modrinth App product search; similar names and dependencies are excluded.

## Application brief

Modrinth App, also called Theseus in its source, is a Tauri-based Minecraft launcher integrated with the Modrinth catalog. It creates and imports game instances, chooses Minecraft and mod-loader versions, installs and updates mods and modpacks, manages settings and skins, and launches separate Java game processes. The reviewed com.modrinth.ModrinthApp Flatpak manifest unpacks the vendor Linux AppImage and installs its native ModrinthApp binary as /app/bin/modrinth-app-wrapped. The Flatpak command /app/bin/modrinth-app is a shell wrapper that sets integration paths and execs the renamed native binary with argv[0] set to the Flatpak ID. This Linux package must not be confused with the Windows or macOS installers, the Modrinth website, or arbitrary downloaded mods. [Official product](https://modrinth.com/app) (First party); [exact Flathub listing](https://flathub.org/apps/com.modrinth.ModrinthApp) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://modrinth.com/app) (first-party).
- **macOS:** Official macOS desktop build; upstream Tauri configuration and a Mac execution report identify the image. [Source](https://modrinth.com/app) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.modrinth.ModrinthApp) (third-party).

## Endpoint footprint

**macOS inventory:** The upstream [Tauri application configuration](https://github.com/modrinth/code/blob/main/apps/app/tauri.conf.json) (first party) sets both product and main binary names to `Modrinth App` and includes a macOS bundle. A macOS [installation report](https://github.com/modrinth/code/issues/7812) confirms `Modrinth App.app`, and a separate [macOS bundle inspection](https://github.com/modrinth/code/issues/383) shows `Contents/MacOS/Modrinth App` (third-party reports). `/Applications/Modrinth App.app/Contents/MacOS/Modrinth App` is the standard-location path; installations elsewhere need bundle-ID or signature corroboration. Java game children are separate from the Tauri launcher.

The reviewed [Flatpak manifest](https://github.com/flathub/com.modrinth.ModrinthApp/blob/master/com.modrinth.ModrinthApp.yml) declares `modrinth-app` as its launch command. The Linux process inventory includes `modrinth-app-wrapped`, with executable path `/app/bin/modrinth-app-wrapped`. The Flatpak per-app data and configuration root is `~/.var/app/com.modrinth.ModrinthApp/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Expected application traffic includes Modrinth catalog and account API requests to api.modrinth.com, version/update downloads from launcher-files.modrinth.com, Modrinth-hosted content and media, and optional hosting or shared-instance services. Minecraft and Java child processes may separately contact Microsoft identity and game-asset endpoints, mod-loader/CDN hosts and user-selected game servers. Domain-only telemetry is weak because browsers and other launchers use Modrinth too; correlate the exact Flatpak ID and /app/bin/modrinth-app-wrapped with content downloads and $XDG_DATA_HOME/ModrinthApp instance writes. The reviewed package grants network sharing.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Rinth, Inc** [on the package listing](https://flathub.org/apps/com.modrinth.ModrinthApp) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Modrinth began as a modding project in 2020; Rinth, Inc. operates the service and app. Its terms say the operator is based in Delaware, United States, and identify a US address. Modrinth announced joining Spark Universe in June 2026; that relationship should be treated as current ownership context, while the original project founding year should not be relabeled as the incorporation year of Rinth, Inc. The Flathub listing and vendor site display the distinctive Modrinth App logo, but neither artwork nor the vendor name proves a code-signing certificate for the Linux Flatpak; no package-specific signer subject was verified. [History source](https://modrinth.com/news/article/accelerating-development/) (First Party). [Flathub package and icon](https://flathub.org/apps/com.modrinth.ModrinthApp) (Third party).

## Analyst notes

The exact manifest command is modrinth-app; it installs the vendor AppImage binary to /app/bin/modrinth-app and then renames that binary to /app/bin/modrinth-app-wrapped, replacing /app/bin/modrinth-app with the shell wrapper. The wrapper execs /app/bin/modrinth-app-wrapped with argv[0]=com.modrinth.ModrinthApp. The manifest master branch pins 0.24.0 while the Flathub listing still displayed 0.23.1 at review; verify the installed Flatpak revision before making version claims. The first-party help page gives $XDG_DATA_HOME/ModrinthApp/ as the Linux application data directory; in a default Flatpak this normally resolves below ~/.var/app/com.modrinth.ModrinthApp/data/. NVD keyword searches found no official exact Modrinth App CPE or six-month product CVE. Malware in third-party hosted mods and Java runtime issues are different product scopes. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review Microsoft and Modrinth account handling, downloaded JAR provenance, content-review process, mod and modpack permissions, Java runtime updates, child-process execution, multiplayer destination controls, and data retained in local instances. The vendor says optional instance sandboxing was introduced December 2026 but disabled by default for the initial release, so the Flatpak sandbox alone does not guarantee that launched mods cannot reach user data or the network. Confirm whether sandboxing is enabled and whether its allowlists suit approved workloads. The reviewed Flatpak grants input, graphics, audio, network, Discord IPC and read-only access to Downloads and several other launcher directories. Modrinth privacy terms describe account, download, playtime and PostHog usage data; assess retention, processors and transfer needs. The announced Spark Universe acquisition changes vendor governance and warrants normal intake review.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:12:59Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [We found malware in 34 Minecraft projects that were still online](https://modgrade.com/articles/modrinth-curseforge-malware-october-2026) (2026-10-27 UTC): Independent research found nine malicious hosted projects on Modrinth among 34 across Modrinth and CurseForge; the projects were removed. This concerns downloaded third-party content, not a demonstrated compromise of the launcher binary.
- [Sandboxing: A safer way to play with mods](https://modrinth.com/news/article/sandboxing/) (2026-12-01 UTC): First-party security announcement describes optional per-instance sandboxing in Modrinth App and says it was disabled by default at initial release. Verify the installed app revision and the instance setting before relying on it.

## Sources

- [Modrinth App Tauri macOS bundle configuration](https://github.com/modrinth/code/blob/main/apps/app/tauri.conf.json) (First party)
- [Modrinth App Flathub package and icon](https://flathub.org/apps/com.modrinth.ModrinthApp) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.modrinth.ModrinthApp/blob/master/com.modrinth.ModrinthApp.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.modrinth.ModrinthApp/blob/master/com.modrinth.ModrinthApp.yml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://modrinth.com/app) (First party)
- [Publisher or project history](https://modrinth.com/news/article/accelerating-development/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Modrinth+App) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
