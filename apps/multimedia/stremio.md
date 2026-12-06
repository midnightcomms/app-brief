---
title: Stremio
slug: stremio
category: multimedia
summary: Media aggregation and streaming client with add-ons and local playback services.
vendor: Stremio
website: https://www.stremio.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:25:10Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://www.stremio.com/downloads
  source_party: first-party
- name: macOS
  scope: Official macOS desktop release; executable observation is scoped to version 5.1.26.
  source: https://www.stremio.com/downloads
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.stremio.Stremio
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Stremio
      role: Observed macOS 5.1.26 GUI image; context only for other versions
      source: https://github.com/stremio/stremio-bugs/issues/2715
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Stremio.app/Contents/MacOS/Stremio
      role: Observed shipped arm64 binary in macOS 5.1.26; context only
      source: https://github.com/stremio/stremio-bugs/issues/2715
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: stremio
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.stremio.Stremio/blob/master/com.stremio.Stremio.json
      source_party: third-party
    paths:
    - value: /app/libexec/stremio/stremio
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.stremio.Stremio/blob/master/com.stremio.Stremio.json
      source_party: third-party
    - value: ~/.var/app/com.stremio.Stremio/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Stremio

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Stremio). No exact current NVD CPE was returned for the reviewed Stremio product search; similar names and dependencies are excluded.

## Application brief

Stremio presents media catalogs through add-ons and plays streams through its Linux shell, WebKitGTK interface, libmpv integration, and packaged server component. The reviewed Flatpak installs a launcher script at /app/bin/stremio and its native shell at /app/libexec/stremio/stremio. [Official product](https://www.stremio.com/) (First party); [exact Flathub listing](https://flathub.org/apps/com.stremio.Stremio) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://www.stremio.com/downloads) (first-party).
- **macOS:** Official macOS desktop release; executable observation is scoped to version 5.1.26. [Source](https://www.stremio.com/downloads) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.stremio.Stremio) (third-party).

## Endpoint footprint

A [macOS 5.1.26 issue report](https://github.com/stremio/stremio-bugs/issues/2715) identifies the shipped ARM64 binary at `/Applications/Stremio.app/Contents/MacOS/Stremio`. The version-specific reporter observation is context only pending validation against the currently deployed Mac release. It differs in case and layout from the Linux Flatpak image. (Third party).

The reviewed [Flatpak manifest](https://github.com/flathub/com.stremio.Stremio/blob/master/com.stremio.Stremio.json) declares `stremio` as its launch command. The Linux process inventory includes `stremio`, with executable path `/app/libexec/stremio/stremio`. The Flatpak per-app data and configuration root is `~/.var/app/com.stremio.Stremio/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The Flatpak permits network access for catalog, add-on, and media streams. Add-ons and content providers can create many third-party destinations; a Stremio domain alone does not establish a specific stream or an approved content source.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Stremio** [on the package listing](https://flathub.org/apps/com.stremio.Stremio) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Stremio is the entity used for this brief's founding or project history. The sourced product year is 2012; country of origin is Bulgaria. [History source](https://en.wikipedia.org/wiki/Stremio) (Third party). The [Flathub package page](https://flathub.org/apps/com.stremio.Stremio) (Third party) displays the current application icon; confirm its version and branding against the installed package before using icon appearance as evidence.

## Analyst notes

The launch script and native shell have different file paths; the process hunt uses the native shell path and must be correlated with the Flatpak app ID. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Identify business justification and content licensing. Review permitted add-ons, third-party streaming destinations, account data, downloads, local server exposure, and owner-approved network policy.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T18:55:02Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Stremio Flathub package and icon](https://flathub.org/apps/com.stremio.Stremio) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.stremio.Stremio/blob/master/com.stremio.Stremio.json) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://www.stremio.com/downloads) (First party)
- [Publisher or project history](https://en.wikipedia.org/wiki/Stremio) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Stremio) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
