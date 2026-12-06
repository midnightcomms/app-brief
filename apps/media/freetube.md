---
title: FreeTube
slug: freetube
category: media
summary: Desktop YouTube client with local subscriptions and video playback.
vendor: FreeTube Team
website: https://freetubeapp.io/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:19:34Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://freetubeapp.io/
  source_party: first-party
- name: macOS
  scope: FreeTube 0.25.3 macOS GUI image observed in an independent package test.
  source: https://freetubeapp.io/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/io.freetubeapp.FreeTube
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: FreeTube
      role: Observed FreeTube 0.25.3 macOS GUI image from an independent package test
      source: https://github.com/kernelzeroday/homebrew-freetube
      source_party: third-party
    paths:
    - value: /Applications/FreeTube.app/Contents/MacOS/FreeTube
      role: Observed FreeTube 0.25.3 macOS GUI image from an independent package test
      source: https://github.com/kernelzeroday/homebrew-freetube
      source_party: third-party
  Linux:
    processes:
    - value: freetube
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/io.freetubeapp.FreeTube/blob/master/run.sh
      source_party: third-party
    paths:
    - value: /app/freetube/freetube
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/io.freetubeapp.FreeTube/blob/master/run.sh
      source_party: third-party
    - value: ~/.var/app/io.freetubeapp.FreeTube/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# FreeTube

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FreeTube). No exact current NVD CPE was returned for the reviewed FreeTube product search; similar names and dependencies are excluded.

## Application brief

FreeTube retrieves video metadata and playback streams while keeping subscriptions and history in local app data. The reviewed Flatpak unpacks an Electron distribution and its run.sh wrapper execs zypak-wrapper with /app/freetube/freetube. Privacy mode and chosen extraction API affect network behavior. [Official product](https://freetubeapp.io/) (First party); [exact Flathub listing](https://flathub.org/apps/io.freetubeapp.FreeTube) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://freetubeapp.io/) (first-party).
- **macOS:** FreeTube 0.25.3 macOS GUI image observed in an independent package test. [Source](https://github.com/kernelzeroday/homebrew-freetube) (Third party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/io.freetubeapp.FreeTube) (third-party).

## Endpoint footprint

An [independent test of the upstream 0.25.3 macOS release](https://github.com/kernelzeroday/homebrew-freetube) records the running `FreeTube` image at `/Applications/FreeTube.app/Contents/MacOS/FreeTube`. The [Homebrew listing](https://formulae.brew.sh/cask/freetube) corroborates the bundle and version, but currently marks the cask disabled. This image is an endpoint lead only; verify the downloaded release, signer or hash, and user installation method before attribution. The independent page also describes a quarantine bypass, which is not an AppBrief installation recommendation.

The reviewed [Flatpak manifest](https://github.com/flathub/io.freetubeapp.FreeTube/blob/master/io.freetubeapp.FreeTube.yml) declares `run.sh` as its launch command. The Linux process inventory includes `freetube`, with executable path `/app/freetube/freetube`. The Flatpak per-app data and configuration root is `~/.var/app/io.freetubeapp.FreeTube/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Connections may go to YouTube or configured alternative instances and CDN hosts; destinations can change with selected backend and video. Attribute traffic to /app/freetube/freetube and inspect local preferences before treating a domain as product infrastructure.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **FreeTube Team** [on the package listing](https://flathub.org/apps/io.freetubeapp.FreeTube) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

FreeTube is a community open-source project whose public repository dates to February 2018. No incorporated publisher or country of origin was established. The official site and Flathub listing show its current play-button branding. [History source](https://api.github.com/repos/FreeTubeApp/FreeTube) (Third Party). [Flathub package and icon](https://flathub.org/apps/io.freetubeapp.FreeTube) (Third party).

## Analyst notes

The reviewed script is a wrapper; the generated Linux process and path detections target the packaged Electron image /app/freetube/freetube. The reviewed Linux and macOS executable inventories provide presence leads; confirm package provenance, version, and local context before attribution. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review video and subscription data, local history storage, selected API backend, network egress, update method, Electron version, and whether users can open untrusted links or external media.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:30:42Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [FreeTube Flathub package and icon](https://flathub.org/apps/io.freetubeapp.FreeTube) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/io.freetubeapp.FreeTube/blob/master/io.freetubeapp.FreeTube.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/io.freetubeapp.FreeTube/blob/master/run.sh) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://freetubeapp.io/) (First party)
- [Publisher or project history](https://api.github.com/repos/FreeTubeApp/FreeTube) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FreeTube) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
