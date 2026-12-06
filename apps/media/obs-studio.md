---
title: OBS Studio
slug: obs-studio
category: media
summary: Desktop recording and live-streaming studio with scene composition, encoders,
  and plugin support.
vendor: OBS Project
website: https://obsproject.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:19:34Z'
supported_os:
- name: Windows
  scope: Native OBS Studio desktop release; no Windows process is asserted in this
    Flatpak profile.
  source: https://obsproject.com/download
  source_party: first-party
- name: macOS
  scope: OBS Studio 32.2.1 macOS GUI image reviewed; older builds used a differently cased executable.
  source: https://obsproject.com/download
  source_party: first-party
- name: Linux
  scope: Flathub desktop package with the reviewed process and path.
  source: https://flathub.org/apps/com.obsproject.Studio
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: OBS
      role: Observed OBS Studio 32.2.1 macOS GUI image
      source: https://github.com/obsproject/obs-studio/issues/13716
      source_party: third-party
    paths:
    - value: /Applications/OBS.app/Contents/MacOS/OBS
      role: Observed OBS Studio 32.2.1 macOS GUI image
      source: https://github.com/obsproject/obs-studio/issues/13716
      source_party: third-party
  Linux:
    processes:
    - value: obs
      role: Main Linux Flatpak process
      source: https://github.com/obsproject/obs-studio/issues/13642
      source_party: third-party
    paths:
    - value: /app/bin/obs
      role: Main Linux Flatpak executable image
      source: https://github.com/obsproject/obs-studio/issues/13642
      source_party: third-party
recent_research: []
---

# OBS Studio

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=obs+studio). An exact current NVD CPE for the OBS Studio Linux Flatpak build was not established in this review; do not match unrelated products or bundled components.

## Application brief

OBS Studio captures displays, windows, cameras, microphones, and media sources into scenes. It records locally or sends encoded output to a configured streaming service. Plugins, scripts, browser sources, and virtual camera features extend the base application and change its effective attack surface. [Official product](https://obsproject.com/) (First party); [Flathub package](https://flathub.org/apps/com.obsproject.Studio) (Third party).

## Operating system support

- **Windows:** Native OBS Studio desktop release; no Windows process is asserted in this Flatpak profile. [Vendor source](https://obsproject.com/download) (first-party).
- **macOS:** OBS Studio 32.2.1 macOS GUI image reviewed; older builds used a differently cased executable. [Source](https://github.com/obsproject/obs-studio/issues/13716) (Third party).
- **Linux:** Flathub desktop package with the reviewed process and path. [Store source](https://flathub.org/apps/com.obsproject.Studio) (third-party).

## Endpoint footprint

A [32.2.1 issue report](https://github.com/obsproject/obs-studio/issues/13716) shows the macOS GUI image at `/Applications/OBS.app/Contents/MacOS/OBS`. An [older upstream issue](https://github.com/obsproject/obs-studio/issues/2549) showed lowercase `obs` in the same bundle; that historical image is context only and should not be substituted for current OBS. Browser-source and plugin code can introduce additional processes, so match the main image with bundle identity.

A 2026 crash report in the OBS project issue tracker includes `Executable: /app/bin/obs` and a systemd control group containing `app-flatpak-com.obsproject.Studio`. Those two observations tie the otherwise generic `obs` process to this Linux package. Inspect plugins, browser-source content, and capture inputs separately from the core executable. The reviewed Linux process is `obs` and its executable path is `/app/bin/obs`. [Endpoint evidence](https://github.com/obsproject/obs-studio/issues/13642) (Third party). This Linux Flatpak evidence does not establish a Windows executable.

## Network telemetry

A local recording can run without an upload, while live streaming sends sustained outbound media to user-configured endpoints. Browser sources and plugins may contact their own hosts. No fixed OBS-owned domain is suitable as a presence detector; examine remote address, protocol, initiating process, and stream configuration for a specific host.

## Signing certificates

No product-specific code-signing certificate subject, serial, or fingerprint was established for this Linux Flatpak image. Verify the configured Flathub remote, installed app ID, build revision, and package provenance locally. Publisher display name is **OBS Project** from the [store listing](https://flathub.org/apps/com.obsproject.Studio) (Third party); it is not a cryptographic signer assertion.

## Company and iconography

The official OBS Project website distributes the product across the three desktop operating systems. OBS is a community software project; a single incorporated vendor, founding country, and certificate subject for this Linux package were not established. The project branding and icon should be checked against the current official site and Flathub listing.

## Analyst notes

Presence indicates screen, camera, or audio capture capability, not that recording or streaming occurred. Verify capture permission, output directory, plugin inventory, and whether an active stream destination is configured. Detection inputs now include the separately sourced Linux and macOS GUI images. They are presence leads and require endpoint context.

## TPRM intake considerations

**Potential risk.** The product can record sensitive meetings, screens, and audio and can stream them externally. Ask for approved capture use, storage and retention controls, microphone/camera permissions, configured streaming accounts, plugin approval, and incident evidence preservation.

**Intake evidence to request.** Confirm the business owner, approved use, installation source and version, data classification, license, update owner, security contact, incident reporting route, and offboarding procedure. Record local Flatpak permissions and user overrides for the deployed build.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [OBS Studio official site](https://obsproject.com/) (First party)
- [Flathub product listing and icon](https://flathub.org/apps/com.obsproject.Studio) (Third party)
- [Product and executable evidence](https://github.com/obsproject/obs-studio/issues/13642) (Third party)
- [NVD CPE keyword search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=obs+studio) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
