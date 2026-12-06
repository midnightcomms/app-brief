---
title: Fightcade
slug: fightcade
category: gaming
summary: Retro-game matchmaking client with bundled emulators and rollback peer-to-peer play.
vendor: Fightcade Team
website: https://www.fightcade.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:59Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://www.fightcade.com/
  source_party: first-party
- name: macOS
  scope: Official macOS desktop build; bundled emulator and parent process are context, not a verified main UI image.
  source: https://www.fightcade.com/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.fightcade.Fightcade
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: fc2-electron
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.fightcade.Fightcade/blob/master/scripts/fightcade-launcher.sh
      source_party: third-party
      command_line_marker: /app/fightcade/Fightcade/fc2-electron/fc2-electron
    paths:
    - value: /app/fightcade/Fightcade/fc2-electron/fc2-electron
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.fightcade.Fightcade/blob/master/scripts/fightcade-launcher.sh
      source_party: third-party
    - value: ~/.var/app/com.fightcade.Fightcade/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: "fcade"
      role: "Parent process observed in a February 2026 Fightcade macOS Flycast crash report; image path not established, context only"
      source: https://github.com/blueminder/flycast-dojo/issues/66
      source_party: third-party
      detect: false
    - value: "flycast.osx"
      role: "Bundled Flycast Dojo emulator child process in the same crash report; not Fightcade main UI, context only"
      source: https://github.com/blueminder/flycast-dojo/issues/66
      source_party: third-party
      detect: false
    paths:
    - value: "/Applications/FightCade2.app"
      role: "Observed macOS Fightcade 2 bundle directory; bundle capitalization and user install location vary, context only"
      source: https://github.com/blueminder/flycast-dojo/issues/66
      source_party: third-party
      detect: false
    - value: "/Applications/FightCade2.app/Contents/MacOS/emulator/flycast/flycast.osx"
      role: "Bundled Flycast Dojo child emulator in February 2026 crash report; context only"
      source: https://github.com/blueminder/flycast-dojo/issues/66
      source_party: third-party
      detect: false
recent_research: []
---

# Fightcade

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Fightcade). No exact current NVD CPE was returned for the reviewed Fightcade product search; similar names and dependencies are excluded.

## Application brief

Fightcade combines a Vue/Electron desktop frontend, a Node.js matchmaking service, and bundled FBNeo, Snes9x, and Flycast-Dojo emulator integrations. Its GGPO-based netplay exchanges inputs between peers and uses rollback for low-latency play. The reviewed Linux Flatpak runs /app/bin/fightcade, a shell wrapper that initializes a Wine prefix, emulator configuration, ROM and log directories, then starts the native /app/fightcade/Fightcade/fc2-electron/fc2-electron image through zypak-wrapper. Matchmaking, emulation, and the package launcher are separate telemetry layers; validate com.fightcade.Fightcade before attributing a generic Electron event. [Official product](https://www.fightcade.com/) (First party); [exact Flathub listing](https://flathub.org/apps/com.fightcade.Fightcade) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://www.fightcade.com/) (first-party).
- **macOS:** Official macOS desktop build; bundled emulator and parent process are context, not a verified main UI image. [Source](https://www.fightcade.com/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.fightcade.Fightcade) (third-party).

## Endpoint footprint

**macOS inventory:** Fightcade [offers a macOS build](https://www.fightcade.com/) (first party). A February 2026 macOS crash report places the bundled `flycast.osx` emulator at `/Applications/FightCade2.app/Contents/MacOS/emulator/flycast/flycast.osx` and names parent process `fcade` ([Flycast Dojo issue](https://github.com/blueminder/flycast-dojo/issues/66), third party). These are child and parent context, respectively; the exact main UI image path remains unverified. The [Homebrew cask record](https://formulae.brew.sh/cask/fightcade) also names `Fightcade2.app` but is currently disabled, so it does not establish a current install path or signer.

The reviewed [Flatpak manifest](https://github.com/flathub/com.fightcade.Fightcade/blob/master/com.fightcade.Fightcade.yml) declares `fightcade` as its launch command. The Linux process inventory includes `fc2-electron`, with executable path `/app/fightcade/Fightcade/fc2-electron/fc2-electron`. The Flatpak per-app data and configuration root is `~/.var/app/com.fightcade.Fightcade/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Expected traffic includes Fightcade account and matchmaking services plus direct peer-to-peer GGPO game sessions. Destination peers and ports vary by match and network traversal; no fixed domain or address is safe as a sole product-presence indicator. Correlate fc2-electron with the com.fightcade.Fightcade Flatpak ID, user login, matchmaking and peer connections, and emulator child activity.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Fightcade** [on the package listing](https://flathub.org/apps/com.fightcade.Fightcade) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Fightcade began in 2014 as Pau Oliva’s replacement for the unreliable GGPO client; later contributors include Jordi Ros, César Botana and Jorge Fuentes. The official about page credits them and describes the frontend and backend. An independent source identifies Oliva as a Spanish programmer, supporting Spain as project-origin context; no incorporated publisher, legal founding date, or signing certificate was established. The official site and Flathub show product branding and an icon but do not verify a binary signature. [History source](https://as.com/meristation/2021/05/23/reportajes/1621755558_900865.html?outputType=amp) (Third Party). [Flathub package and icon](https://flathub.org/apps/com.fightcade.Fightcade) (Third party).

## Analyst notes

The manifest installs /app/bin/fightcade as a wrapper; the wrapper explicitly invokes the fc2-electron native image. Windows and macOS package paths and signer subjects were not verified from this Linux build. NVD exact Fightcade product-name CPE and six-month CVE searches returned no matches. The Spanish origin is based on reporting about creator Pau Oliva and is not a claim of a registered company domicile. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review account credentials, public matchmaking and peer exposure, emulator and Wine child processes, ROM provenance and licensing, replay sharing, broad device access, and package update controls. The Flatpak grants network, all-device, PulseAudio and X11 access and uses a Wine base. Ask who may add emulator content or games and how the endpoint team will distinguish the approved package from a repackaged client.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:00:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Fightcade macOS bundled Flycast process and path](https://github.com/blueminder/flycast-dojo/issues/66) (Third party)
- [Fightcade Flathub package and icon](https://flathub.org/apps/com.fightcade.Fightcade) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.fightcade.Fightcade/blob/master/com.fightcade.Fightcade.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.fightcade.Fightcade/blob/master/scripts/fightcade-launcher.sh) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://www.fightcade.com/) (First party)
- [Publisher or project history](https://as.com/meristation/2021/05/23/reportajes/1621755558_900865.html?outputType=amp) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Fightcade) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
