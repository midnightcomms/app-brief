---
title: Lutris
slug: lutris
category: gaming
summary: Linux game library and launcher integrating Wine runners, native titles, emulators, and
  storefronts.
vendor: Lutris Team
website: https://lutris.net/
updated: '2026-12-06'
updated_utc: '2026-12-06T19:18:02Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/net.lutris.Lutris
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: lutris
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/net.lutris.Lutris/blob/beta/net.lutris.Lutris.yml
      source_party: third-party
      command_line_marker: /app/bin/lutris
    paths:
    - value: /app/bin/lutris
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/net.lutris.Lutris/blob/beta/net.lutris.Lutris.yml
      source_party: third-party
    - value: ~/.var/app/net.lutris.Lutris/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Lutris

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Lutris). No exact current NVD CPE was returned for the reviewed Lutris product search; similar names and dependencies are excluded.

## Application brief

Lutris manages game installation scripts, downloaded runners, libraries, and launch parameters across Linux games, Wine, and emulators. The reviewed Flatpak has home-directory, removable-media, device, and network access plus executable compatibility runners. Installer scripts and games can introduce separate process and network footprints. [Official product](https://lutris.net/) (First party); [exact Flathub listing](https://flathub.org/apps/net.lutris.Lutris) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/net.lutris.Lutris) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/net.lutris.Lutris/blob/beta/net.lutris.Lutris.yml) declares `lutris` as its launch command. The Linux process inventory includes `lutris`, with executable path `/app/bin/lutris`. The Flatpak per-app data and configuration root is `~/.var/app/net.lutris.Lutris/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Lutris can contact its catalog, selected storefronts, runner repositories, and game servers; destination sets vary by installed games. A network event should be tied to the Lutris process tree or a specific runner before assigning ownership.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Lutris Team** [on the package listing](https://flathub.org/apps/net.lutris.Lutris) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Lutris began as Mathieu Comandon’s Linux game-management project in 2009 and is now maintained by a community team. A single legal publisher and founding country were not established by the reviewed project sources. The official site and Flathub show the Lutris emblem. [History source](https://events.canonical.com/event/2/contributions/119/) (Third party). [Flathub package and icon](https://flathub.org/apps/net.lutris.Lutris) (Third party).

## Analyst notes

lutris is the Flathub launch command for a Python-based application. The process may appear under an interpreter in some sensors, so confirm command line and Flatpak ID before concluding absence. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review third-party installation scripts, Wine runners, game licenses, executable downloads, home-directory access, and whether the platform is appropriate on managed endpoints. Record how games and launchers receive security updates.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:18:02Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Lutris Flathub package and icon](https://flathub.org/apps/net.lutris.Lutris) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/net.lutris.Lutris/blob/beta/net.lutris.Lutris.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/net.lutris.Lutris/blob/beta/net.lutris.Lutris.yml) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://flathub.org/apps/net.lutris.Lutris) (First party)
- [Publisher or project history](https://events.canonical.com/event/2/contributions/119/) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Lutris) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
