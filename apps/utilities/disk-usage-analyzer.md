---
title: Disk Usage Analyzer
slug: disk-usage-analyzer
category: utilities
summary: GNOME disk usage viewer that scans storage and presents directory sizes as a tree and
  charts.
vendor: The GNOME Project
website: https://apps.gnome.org/en/Baobab/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:12:59Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.gnome.baobab
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: baobab
      role: Reviewed Flathub launch process
      source: https://github.com/GNOME/baobab/blob/master/src/meson.build
      source_party: first-party
    paths:
    - value: /app/bin/baobab
      role: Reviewed Flathub launch executable image
      source: https://github.com/GNOME/baobab/blob/master/src/meson.build
      source_party: first-party
    - value: ~/.var/app/org.gnome.baobab/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Disk Usage Analyzer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Baobab+Disk+Usage+Analyzer). No exact current NVD CPE was returned for the reviewed Disk Usage Analyzer product search; similar names and dependencies are excluded. Exclude NVD a:baobab_project:baobab: it names a Yomguithereal JavaScript library, not the GNOME desktop utility. No exact GNOME Baobab CPE was established.

## Application brief

Disk Usage Analyzer, known by its executable name Baobab, enumerates directory trees and sizes on local disks, removable devices, and accessible remote or online-account locations. It renders a folder tree and ring or treemap visualization to help identify where storage is consumed. The exact org.gnome.baobab Flathub build compiles GNOME source version 50.0 with Meson into the native Vala/GTK executable /app/bin/baobab. A scan of a mounted share is Baobab reading filesystem metadata; it does not imply a Baobab-hosted cloud service. [Official product](https://apps.gnome.org/en/Baobab/) (First party); [exact Flathub listing](https://flathub.org/apps/org.gnome.baobab) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.gnome.baobab) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.gnome.baobab/blob/master/org.gnome.baobab.json) declares `baobab` as its launch command. The Linux process inventory includes `baobab`, with executable path `/app/bin/baobab`. The Flatpak per-app data and configuration root is `~/.var/app/org.gnome.baobab/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed Flatpak manifest does not grant --share=network, and its AppStream metadata declares offline-only internet requirements. It can access remote locations through GVfs mounts, online accounts, and associated D-Bus services, so network telemetry may arise from GVfs or the mounted backend rather than from baobab itself. Correlate /app/bin/baobab and the exact Flatpak ID with filesystem reads, GVfs access, and user-selected scan targets. No fixed publisher telemetry domain was established.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The GNOME Project** [on the package listing](https://flathub.org/apps/org.gnome.baobab) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The GNOME Project is an international open-source desktop community founded in 1997 by Miguel de Icaza and Federico Mena, then students at the National Autonomous University of Mexico. GNOME publishes Disk Usage Analyzer among its desktop utilities. The official GNOME app listing and exact Flathub record carry the green disk/usage icon; those visual marks are not binary-signature evidence. [History source](https://wiki.gnome.org/Engagement%282f%29AnnualReport%282f%29AnnualReport2012/Birthday.html) (First Party). [Flathub package and icon](https://flathub.org/apps/org.gnome.baobab) (Third party).

## Analyst notes

The 1997/Mexico history describes the GNOME project: its archived annual report says its founders were students at the National Autonomous University of Mexico. GNOME is now an international project, and GNOME Foundation incorporation should not be inferred from the project origin. Baobab is a separate GNOME application; the exact Linux Flatpak uses /app/bin/baobab. No publisher code-signing certificate was established for this package. NVD a:baobab_project:baobab references a Yomguithereal JavaScript library, not GNOME Disk Usage Analyzer, so its CPEs and CVE-2021-4307 are excluded. No six-month GNOME Baobab CVE or product-specific security story was verified. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review who can see filesystem names, sizes, mount points, and remote-share structures; those metadata can expose sensitive project or user information. The Flatpak grants host filesystem and other Flatpak app-data access, plus GVfs access. Require appropriate access control on remote mounts and document any cleanup or move-to-Trash workflow so users do not remove business files inadvertently. Evaluate the GNOME/Flatpak update cadence and whether the permissions are acceptable for managed endpoints.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:12:59Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Disk Usage Analyzer Flathub package and icon](https://flathub.org/apps/org.gnome.baobab) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.gnome.baobab/blob/master/org.gnome.baobab.json) (Third party)
- [Product-specific executable mapping](https://github.com/GNOME/baobab/blob/master/src/meson.build) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://apps.gnome.org/en/Baobab/) (First party)
- [Publisher or project history](https://wiki.gnome.org/Engagement%282f%29AnnualReport%282f%29AnnualReport2012/Birthday.html) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Baobab+Disk+Usage+Analyzer) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
