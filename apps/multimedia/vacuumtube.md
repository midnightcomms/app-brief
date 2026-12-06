---
title: VacuumTube
slug: vacuumtube
category: multimedia
summary: Unofficial Electron desktop wrapper for the YouTube Leanback television interface.
vendor: shy / VacuumTube project
website: https://github.com/shy1132/VacuumTube
updated: '2026-12-06'
updated_utc: '2026-12-06T21:25:10Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://github.com/shy1132/VacuumTube/blob/main/README.md
  source_party: first-party
- name: macOS
  scope: Project ships a macOS DMG; exact installed GUI executable is not independently established.
  source: https://github.com/shy1132/VacuumTube/releases
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/rocks.shy.VacuumTube
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: vacuumtube
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/rocks.shy.VacuumTube/blob/master/startvacuumtube
      source_party: third-party
    paths:
    - value: /app/bin/vacuumtube/vacuumtube
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/rocks.shy.VacuumTube/blob/master/startvacuumtube
      source_party: third-party
    - value: ~/.var/app/rocks.shy.VacuumTube/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# VacuumTube

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=VacuumTube). No exact current NVD CPE was returned for the reviewed VacuumTube product search; similar names and dependencies are excluded.

## Application brief

VacuumTube loads the official YouTube Leanback web interface inside an Electron desktop shell. It adds controller and touch navigation, ad blocking, SponsorBlock segment skipping, DeArrow titles/thumbnails, dislike estimates, custom CSS, and optional local-network DIAL discoverability. The reviewed rocks.shy.VacuumTube Flatpak builds an unpacked Electron release into /app/bin/vacuumtube and starts /app/bin/vacuumtube/vacuumtube through the startvacuumtube and zypak wrappers. This is a third-party wrapper and is not a Google application. [Official product](https://github.com/shy1132/VacuumTube) (First party); [exact Flathub listing](https://flathub.org/apps/rocks.shy.VacuumTube) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://github.com/shy1132/VacuumTube/blob/main/README.md) (first-party).
- **macOS:** Project ships a macOS DMG; exact installed GUI executable is not independently established. [Source](https://github.com/shy1132/VacuumTube/releases) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/rocks.shy.VacuumTube) (third-party).

## Endpoint footprint

The [project releases](https://github.com/shy1132/VacuumTube/releases) include an ARM64 macOS DMG, and its [README](https://github.com/shy1132/VacuumTube/blob/main/README.md) documents `~/Library/Application Support/VacuumTube/` as macOS user data. No installed GUI executable path was verified; the test-suite mock of a `/Applications/VacuumTube.app` path is not build-output evidence. (First party).

The reviewed [Flatpak manifest](https://github.com/flathub/rocks.shy.VacuumTube/blob/master/rocks.shy.VacuumTube.yml) declares `startvacuumtube` as its launch command. The Linux process inventory includes `vacuumtube`, with executable path `/app/bin/vacuumtube/vacuumtube`. The Flatpak per-app data and configuration root is `~/.var/app/rocks.shy.VacuumTube/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The Flatpak grants network access. Primary application traffic goes to youtube.com/tv and Google/YouTube media and sign-in infrastructure; exact CDN hosts vary. Optional features query SponsorBlock at sponsor.ajay.app, Return YouTube Dislike, and DeArrow community services. Optional DIAL discoverability allows devices on the local network to find the app. Auto-update and release checks may reach GitHub depending on package and settings; the README says current macOS builds are unsigned and do not auto-update. YouTube or Google traffic without the product-specific process/path is insufficient installation evidence.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **shy** [on the package listing](https://flathub.org/apps/rocks.shy.VacuumTube) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The public project identifies its developer as shy (GitHub shy1132). Its README and Flathub manifest describe the unofficial relationship to YouTube, and the Flatpak installs its own scalable SVG icon from assets/icon.svg. The source repository dates to March 2024. No incorporated company, headquarters or country of origin was verified. Google owns YouTube but is not the VacuumTube publisher or signer. [History source](https://api.github.com/repos/shy1132/VacuumTube) (Third Party). [Flathub package and icon](https://flathub.org/apps/rocks.shy.VacuumTube) (Third party).

## Analyst notes

Exact chart identity is rocks.shy.VacuumTube. The Flathub command startvacuumtube is a Bash wrapper, and that wrapper launches zypak-wrapper /app/bin/vacuumtube/vacuumtube. Detect the unique Electron image/path, not generic bash, zypak, Electron or Chromium children. Upstream lists Windows, macOS and Linux; this chart entry is the Linux Flatpak. Upstream documents config directories %APPDATA%\VacuumTube\, ~/Library/Application Support/VacuumTube/, ~/.config/VacuumTube/, and Flatpak ~/.var/app/rocks.shy.VacuumTube/config/VacuumTube/; these are analyst context because user-home roots and package variants vary. The source repository dates to 2024-03-24, which establishes project age, not incorporation. A country and Flatpak signer were not established. README explicitly says macOS builds are unsigned. NVD exact VacuumTube CPE and CVE-name queries returned zero on 2026-12-06; Electron/Chromium issues are not VacuumTube product CVEs. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review Google account authentication and session-cookie storage in the Electron profile, ad-block and third-party community-service data sharing, local-network DIAL exposure, bundled Chromium/Electron patch cadence, auto-update controls and release provenance, controller/device access, and custom CSS or command-line Chromium flag policy. The Flatpak grants network and all devices and can read udev metadata. The developer documents that macOS builds are not yet signed; assess distribution and update trust for each OS separately. Confirm company/legal counterparty because a single-project developer identity is shown, not an incorporated vendor.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:20:13Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [VacuumTube Flathub package and icon](https://flathub.org/apps/rocks.shy.VacuumTube) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/rocks.shy.VacuumTube/blob/master/rocks.shy.VacuumTube.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/rocks.shy.VacuumTube/blob/master/startvacuumtube) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/shy1132/VacuumTube/blob/main/README.md) (First party)
- [Publisher or project history](https://api.github.com/repos/shy1132/VacuumTube) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=VacuumTube) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
