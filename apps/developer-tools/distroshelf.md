---
title: DistroShelf
slug: distroshelf
category: developer-tools
summary: Graphical manager for Distrobox containers and their exported applications.
vendor: Lorenzo Miglietta (ranfdev)
website: https://github.com/ranfdev/DistroShelf
updated: '2026-12-06'
updated_utc: '2026-12-06T20:37:50Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.ranfdev.DistroShelf
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: distroshelf
      role: Reviewed Flathub launch process
      source: https://github.com/ranfdev/DistroShelf/blob/v1.5.2/src/meson.build
      source_party: first-party
    - source_party: first-party
      value: flatpak-spawn
      role: Generic Flatpak host-spawn helper invoked by DistroShelf for host commands; context
        only
      source: https://github.com/ranfdev/DistroShelf/blob/v1.5.2/src/backends/flatpak.rs
      detect: false
    - source_party: first-party
      value: distrobox
      role: Host-installed Distrobox CLI, not packaged by DistroShelf; context only
      source: https://github.com/ranfdev/DistroShelf/blob/v1.5.2/README.md
      detect: false
    - source_party: first-party
      value: podman
      role: Possible host container engine; use only after verifying local backend choice
      source: https://github.com/ranfdev/DistroShelf/blob/v1.5.2/src/backends/flatpak.rs
      detect: false
    paths:
    - value: /app/bin/distroshelf
      role: Reviewed Flathub launch executable image
      source: https://github.com/ranfdev/DistroShelf/blob/v1.5.2/src/meson.build
      source_party: first-party
      detect: true
    - value: ~/.var/app/com.ranfdev.DistroShelf/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# DistroShelf

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=DistroShelf). No exact current NVD CPE was returned for the reviewed DistroShelf product search; similar names and dependencies are excluded. Exact NVD CPE and product-name CVE queries returned zero; Distrobox and container-engine vulnerabilities belong to their own components, not this front-end package.

## Application brief

DistroShelf is a GTK/libadwaita and Rust desktop front end to Distrobox. It lists and creates containers, installs packages, launches terminal sessions, manages exported applications, updates, clones, and deletes containers. The reviewed com.ranfdev.DistroShelf Flatpak builds upstream v1.5.2 from source. Its Meson cargo target installs the native /app/bin/distroshelf image. The Flatpak allows network, IPC, graphics, and the org.freedesktop.Flatpak D-Bus interface. Its source maps management commands to flatpak-spawn --host, so Distrobox, Podman or a configured container engine runs on the host rather than being confined to the app sandbox. Only a Linux desktop package is established. [Official product](https://github.com/ranfdev/DistroShelf) (First party); [exact Flathub listing](https://flathub.org/apps/com.ranfdev.DistroShelf) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.ranfdev.DistroShelf) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.ranfdev.DistroShelf/blob/master/com.ranfdev.DistroShelf.json) declares `distroshelf` as its launch command. The Linux process inventory includes `distroshelf`, with executable path `/app/bin/distroshelf`. The Flatpak per-app data and configuration root is `~/.var/app/com.ranfdev.DistroShelf/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

DistroShelf has a Flatpak network grant, but no product-specific fixed service hostname was verified. Creating, updating, and using Distrobox containers can cause the host Distrobox/container engine to pull images from user-selected registries and to contact package mirrors and other destinations from the container. The [tagged Flatpak host backend](https://github.com/ranfdev/DistroShelf/blob/v1.5.2/src/backends/flatpak.rs) confirms the flatpak-spawn --host handoff. Those flows can be attributed to podman, docker, distrobox, or container workloads rather than /app/bin/distroshelf. Correlate /app/bin/distroshelf and the com.ranfdev.DistroShelf Flatpak ID with host container-engine process trees, chosen image registry, and user action; a registry domain by itself does not prove DistroShelf.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Lorenzo Miglietta** [on the package listing](https://flathub.org/apps/com.ranfdev.DistroShelf) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

DistroShelf is a GPL-3.0-or-later project by Lorenzo Miglietta, also known as ranfdev. [Flathub](https://flathub.org/apps/com.ranfdev.DistroShelf) displays Lorenzo as its developer, and he [self-reports Italy](https://ranfdev.com/about/) on his personal site. The repository opened in 2025. The interface and app icon use DistroShelf branding; the [project README](https://github.com/ranfdev/DistroShelf/blob/v1.5.2/README.md) credits distro icons from font-logos and snippets from BoxBuddy. These branding credits are not executable signer identities. No incorporated DistroShelf company was established. [History source](https://api.github.com/repos/ranfdev/DistroShelf) (Third Party). [Flathub package and icon](https://flathub.org/apps/com.ranfdev.DistroShelf) (Third party).

## Analyst notes

The exact Flathub manifest names command distroshelf and pins v1.5.2. Tagged src/meson.build installs cargo target distroshelf to the Meson bindir, /app/bin in this Flatpak. Tagged src/backends/flatpak.rs maps a host command to flatpak-spawn --host. The Flatpak app data root is ~/.var/app/com.ranfdev.DistroShelf/. NVD exact DistroShelf CPE and CVE keyword queries returned zero on 2026-12-06 UTC. The project repository was created 2025-02-15; that is a project start marker rather than legal company incorporation. The developer self-reports Italy; an incorporated publisher and incorporation country were not established. No code-signing certificate subject was verified for this Linux source-built Flatpak. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Treat the Flatpak permission to invoke flatpak-spawn --host as a host-execution boundary. Review who can create or delete containers, privileged/rootful Podman or Docker settings, host home and socket mounts, exported applications, terminal execution, image provenance, package repositories, container networking, and cleanup when a user leaves. Capture whether container workloads handle corporate data, secrets, or production credentials. The app is community-maintained; verify maintenance and security contact, pinned Flatpak revision, and the installed Distrobox/container-engine versions. No DistroShelf-specific CVE or six-month security advisory was verified.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:37:50Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [DistroShelf Flathub package and icon](https://flathub.org/apps/com.ranfdev.DistroShelf) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.ranfdev.DistroShelf/blob/master/com.ranfdev.DistroShelf.json) (Third party)
- [Product-specific executable mapping](https://github.com/ranfdev/DistroShelf/blob/v1.5.2/src/meson.build) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://flathub.org/apps/com.ranfdev.DistroShelf) (Third party)
- [Publisher or project history](https://api.github.com/repos/ranfdev/DistroShelf) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=DistroShelf) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
