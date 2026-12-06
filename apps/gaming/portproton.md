---
title: PortProton
slug: portproton
category: gaming
summary: Linux launcher that configures Wine-based prefixes and components to run Windows games.
vendor: Mikhail Tergoev / Linux-Gaming.ru
website: https://linux-gaming.ru/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:05:38Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/ru.linux_gaming.PortProton
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: portproton
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/ru.linux_gaming.PortProton/blob/master/ru.linux_gaming.PortProton.yml
      source_party: third-party
      command_line_marker: /app/bin/portproton
    paths:
    - value: /app/bin/portproton
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/ru.linux_gaming.PortProton/blob/master/ru.linux_gaming.PortProton.yml
      source_party: third-party
    - value: ~/.var/app/ru.linux_gaming.PortProton/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# PortProton

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PortProton). No exact current NVD CPE was returned for the reviewed PortProton product search; similar names and dependencies are excluded.

## Application brief

PortProton provides a GUI and scripts for launching Windows games on Linux. It creates a Wine prefix, combines Wine with graphics and performance components, and offers prepared launch configurations for selected games. The reviewed ru.linux_gaming.PortProton Flatpak packages a versioned PortProton_ALT Bash launcher at /app/bin/portproton. On first use that launcher retrieves the PortWINE script archive from the Linux-Gaming host or fallbacks, installs its contents into a user data directory, and runs setup.sh; later it invokes start.sh. Games, Wine, graphics helpers, and Bash are children or dependencies, not unique PortProton executables. [Official product](https://linux-gaming.ru/) (First party); [exact Flathub listing](https://flathub.org/apps/ru.linux_gaming.PortProton) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/ru.linux_gaming.PortProton) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/ru.linux_gaming.PortProton/blob/master/ru.linux_gaming.PortProton.yml) declares `portproton` as its launch command. The Linux process inventory includes `portproton`, with executable path `/app/bin/portproton`. The Flatpak per-app data and configuration root is `~/.var/app/ru.linux_gaming.PortProton/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The manifest grants network access. The versioned launcher contacts git.linux-gaming.ru for PortWINE master.tar.gz, falling back to gitlab.eterfund.ru and then github.com/Castro-Fidel/PortWINE. Launched games, launchers, and Wine components have their own unrelated game-service, authentication, update, and telemetry traffic. Correlate the launcher command line and archive download with process ancestry; the three source hosts are update/configuration infrastructure and not exclusive installation proof.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Mikhail Tergoev** [on the package listing](https://flathub.org/apps/ru.linux_gaming.PortProton) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Mikhail Tergoev is identified as PortProton developer and Linux-Gaming.ru is the project community. His employer Basalt SPO described PortProton publicly in 2024 and is a Russian company; employment does not establish Basalt ownership or incorporation of PortProton. The public PortProton_ALT launcher repository dates to 2023; its icon is shipped as ru.linux_gaming.PortProton.svg in the Flatpak manifest. The native launcher is a script and no code-signing identity was established. [History source](https://api.github.com/repos/Castro-Fidel/PortProton_ALT) (Third Party). [Flathub package and icon](https://flathub.org/apps/ru.linux_gaming.PortProton) (Third party).

## Analyst notes

Exact chart identity is ru.linux_gaming.PortProton. The Flathub manifest installs the versioned Bash script to /app/bin/portproton and sets command portproton. Process telemetry may show interpreter bash, so require the full /app/bin/portproton command-line marker when FileName does not preserve the script name; never treat generic bash or Wine as product-specific detection. The fetched setup.sh and start.sh live under XDG_DATA_HOME, which varies by Flatpak user configuration; they are context, not stable fixed paths. The PortProton_ALT source repository was created 2023-11-10; this dates the reviewed launcher project, not the original PortProton concept, which its developer traces to earlier PortWoT work. Russia is the location of the developer's employer in 2024, not proof of an incorporated PortProton entity. No signing certificate was verified for this Flatpak. NVD exact CPE search returned zero; the sole PortProton name-matched recent CVE, CVE-2026-59678, explicitly affects the distinct PortProtonQt frontend and is excluded from the product count. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review the first-run download and execution of mutable master-branch scripts, archive integrity and provenance, update cadence, and whether the versioned launcher pins its later fetched code. The Flatpak grants host filesystem, all devices, network, Bluetooth, multiarch, UDisks2 and NetworkManager D-Bus, so inspect gaming-device and host-access needs and restrict installation where endpoint policy requires it. Assess third-party Windows games and launchers separately for account, privacy, licensing, and anti-cheat impact. Confirm whether local policy permits executable code fetched at runtime.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:05:38Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [PortProton Flathub package and icon](https://flathub.org/apps/ru.linux_gaming.PortProton) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/ru.linux_gaming.PortProton/blob/master/ru.linux_gaming.PortProton.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/ru.linux_gaming.PortProton/blob/master/ru.linux_gaming.PortProton.yml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/flathub/ru.linux_gaming.PortProton/blob/master/README.md) (First party)
- [Publisher or project history](https://api.github.com/repos/Castro-Fidel/PortProton_ALT) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PortProton) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
