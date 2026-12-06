---
title: Warehouse
slug: warehouse
category: utilities
summary: Flatpak administration GUI for apps, remotes, versions and per-app user data.
vendor: Heliguy and flattool contributors
website: https://github.com/flattool/warehouse
updated: '2026-12-06'
updated_utc: '2026-12-06T20:05:38Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/io.github.flattool.Warehouse
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: warehouse
      role: Reviewed Flathub launch process
      source: https://github.com/flattool/warehouse/blob/main/src/meson.build
      source_party: first-party
      command_line_marker: /app/bin/warehouse
    paths:
    - value: /app/bin/warehouse
      role: Reviewed Flathub launch executable image
      source: https://github.com/flattool/warehouse/blob/main/src/meson.build
      source_party: first-party
    - value: ~/.var/app/io.github.flattool.Warehouse/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Warehouse

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=flattool+Warehouse). No exact current NVD CPE was returned for the reviewed Warehouse product search; similar names and dependencies are excluded.

## Application brief

Warehouse is a GTK/Python front end to Flatpak administration. It lists installed apps and package details, changes versions, manages remotes, installs and uninstalls packages, snapshots app data, and deletes per-app user data. The reviewed io.github.flattool.Warehouse Flatpak builds the flattool/warehouse repository with Meson. Its first-party src/meson.build configures warehouse.py into /app/bin/warehouse as a Python script, so an EDR may show the interpreter image while the command line records the launcher. The package has access to org.freedesktop.Flatpak D-Bus, read-only system and user Flatpak installations, host-etc, and ~/.var/app/ data. [Official product](https://github.com/flattool/warehouse) (First party); [exact Flathub listing](https://flathub.org/apps/io.github.flattool.Warehouse) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/io.github.flattool.Warehouse) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/io.github.flattool.Warehouse/blob/master/io.github.flattool.Warehouse.json) declares `warehouse` as its launch command. The Linux process inventory includes `warehouse`, with executable path `/app/bin/warehouse`. The Flatpak per-app data and configuration root is `~/.var/app/io.github.flattool.Warehouse/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed manifest does not grant direct --share=network to the Warehouse sandbox. Installing, updating or changing Flatpak remotes can cause network activity in Flatpak services or helper processes; a remote-domain event alone should not be attributed to the Warehouse process. Correlate the /app/bin/warehouse launcher and exact Flatpak ID with Flatpak D-Bus calls, remote changes, package transactions and filesystem effects.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Heliguy** [on the package listing](https://flathub.org/apps/io.github.flattool.Warehouse) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The flattool/warehouse public project repository was created in August 2023 and is maintained by Heliguy and contributors. Flathub identifies Heliguy as the developer; the GitHub owner profile names Michael Atherton, but no incorporated publisher or founding country was established. The Flathub and project icon are branding, not a cryptographic signing assertion. [History source](https://api.github.com/repos/flattool/warehouse) (Third Party). [Flathub package and icon](https://flathub.org/apps/io.github.flattool.Warehouse) (Third party).

## Analyst notes

The first-party Meson file installs the configured Python launcher to the bindir; this is not a native ELF image. The manifest command is warehouse, and /app/bin/warehouse is the reviewed Flatpak path. Add a command-line marker to process hunts because Python may be recorded as the image. No product-specific signing certificate, exact CPE, or six-month CVE was verified. The creator/publisher country was not established. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Treat Warehouse as an administrative tool. Review who can uninstall or roll back approved apps, delete app data, add or remove remotes, alter software provenance, and access other Flatpak user profiles. Require change logging for remotes and package versions, backups before data deletion, and approval for broad ~/.var/app/ access and org.freedesktop.Flatpak D-Bus control. A user-installed Flatpak may be able to change user-scoped apps even without host root privileges.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:05:38Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Warehouse Flathub package and icon](https://flathub.org/apps/io.github.flattool.Warehouse) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/io.github.flattool.Warehouse/blob/master/io.github.flattool.Warehouse.json) (Third party)
- [Product-specific executable mapping](https://github.com/flattool/warehouse/blob/main/src/meson.build) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://flathub.org/apps/io.github.flattool.Warehouse) (Third party)
- [Publisher or project history](https://api.github.com/repos/flattool/warehouse) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=flattool+Warehouse) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
