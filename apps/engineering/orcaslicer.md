---
title: OrcaSlicer
slug: orcaslicer
category: engineering
summary: FDM 3D-print slicer for preparing, previewing, and sending printer jobs.
vendor: OrcaSlicer Contributors
website: https://www.orcaslicer.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:09Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://www.orcaslicer.com/download/
  source_party: first-party
- name: macOS
  scope: Official Mac build; app executable and observed Applications path are listed below.
  source: https://www.orcaslicer.com/download/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.orcaslicer.OrcaSlicer
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: orca-slicer
      role: Reviewed Flathub launch process
      source: https://github.com/OrcaSlicer/OrcaSlicer/blob/40c05129f566f3aef354ef4f9a6b3761fc678365/scripts/flatpak/entrypoint
      source_party: first-party
    paths:
    - value: /app/bin/orca-slicer
      role: Reviewed Flathub launch executable image
      source: https://github.com/OrcaSlicer/OrcaSlicer/blob/40c05129f566f3aef354ef4f9a6b3761fc678365/scripts/flatpak/entrypoint
      source_party: first-party
    - value: ~/.var/app/com.orcaslicer.OrcaSlicer/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: OrcaSlicer
      role: OrcaSlicer Mac application executable built by the project
      source: https://github.com/OrcaSlicer/OrcaSlicer/blob/main/build_release_macos.sh
      source_party: first-party
    paths:
    - value: /Applications/OrcaSlicer.app/Contents/MacOS/OrcaSlicer
      role: Mac slicer image observed in a project-specific crash report
      source: https://github.com/OrcaSlicer/OrcaSlicer/issues/12276
      source_party: third-party
recent_research:
- title: V2.5.1 - OrcaSlicer Wiki
  url: https://www.orcaslicer.com/wiki/releases/release_2_5_1
  published_utc: '2026-11-14'
  scope_note: Official release notes describe three fixes. The AMF XML expansion issue affected
    Windows and macOS; package trust and CA behavior have separate scopes. No product CVE IDs
    were established in the reviewed NVD search.
---

# OrcaSlicer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OrcaSlicer). No exact current NVD CPE was returned for the reviewed OrcaSlicer product search; similar names and dependencies are excluded.

## Application brief

OrcaSlicer imports model and project files, creates printer and filament profiles, slices toolpaths to G-code, previews jobs, and can upload or control prints through configured LAN or cloud print hosts. The reviewed Flathub package starts an entrypoint script that execs the native /app/bin/orca-slicer image. Its manifest grants home and removable-media file access, all devices, network access, and UDisks2 calls. Optional Python plugins and downloaded printer profiles add a supply-chain boundary. [Official product](https://www.orcaslicer.com/) (First party); [exact Flathub listing](https://flathub.org/apps/com.orcaslicer.OrcaSlicer) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://www.orcaslicer.com/download/) (first-party).
- **macOS:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://www.orcaslicer.com/download/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.orcaslicer.OrcaSlicer) (third-party).

## Endpoint footprint

The [OrcaSlicer macOS release script](https://github.com/OrcaSlicer/OrcaSlicer/blob/main/build_release_macos.sh) builds `OrcaSlicer.app/Contents/MacOS/OrcaSlicer` (first-party). A [project issue crash report](https://github.com/OrcaSlicer/OrcaSlicer/issues/12276) records that image at `/Applications/OrcaSlicer.app/Contents/MacOS/OrcaSlicer` (third-party product observation; reviewed 2026-12-06T21:22:09Z). This is the official Mac app bundle, separate from the Linux Flatpak executable; user-moved bundles require a different full path.

The reviewed [Flatpak manifest](https://github.com/flathub/com.orcaslicer.OrcaSlicer/blob/master/com.orcaslicer.OrcaSlicer.yml) declares `entrypoint` as its launch command. The Linux process inventory includes `orca-slicer`, with executable path `/app/bin/orca-slicer`. The Flatpak per-app data and configuration root is `~/.var/app/com.orcaslicer.OrcaSlicer/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Printer connections vary by configured Bambu Lab, Moonraker, OctoPrint-compatible, vendor cloud, and plugin host. The official 2.5.1 notes discuss LAN printer HTTPS CA files and PyPI package installation by a bundled uv tool, so network telemetry should be tied to the orca-slicer image, destination printer or plugin, and user action rather than a universal domain list.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **SoftFever** [on the package listing](https://flathub.org/apps/com.orcaslicer.OrcaSlicer) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The OrcaSlicer public repository was created in July 2022 and the project is maintained by SoftFever and contributors. The reviewed sources did not establish a single incorporated publisher or country of origin. The official project site and Flathub package display the slicer icon; Flathub branding is not a cryptographic signer assertion. [History source](https://api.github.com/repos/OrcaSlicer/OrcaSlicer) (Third Party). [Flathub package and icon](https://flathub.org/apps/com.orcaslicer.OrcaSlicer) (Third party).

## Analyst notes

The pinned reviewed source entrypoint calls exec /app/bin/orca-slicer; entrypoint itself is a shell wrapper. The OrcaSlicer 2.5.1 release documents AMF XML entity expansion on Windows and macOS, bundled uv trust material, and a Bambu Lab LAN HTTPS CA behavior fix; no product-specific CVE IDs were found for those items in the reviewed NVD product-name search. Do not promote dependency CVEs into an OrcaSlicer count without affected-build evidence. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review model and G-code data classification, printer credentials, LAN and cloud destinations, plugin publishers and Python package execution, profile updates, camera or device access, signing of Windows builds, and the broad Flatpak filesystem and device grants. Validate the installed release: version 2.5.1 fixed AMF XML expansion and bundled package trust issues, with different affected-platform scopes.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:54:41Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [V2.5.1 - OrcaSlicer Wiki](https://www.orcaslicer.com/wiki/releases/release_2_5_1) (2026-11-14 UTC): Official release notes describe three fixes. The AMF XML expansion issue affected Windows and macOS; package trust and CA behavior have separate scopes. No product CVE IDs were established in the reviewed NVD search.

## Sources

- [OrcaSlicer Flathub package and icon](https://flathub.org/apps/com.orcaslicer.OrcaSlicer) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.orcaslicer.OrcaSlicer/blob/master/com.orcaslicer.OrcaSlicer.yml) (Third party)
- [Product-specific executable mapping](https://github.com/OrcaSlicer/OrcaSlicer/blob/40c05129f566f3aef354ef4f9a6b3761fc678365/scripts/flatpak/entrypoint) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://www.orcaslicer.com/download/) (First party)
- [Publisher or project history](https://api.github.com/repos/OrcaSlicer/OrcaSlicer) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OrcaSlicer) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
