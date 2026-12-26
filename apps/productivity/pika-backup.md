---
title: Pika Backup
slug: pika-backup
category: productivity
summary: Linux BorgBackup front end for encrypted local and remote personal backups.
vendor: Small Mammal Collective / GNOME
website: https://apps.gnome.org/PikaBackup/
chart_aliases:
- source_type: linux
  source_id: org.gnome.World.PikaBackup
  name: Pika Backup
  identity_source: https://flathub.org/apps/org.gnome.World.PikaBackup
  corroboration_source: https://github.com/pika-backup/pika-backup/blob/main/pika-backup/src/meson.build
  scope_note: Exact stable Flathub org.gnome.World.PikaBackup package. Distribution and other release channels need
    separate endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact org.gnome.World.PikaBackup Flathub desktop Flatpak; other packaging can use different executable
    paths.
  source: https://flathub.org/apps/org.gnome.World.PikaBackup
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: pika-backup
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/org.gnome.World.PikaBackup/blob/master/org.gnome.World.PikaBackup.yml
      source_party: third-party
    paths:
    - value: /app/bin/pika-backup
      role: GNOME project source mirror installs the Rust pika-backup binary to bindir
      source: https://github.com/pika-backup/pika-backup/blob/main/pika-backup/src/meson.build
      source_party: third-party
    - value: ~/.var/app/org.gnome.World.PikaBackup/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Pika Backup

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Pika+Backup). The reviewed NVD search returned no exact current CPE for Pika Backup scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/org.gnome.World.PikaBackup) and [exact package manifest](https://github.com/flathub/org.gnome.World.PikaBackup/blob/master/org.gnome.World.PikaBackup.yml) establish the Linux desktop product identity. Pika Backup uses BorgBackup to create deduplicated, encrypted backups of personal files to local disks or remote repositories. It supports schedules, archive browsing, and file recovery but does not provide complete system recovery. The exact ranked identity is `org.gnome.World.PikaBackup`, not the separate Borg command-line package.

## Operating system support

This card covers the **Linux** desktop Flatpak `org.gnome.World.PikaBackup`. The [package listing](https://flathub.org/apps/org.gnome.World.PikaBackup) and [manifest](https://github.com/flathub/org.gnome.World.PikaBackup/blob/master/org.gnome.World.PikaBackup.yml) establish that OS and channel. Other Linux distribution builds may differ. Native Windows and macOS endpoint indicators were not verified for this exact package and are not claimed here.

## Endpoint footprint

The current Flatpak manifest declares `org.gnome.World.PikaBackup` and command `pika-backup`, with a Meson build of the upstream application. The expected package image is `/app/bin/pika-backup`. The manifest also grants host filesystem, SSH agent, and network access and packages Borg-related dependencies. `borg` and a monitor process can appear during backup activity, but neither is an exact standalone indicator of the GUI. Confirm the Flatpak ref and running image. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/org.gnome.World.PikaBackup/`; that folder is context rather than an executable indicator.

## Network telemetry

A configured SSH or other remote Borg repository can receive encrypted backup data and metadata. The destination host is user-selected; no single Pika Backup domain identifies every installation. Correlate process lineage, destination, schedule, repository configuration, and volume.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/org.gnome.World.PikaBackup/blob/master/org.gnome.World.PikaBackup.yml) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

Flathub credits the Small Mammal Collective and shows verified package-ID ownership through a GNOME GitLab account. The Pika animal icon and backup screenshots appear on GNOME and Flathub pages. An incorporated publisher, founding year, and jurisdiction were not verified.

## Analyst notes

Use the exact Flatpak ID `org.gnome.World.PikaBackup` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** Broad host file access and remote backup capability can copy sensitive records to outside infrastructure. Encryption key custody and successful restore testing are central controls.

**Questions and evidence to request.** Record backup scope and exclusions, remote repository owner and location, encryption mode and key recovery, SSH key handling, access controls, retention, restore tests, patch owner, and incident response for a compromised repository.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://apps.gnome.org/PikaBackup/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.gnome.World.PikaBackup) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/org.gnome.World.PikaBackup/blob/master/org.gnome.World.PikaBackup.yml) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://gitlab.gnome.org/World/pika-backup) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/pika-backup/pika-backup/blob/main/pika-backup/src/meson.build) (Third party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
