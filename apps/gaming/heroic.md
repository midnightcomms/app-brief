---
title: Heroic
slug: heroic
category: gaming
summary: Game launcher for Epic, GOG, and Amazon libraries, with compatibility runtimes.
vendor: Heroic Games Launcher
website: https://heroicgameslauncher.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:59Z'
supported_os:
- name: Windows
  scope: Vendor desktop build; this profile has no Windows executable claim.
  source: https://www.heroicgameslauncher.com/downloads
  source_party: first-party
- name: macOS
  scope: Official macOS desktop build; project troubleshooting guide identifies the executable path.
  source: https://www.heroicgameslauncher.com/downloads
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub build and executable path.
  source: https://flathub.org/apps/com.heroicgameslauncher.hgl
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: heroic
      role: Main Linux Flatpak process
      source: https://github.com/flathub/com.heroicgameslauncher.hgl/blob/master/com.heroicgameslauncher.hgl.yml
      source_party: third-party
    paths:
    - value: /app/bin/heroic/heroic
      role: Main Linux Flatpak executable image
      source: https://github.com/flathub/com.heroicgameslauncher.hgl/blob/master/com.heroicgameslauncher.hgl.yml
      source_party: third-party
  macOS:
    processes:
    - value: "Heroic"
      role: "macOS desktop image in the project troubleshooting guide"
      source: https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher/wiki/Troubleshooting
      source_party: first-party
      detect: false
    paths:
    - value: "/Applications/Heroic.app/Contents/MacOS/Heroic"
      role: "Exact macOS executable in the project troubleshooting guide"
      source: https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher/wiki/Troubleshooting
      source_party: first-party
recent_research: []
---

# Heroic

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=heroic). An exact current NVD CPE for the Heroic Linux Flatpak build was not established in this review; do not match unrelated products or bundled components.

## Application brief

Heroic manages game libraries and downloads from Epic Games, GOG, and Amazon Prime Gaming. On Linux it can install and select Wine, Proton, and other compatibility components, then launch games as separate child processes. The store accounts, downloaded titles, and compatibility runners each have their own security and licensing implications. [Official product](https://heroicgameslauncher.com/) (First party); [Flathub package](https://flathub.org/apps/com.heroicgameslauncher.hgl) (Third party).

## Operating system support

- **Windows:** Vendor desktop build; this profile has no Windows executable claim. [Vendor source](https://www.heroicgameslauncher.com/downloads) (first-party).
- **macOS:** Official macOS desktop build; project troubleshooting guide identifies the executable path. [Vendor source](https://www.heroicgameslauncher.com/downloads) (first-party).
- **Linux:** Reviewed Flathub build and executable path. [Store source](https://flathub.org/apps/com.heroicgameslauncher.hgl) (third-party).

## Endpoint footprint

**macOS inventory:** The [Heroic project troubleshooting guide](https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher/wiki/Troubleshooting) (first party) names the macOS executable `/Applications/Heroic.app/Contents/MacOS/Heroic` and separate cache and account-data locations under `~/Library/Application Support/heroic`, `~/.config/heroic`, and `~/.config/legendary`. The bare `Heroic` process name is context only because it is too broad alone; the exact bundle path is the stronger presence indicator. Game and runner children are separate from the launcher.

The Flathub manifest extracts the upstream AppImage to `/app/bin/heroic` and runs `zypak-wrapper /app/bin/heroic/heroic` through `/app/bin/heroic-run`. The generated presence hunt targets the real Electron image `heroic`, not the wrapper script. Helper tools such as Legendary and gogdl, plus downloaded games, should be investigated as separate components. The reviewed Linux process is `heroic` and its executable path is `/app/bin/heroic/heroic`. [Endpoint evidence](https://github.com/flathub/com.heroicgameslauncher.hgl/blob/master/com.heroicgameslauncher.hgl.yml) (Third party). No Windows or macOS process or path is inferred from this Linux package.

## Network telemetry

Account authentication, game catalogs, downloads, and update checks reach the selected storefronts and content networks. A connection to Epic, GOG, or Amazon by itself is not proof of Heroic. Correlate the `heroic` process tree and Flathub identity with network events, and treat game traffic separately.

## Signing certificates

No product-specific code-signing certificate subject, serial, or fingerprint was established for this Linux Flatpak image. Verify the configured Flathub remote, installed app ID, build revision, and package provenance locally. Publisher display name is **Heroic Games Launcher** from the [store listing](https://flathub.org/apps/com.heroicgameslauncher.hgl) (Third party); it is not a cryptographic signer assertion.

## Company and iconography

Heroic is presented by its open-source project as a launcher for multiple storefronts. The Flathub listing names Heroic Games Launcher as developer. A single corporate founding year or country was not established from reviewed project evidence; the official site and Flathub provide the project icon and visual identity.

## Analyst notes

A `heroic` process may have many children with unrelated names. Check the AppImage-derived Flatpak revision and its storefront account configuration before interpreting a game or compatibility-runner process as Heroic activity. Generated KQL, Sigma, and LogScale hunts use only the sourced Linux executable identity. They are presence leads and require endpoint context.

## TPRM intake considerations

**Potential risk.** External game installers, Wine/Proton runtimes, and third-party account tokens expand software provenance and data-handling exposure. Ask which storefronts and titles are approved, who owns accounts, where downloads and prefixes are stored, whether device-level gaming is permitted, and how runners and credentials are removed.

**Intake evidence to request.** Confirm the business owner, approved use, installation source and version, data classification, license, update owner, security contact, incident reporting route, and offboarding procedure. Record local Flatpak permissions and user overrides for the deployed build.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Heroic macOS troubleshooting and executable path](https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher/wiki/Troubleshooting) (First party)
- [Heroic official site](https://heroicgameslauncher.com/) (First party)
- [Flathub product listing and icon](https://flathub.org/apps/com.heroicgameslauncher.hgl) (Third party)
- [Product and executable evidence](https://github.com/flathub/com.heroicgameslauncher.hgl/blob/master/com.heroicgameslauncher.hgl.yml) (Third party)
- [NVD CPE keyword search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=heroic) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
