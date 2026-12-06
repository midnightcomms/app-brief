---
title: chiaki-ng
slug: chiaki-ng
category: remote-access
summary: PlayStation 4 and 5 Remote Play client for local and internet game streaming.
vendor: Street Pea and chiaki-ng contributors
website: https://chiaki-ng.github.io/chiaki-ng/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:09Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://github.com/chiaki-ng/chiaki-ng/releases/tag/v1.10.1
  source_party: first-party
- name: macOS
  scope: Current release packages target Apple Silicon macOS 15 or later; no current Intel package.
  source: https://github.com/chiaki-ng/chiaki-ng/blob/main/docs/setup/installation.md
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/io.github.streetpea.Chiaki4deck
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: chiaki
      role: Reviewed Flathub launch process
      source: https://github.com/chiaki-ng/chiaki-ng/blob/main/gui/CMakeLists.txt
      source_party: first-party
    paths:
    - value: /app/bin/chiaki
      role: Reviewed Flathub launch executable image
      source: https://github.com/chiaki-ng/chiaki-ng/blob/main/gui/CMakeLists.txt
      source_party: first-party
    - value: ~/.var/app/io.github.streetpea.Chiaki4deck/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: chiaki
      role: chiaki-ng macOS desktop image guarded by its product-specific app-bundle path
      source: https://github.com/chiaki-ng/chiaki-ng/blob/main/docs/setup/installation.md
      source_party: first-party
      command_line_marker: /Applications/chiaki-ng.app/Contents/MacOS/chiaki
      require_marker: true
    paths:
    - value: /Applications/chiaki-ng.app/Contents/MacOS/chiaki
      role: Project-documented Mac executable used to start chiaki-ng with OpenGL; context for guarded process query
      source: https://github.com/chiaki-ng/chiaki-ng/blob/main/docs/setup/installation.md
      source_party: first-party
      detect: false
recent_research:
- title: Release v1.10.1
  url: https://github.com/chiaki-ng/chiaki-ng/releases/tag/v1.10.1
  published_utc: '2026-11-03'
  scope_note: First-party release notes state the console login PIN is no longer written to the
    session log. This is a privacy fix, not an assigned CVE; affected prior versions and log retention
    require endpoint review.
---

# chiaki-ng

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=chiaki-ng). No exact current NVD CPE was returned for the reviewed chiaki-ng product search; similar names and dependencies are excluded.

## Application brief

chiaki-ng is a Qt/C++ client derived from Chiaki for pairing with a PlayStation 4 or 5 and streaming video and audio while relaying keyboard, gamepad, haptics and microphone input. It can discover a console locally or connect through PlayStation Network remote services. The reviewed Flatpak builds the chiaki GUI target from the chiaki-ng source and installs the native image at /app/bin/chiaki; io.github.streetpea.Chiaki4deck is its exact package identity. Current macOS releases are for Apple Silicon on macOS 15 or later; the project says Intel macOS builds are no longer produced or tested. [Official product](https://chiaki-ng.github.io/chiaki-ng/) (First party); [exact Flathub listing](https://flathub.org/apps/io.github.streetpea.Chiaki4deck) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://github.com/chiaki-ng/chiaki-ng/releases/tag/v1.10.1) (first-party).
- **macOS:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://github.com/chiaki-ng/chiaki-ng/releases/tag/v1.10.1) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/io.github.streetpea.Chiaki4deck) (third-party).

## Endpoint footprint

The [chiaki-ng installation guide](https://github.com/chiaki-ng/chiaki-ng/blob/main/docs/setup/installation.md) identifies `/Applications/chiaki-ng.app/Contents/MacOS/chiaki` as the Mac executable (first-party; scope: Apple Silicon macOS 15 or later release packages; reviewed 2026-12-06T21:22:09Z). The process is `chiaki`, a name shared with older forks, so the Mac hunt requires the product-specific launch path in the command line. The project says current Intel macOS packages are no longer built. A moved app bundle may require analyst adjustment of the marker.

The reviewed [Flatpak manifest](https://github.com/flathub/io.github.streetpea.Chiaki4deck/blob/master/io.github.streetpea.Chiaki4deck.yaml) declares `chiaki` as its launch command. The Linux process inventory includes `chiaki`, with executable path `/app/bin/chiaki`. The Flatpak per-app data and configuration root is `~/.var/app/io.github.streetpea.Chiaki4deck/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Look for local console discovery and streaming traffic to the paired PS4 or PS5, and PlayStation Network authentication or internet connection traffic when remote access is enabled. Peer addresses and ports depend on the user’s console and network; no universal chiaki-ng destination domain was verified. Tie /app/bin/chiaki activity to console pairing records, PSN login events, stream sessions and the exact Flatpak ID.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Street Pea** [on the package listing](https://flathub.org/apps/io.github.streetpea.Chiaki4deck) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Street Pea maintains the chiaki-ng fork and credits the earlier Chiaki authors and other contributors. The public repository was created in August 2022; no incorporated vendor or founding country was established. The project site and Flathub listing provide iconography but are not cryptographic identity proof. chiaki-ng is an independent Remote Play client rather than a Sony-published application. [History source](https://api.github.com/repos/chiaki-ng/chiaki-ng) (Third Party). [Flathub package and icon](https://flathub.org/apps/io.github.streetpea.Chiaki4deck) (Third party).

## Analyst notes

The first-party GUI CMake target is chiaki and installs to bin, matching the reviewed Flatpak command. Project release notes say macOS packages are signed and notarized, but no certificate subject, serial or fingerprint was independently verified; this is not a Linux Flatpak signer claim. The GitHub repository date establishes the chiaki-ng fork activity, not the founding of original Chiaki or a company. NVD exact chiaki-ng product-name CPE and six-month CVE searches returned no matches. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Record who owns each console and PSN account, approved remote connection scope, credential and pairing-key storage, microphone and controller forwarding, media classification, patch cadence and device permissions. The Flatpak grants network, all devices, Bluetooth, audio, downloads and documents, Steam library access, and host OS read access. Release 1.10.1 stopped writing the login PIN to the session log; check old logs and require a fixed build for environments where that PIN matters.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:00:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Release v1.10.1](https://github.com/chiaki-ng/chiaki-ng/releases/tag/v1.10.1) (2026-11-03 UTC): First-party release notes state the console login PIN is no longer written to the session log. This is a privacy fix, not an assigned CVE; affected prior versions and log retention require endpoint review.

## Sources

- [chiaki-ng Flathub package and icon](https://flathub.org/apps/io.github.streetpea.Chiaki4deck) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/io.github.streetpea.Chiaki4deck/blob/master/io.github.streetpea.Chiaki4deck.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/chiaki-ng/chiaki-ng/blob/main/gui/CMakeLists.txt) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/chiaki-ng/chiaki-ng/releases/tag/v1.10.1) (First party)
- [Publisher or project history](https://api.github.com/repos/chiaki-ng/chiaki-ng) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=chiaki-ng) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
