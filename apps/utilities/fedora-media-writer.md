---
title: Fedora Media Writer
slug: fedora-media-writer
category: utilities
summary: Fedora live-USB creator that downloads images, writes them to removable media, and verifies
  the result.
vendor: Fedora Project
website: https://github.com/FedoraQt/MediaWriter
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:43Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://github.com/FedoraQt/MediaWriter
  source_party: first-party
- name: macOS
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://github.com/FedoraQt/MediaWriter
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.fedoraproject.MediaWriter
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Fedora Media Writer
      role: Main macOS image in the project's standalone bundle build script
      source: https://github.com/FedoraQt/MediaWriter/blob/main/dist/mac/build.sh
      source_party: first-party
    - value: helper
      role: Bundled helper also signed by the project; generic name, context only
      source: https://github.com/FedoraQt/MediaWriter/blob/main/dist/mac/build.sh
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/Fedora Media Writer.app/Contents/MacOS/Fedora Media Writer
      role: Installed macOS executable observed for version 4.1.5; verify current installation location
      source: https://github.com/FedoraQt/MediaWriter/issues/258
      source_party: third-party
    - value: /Applications/Fedora Media Writer.app/Contents/MacOS/helper
      role: Helper image in the project bundle build script; install location and generic name are context only
      source: https://github.com/FedoraQt/MediaWriter/blob/main/dist/mac/build.sh
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: mediawriter
      role: Reviewed Flathub launch process
      source: https://github.com/FedoraQt/MediaWriter
      source_party: first-party
    - source_party: first-party
      value: helper
      role: Media Writer privileged helper; confirm parent and path
      source: https://github.com/FedoraQt/MediaWriter
      detect: false
    paths:
    - value: /app/bin/mediawriter
      role: Reviewed Flathub launch executable image
      source: https://github.com/FedoraQt/MediaWriter
      source_party: first-party
    - source_party: first-party
      value: /app/libexec/mediawriter/helper
      role: Project-documented helper under Flatpak prefix; context only pending endpoint validation
      source: https://github.com/FedoraQt/MediaWriter
      detect: false
    - value: ~/.var/app/org.fedoraproject.MediaWriter/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Fedora Media Writer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Fedora+Media+Writer). No exact current NVD CPE was returned for the reviewed Fedora Media Writer product search; similar names and dependencies are excluded.

## Application brief

Fedora Media Writer downloads a selected Fedora ISO or uses a local image, writes it to a removable device at the block level, reads it back for verification, and can restore the device partition layout. The reviewed Linux Flatpak launches the native mediawriter image; the project also documents a privileged helper installed under libexec. A process hit alone does not show a disk write. Correlate with UDisks2, removable-device events, image downloads, and block-device writes. [Official product](https://github.com/FedoraQt/MediaWriter) (First party); [exact Flathub listing](https://flathub.org/apps/org.fedoraproject.MediaWriter) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://github.com/FedoraQt/MediaWriter) (first-party).
- **macOS:** Official desktop availability; the project’s macOS build names the main image and helper below. [Source](https://github.com/FedoraQt/MediaWriter) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.fedoraproject.MediaWriter) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.fedoraproject.MediaWriter/blob/master/org.fedoraproject.MediaWriter.json) declares `mediawriter` as its launch command. The Linux process inventory includes `mediawriter`, with executable path `/app/bin/mediawriter`. The Flatpak per-app data and configuration root is `~/.var/app/org.fedoraproject.MediaWriter/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

The project’s [macOS build script](https://github.com/FedoraQt/MediaWriter/blob/main/dist/mac/build.sh) (First party) packages and signs `Fedora Media Writer` and a generic `helper` inside `Fedora Media Writer.app`. A [version 4.1.5 macOS crash report](https://github.com/FedoraQt/MediaWriter/issues/258) (Third party) confirms the installed main image at `/Applications/Fedora Media Writer.app/Contents/MacOS/Fedora Media Writer`. Treat `helper` as context only and verify the installed bundle version, path, and signature before acting on a hunt result.

## Network telemetry

The application can fetch Fedora release metadata and image files, and the reviewed Flatpak enables network access. Destinations and CDN IPs vary by Fedora edition and download route; a Fedora domain hit does not prove that Media Writer ran. Pair process evidence with a selected ISO, download hash, and subsequent USB write.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Jan Grulich** [on the package listing](https://flathub.org/apps/org.fedoraproject.MediaWriter) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The Fedora Project was formed in 2003 by Red Hat and a global volunteer community. Its US origin here refers to the initiating Red Hat project, not the nationality of current contributors. The reviewed Flatpak lists Jan Grulich as developer. Fedora branding and the app icon on Flathub are visual metadata, not signer proof. [History source](https://www.redhat.com/en/open-source/articles/fedora-project-open-source-evolved) (First Party). [Flathub package and icon](https://flathub.org/apps/org.fedoraproject.MediaWriter) (Third party).

## Analyst notes

The Flathub manifest declares mediawriter as the command, and the project build guide places the main image at $PREFIX/bin/mediawriter and the helper at $PREFIX/libexec/mediawriter/helper. With the Flatpak prefix this maps to /app/bin/mediawriter and /app/libexec/mediawriter/helper. The project README documents FedoraMediaWriter.log under the user Documents folder; treat this log location as context, not a process-path detector. The Fedora download page says its macOS DMG is unsigned; do not infer a macOS signing identity from the Linux package. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Approve which staff may image removable media and which Fedora builds or local ISOs are allowed. Review removable-storage policy, image checksum verification, local administrator or UDisks2 authorization, sensitive data on the target drive, and recovery from accidental device selection.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:54:41Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Fedora Media Writer Flathub package and icon](https://flathub.org/apps/org.fedoraproject.MediaWriter) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.fedoraproject.MediaWriter/blob/master/org.fedoraproject.MediaWriter.json) (Third party)
- [Product-specific executable mapping](https://github.com/FedoraQt/MediaWriter) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/FedoraQt/MediaWriter) (First party)
- [Publisher or project history](https://www.redhat.com/en/open-source/articles/fedora-project-open-source-evolved) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Fedora+Media+Writer) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
