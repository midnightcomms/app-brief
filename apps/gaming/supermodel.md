---
title: Supermodel
slug: supermodel
category: gaming
summary: Open-source emulator for Sega Model 3 arcade hardware and legally obtained game ROMs.
vendor: The Supermodel Team
website: https://www.supermodel3.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:29:48Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://github.com/trzy/Supermodel
  source_party: first-party
- name: macOS
  scope: Official macOS build; upstream build rules name the native command-line executable, with no fixed system installation directory.
  source: https://github.com/trzy/Supermodel
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.supermodel3.Supermodel
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: "supermodel"
      role: "Official macOS build; upstream build rules name the native command-line executable, with no fixed system installation directory."
      source: "https://github.com/trzy/Supermodel/blob/master/Makefiles/Rules.inc"
      source_party: "first-party"
      detect: true
    paths: []
  Linux:
    processes:
    - value: supermodel
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.supermodel3.Supermodel/blob/master/com.supermodel3.Supermodel.yaml
      source_party: third-party
    paths:
    - value: /app/bin/supermodel
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.supermodel3.Supermodel/blob/master/com.supermodel3.Supermodel.yaml
      source_party: third-party
    - source_party: third-party
      value: /app/bin/Assets
      role: Manifest-copied emulator asset/config/documentation directory; context only
      source: https://github.com/flathub/com.supermodel3.Supermodel/blob/master/com.supermodel3.Supermodel.yaml
      detect: false
    - source_party: third-party
      value: /app/bin/Config
      role: Manifest-copied emulator asset/config/documentation directory; context only
      source: https://github.com/flathub/com.supermodel3.Supermodel/blob/master/com.supermodel3.Supermodel.yaml
      detect: false
    - source_party: third-party
      value: /app/bin/Docs
      role: Manifest-copied emulator asset/config/documentation directory; context only
      source: https://github.com/flathub/com.supermodel3.Supermodel/blob/master/com.supermodel3.Supermodel.yaml
      detect: false
    - value: ~/.var/app/com.supermodel3.Supermodel/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Supermodel

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Supermodel+emulator). No exact current NVD CPE was returned for the reviewed Supermodel product search; similar names and dependencies are excluded.

## Application brief

Supermodel emulates the Sega Model 3 arcade board, including PowerPC CPU, graphics, audio, controls, and optional network board behavior. Users provide compatible arcade ROM images and configuration files. The reviewed Flathub manifest compiles the native image and explicitly installs it as /app/bin/supermodel. The process indicates an emulator, not a particular game or ROM provenance. [Official product](https://www.supermodel3.com/) (First party); [exact Flathub listing](https://flathub.org/apps/com.supermodel3.Supermodel) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://github.com/trzy/Supermodel) (first-party).
- **macOS:** Official macOS build; upstream build rules name the native command-line executable, with no fixed system installation directory. [Source](https://github.com/trzy/Supermodel) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.supermodel3.Supermodel) (third-party).

## Endpoint footprint

**macOS inventory.** The current upstream [build rules](https://github.com/trzy/Supermodel/blob/master/Makefiles/Rules.inc) name the native executable `supermodel`; the [project README](https://github.com/trzy/Supermodel/blob/master/README.md) confirms macOS releases. Supermodel is distributed as an extracted command-line package, so no fixed absolute installed path or `.app` bundle is asserted. Resolve the executable location and hash on each endpoint.

The reviewed [Flatpak manifest](https://github.com/flathub/com.supermodel3.Supermodel/blob/master/com.supermodel3.Supermodel.yaml) declares `supermodel` as its launch command. The Linux process inventory includes `supermodel`, with executable path `/app/bin/supermodel`. The Flatpak per-app data and configuration root is `~/.var/app/com.supermodel3.Supermodel/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The upstream project supports low-latency network play, and the reviewed Flatpak enables network access and includes SDL_net. Actual remote IPs depend on configured game peers; no fixed vendor telemetry domain was verified. Correlate a supermodel process with game arguments and peer traffic before attributing the network event.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The Supermodel Team** [on the package listing](https://flathub.org/apps/com.supermodel3.Supermodel) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Bart Trzynadlowski says the project began as a 2003 collaboration with Ville Linde and Stefano Teso; the first playable public version arrived in 2011. The Supermodel Team is a volunteer project with no incorporated vendor or single country of origin established. The Flathub icon and project branding are package metadata rather than signature evidence. [History source](https://www.trzy.org/) (First Party). [Flathub package and icon](https://flathub.org/apps/com.supermodel3.Supermodel) (Third party).

## Analyst notes

The manifest installs a native supermodel executable at /app/bin/supermodel and copies Assets, Config, and Docs under the application binary tree. The reviewed Flatpak allows network access and persists a .supermodel home directory; other distributions can use different paths. Sega is the emulated hardware owner, not the publisher of this emulator. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Approve the source and legal basis for game ROMs and BIOS material, review parsing of untrusted game images, controller and Bluetooth permissions, host filesystem access, and network play to peers. Determine whether the broad home and read-only host access in this Flatpak is acceptable for managed endpoints.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:00:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Upstream executable build rules](https://github.com/trzy/Supermodel/blob/master/Makefiles/Rules.inc) (First party)
- [Upstream macOS availability and releases](https://github.com/trzy/Supermodel/blob/master/README.md) (First party)
- [Supermodel Flathub package and icon](https://flathub.org/apps/com.supermodel3.Supermodel) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.supermodel3.Supermodel/blob/master/com.supermodel3.Supermodel.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.supermodel3.Supermodel/blob/master/com.supermodel3.Supermodel.yaml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/trzy/Supermodel) (First party)
- [Publisher or project history](https://www.trzy.org/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Supermodel+emulator) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
