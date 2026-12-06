---
title: HandBrake
slug: handbrake
category: multimedia
summary: Local video transcoder with codec presets, queueing, and container conversion.
vendor: HandBrake Team
website: https://handbrake.fr/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:19:34Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://handbrake.fr/docs/en/latest/get-handbrake/download-and-install.html
  source_party: first-party
- name: macOS
  scope: Official macOS GUI release; historical 1.7 executable is context only.
  source: https://handbrake.fr/docs/en/latest/get-handbrake/download-and-install.html
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/fr.handbrake.ghb
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: HandBrake
      role: Observed HandBrake 1.7 macOS GUI image; context only pending current image verification
      source: https://github.com/HandBrake/HandBrake/issues/5546
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/HandBrake.app/Contents/MacOS/HandBrake
      role: Observed HandBrake 1.7 macOS GUI image; context only pending current image verification
      source: https://github.com/HandBrake/HandBrake/issues/5546
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: ghb
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/fr.handbrake.ghb/blob/master/fr.handbrake.ghb.json
      source_party: third-party
    paths:
    - value: /app/bin/ghb
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/fr.handbrake.ghb/blob/master/fr.handbrake.ghb.json
      source_party: third-party
    - value: ~/.var/app/fr.handbrake.ghb/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# HandBrake

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HandBrake). No exact current NVD CPE was returned for the reviewed HandBrake product search; similar names and dependencies are excluded.

## Application brief

HandBrake reads local video sources, decodes media, applies filters, and re-encodes using bundled codecs into selected containers and presets. The Linux GUI executable is ghb. The volunteer project states normal transcoding is local and does not transmit media or usage telemetry. [Official product](https://handbrake.fr/) (First party); [exact Flathub listing](https://flathub.org/apps/fr.handbrake.ghb) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://handbrake.fr/docs/en/latest/get-handbrake/download-and-install.html) (first-party).
- **macOS:** Official macOS GUI release; historical 1.7 executable is context only. [Source](https://github.com/HandBrake/HandBrake/issues/5546) (Third party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/fr.handbrake.ghb) (third-party).

## Endpoint footprint

A [HandBrake 1.7 crash report](https://github.com/HandBrake/HandBrake/issues/5546) records the GUI process `HandBrake` inside `HandBrake.app/Contents/MacOS/HandBrake`; that user had installed the bundle on the Desktop. The [current 1.11.2 Homebrew cask](https://formulae.brew.sh/cask/handbrake-app) places `HandBrake.app` in `/Applications`, but does not establish the current inner executable. `/Applications/HandBrake.app/Contents/MacOS/HandBrake` is therefore context only. `HandBrakeCLI` is a separate command-line build, and the current vendor guide also documents macOS encoding process isolation without naming the child image. [Vendor build guide](https://handbrake.fr/docs/en/1.11.0/developer/build-mac.html) (First party); [process isolation](https://handbrake.fr/docs/en/1.11.0/technical/process-isolation.html) (First party).

The reviewed [Flatpak manifest](https://github.com/flathub/fr.handbrake.ghb/blob/master/fr.handbrake.ghb.json) declares `ghb` as its launch command. The Linux process inventory includes `ghb`, with executable path `/app/bin/ghb`. The Flatpak per-app data and configuration root is `~/.var/app/fr.handbrake.ghb/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

HandBrake documents an optional update check to handbrake.fr/appcast.x86_64.xml in supported builds; the reviewed Flatpak package and its update channel can differ. No network indicator was enabled for the Flatpak presence hunt.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **HandBrake Team** [on the package listing](https://flathub.org/apps/fr.handbrake.ghb) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

HandBrake Team is the entity used for this brief's founding or project history. The sourced project year is 2003; country of origin is Not established. [History source](https://handbrake.fr/docs/en/1.4.0/about/history.html) (First party). The [Flathub package page](https://flathub.org/apps/fr.handbrake.ghb) (Third party) displays the current application icon; confirm its version and branding against the installed package before using icon appearance as evidence.

## Analyst notes

HandBrake is volunteer-maintained without a central company; its own project information says contributors across the EU, US, and UK do not establish one country of origin. The Linux executable inventory is detection eligible. The macOS image observation is context only until the current release image is verified. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Validate the source of downloaded builds, media licensing, imported file provenance, codec and extension patching, and whether sensitive media can leave approved storage. Confirm local build settings and update ownership.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T18:55:02Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [HandBrake Flathub package and icon](https://flathub.org/apps/fr.handbrake.ghb) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/fr.handbrake.ghb/blob/master/fr.handbrake.ghb.json) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://handbrake.fr/docs/en/latest/get-handbrake/download-and-install.html) (First party)
- [Publisher or project history](https://handbrake.fr/docs/en/1.4.0/about/history.html) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HandBrake) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
