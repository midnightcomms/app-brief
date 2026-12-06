---
title: PCSX2
slug: pcsx2
category: gaming
summary: PlayStation 2 emulator that runs user-supplied disc images and console firmware.
vendor: PCSX2 Team
website: https://pcsx2.net/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:29:48Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://pcsx2.net/docs/setup/running/
  source_party: first-party
- name: macOS
  scope: Official macOS build; native process observed in an upstream issue. The /Applications bundle is scoped to Homebrew Cask installs.
  source: https://pcsx2.net/docs/setup/running/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/net.pcsx2.PCSX2
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: "PCSX2"
      role: "Official macOS build; native process observed in an upstream issue. The /Applications bundle is scoped to Homebrew Cask installs."
      source: "https://github.com/PCSX2/pcsx2/issues/10987"
      source_party: "third-party"
      detect: true
    paths:
    - value: "/Applications/PCSX2.app"
      role: "Homebrew Cask installed bundle directory; other vendor downloads may retain versioned bundle names"
      source: "https://formulae.brew.sh/cask/pcsx2"
      source_party: "third-party"
      detect: false
  Linux:
    processes:
    - value: pcsx2-qt
      role: Reviewed Flathub launch process
      source: https://github.com/PCSX2/pcsx2/blob/master/.github/workflows/scripts/linux/flatpak/net.pcsx2.PCSX2.json
      source_party: first-party
    paths:
    - value: /app/bin/pcsx2-qt
      role: Reviewed Flathub launch executable image
      source: https://github.com/PCSX2/pcsx2/blob/master/.github/workflows/scripts/linux/flatpak/net.pcsx2.PCSX2.json
      source_party: first-party
    - value: ~/.var/app/net.pcsx2.PCSX2/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: '[BUG]: PCSX2 VIF guest-to-host Code Execution'
  url: https://github.com/PCSX2/pcsx2/issues/15164
  published_utc: '2026-11-06'
  scope_note: 'Researcher reported a guest-to-host execution chain from modified PS2 images on
    official Linux and Windows v2.9.93/v2.9.94. PCSX2 merged fix PR #15166 on 2026-11-10 for its
    2.10 milestone. No CVE was assigned in the reviewed NVD results; do not infer exact stable
    2.8.2 exposure from the tested versions.'
---

# PCSX2

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PCSX2). No exact current NVD CPE was returned for the reviewed PCSX2 product search; similar names and dependencies are excluded. NVD CPE keyword search for PCSX2 returned no exact product CPE. NVD keyword results include two older PCSX2 CVEs, both outside this six-month publication window.

## Application brief

PCSX2 emulates PlayStation 2 CPU, memory, graphics, audio, storage, and peripheral behavior so users can run games from disc images with their own PS2 BIOS. The current official Linux Flatpak source is built from PCSX2 upstream, not the archived flathub/net.pcsx2.PCSX2 repository. Its upstream manifest names pcsx2-qt, builds a native Qt executable, and copies the build bin directory into /app, yielding /app/bin/pcsx2-qt. Game images and save states are untrusted input to a complex emulator, not a security sandbox. [Official product](https://pcsx2.net/) (First party); [exact Flathub listing](https://flathub.org/apps/net.pcsx2.PCSX2) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://pcsx2.net/docs/setup/running/) (first-party).
- **macOS:** Official macOS build; native process observed in an upstream issue. The /Applications bundle is scoped to Homebrew Cask installs. [Source](https://pcsx2.net/docs/setup/running/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/net.pcsx2.PCSX2) (third-party).

## Endpoint footprint

**macOS inventory.** The upstream issue tracker contains a macOS crash report naming native process `PCSX2` and a versioned `.app` bundle. [Homebrew Cask](https://formulae.brew.sh/cask/pcsx2) maps its current versioned artifact to `/Applications/PCSX2.app`; this bundle path applies only to that installation route. The executable name is supported by the crash report, but a universal unversioned full executable path is not asserted.

The reviewed [Flatpak manifest](https://github.com/PCSX2/pcsx2/blob/master/.github/workflows/scripts/linux/flatpak/net.pcsx2.PCSX2.json) declares `pcsx2-qt` as its launch command. The Linux process inventory includes `pcsx2-qt`, with executable path `/app/bin/pcsx2-qt`. The Flatpak per-app data and configuration root is `~/.var/app/net.pcsx2.PCSX2/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

Additional sourced paths (context only; excluded from detections):

- **Linux context path:** `~/.var/app/net.pcsx2.PCSX2/config/PCSX2/bios` — Documented per-user PS2 BIOS directory for the Flatpak; the old packaging repository is archived. [Source](https://github.com/flathub/net.pcsx2.PCSX2) (First party).

## Network telemetry

The reviewed Flatpak grants network access. Optional update checks, cover downloads, RetroAchievements, and configured emulated Ethernet can produce different traffic. Game networking is driven by the game and emulator settings; it should not be interpreted as a fixed PCSX2 telemetry endpoint. Tie network events to /app/bin/pcsx2-qt, Flatpak ID, enabled features, and loaded game image.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **PCSX2 Team** [on the package listing](https://flathub.org/apps/net.pcsx2.PCSX2) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

PCSX2 is maintained by the PCSX2 Team as an international open-source emulator project. Its README dates the project to 2001; a single legal company and founding country were not verified. The official site and exact Flathub listing show the current blue PS2-inspired icon, which is package branding rather than signer evidence. PCSX2 is independent of Sony Interactive Entertainment. [History source](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/Docs/README.md) (First Party). [Flathub package and icon](https://flathub.org/apps/net.pcsx2.PCSX2) (Third party).

## Analyst notes

PCSX2 is a community project whose own README says development began in 2001; no incorporated publisher or single country of origin was established. The old Flathub packaging repository was archived in 2024; the current upstream Flatpak manifest is the correct source for this chart identity. The November 2026 guest-escape report tested official v2.9.93 and v2.9.94 Linux/Windows builds. The Flathub AppStream stable release currently lists v2.8.2, but the report did not establish whether that exact stable build is affected or fixed. NVD lists older PCSX2 CVEs from 2025, with none published in the last six months; the unassigned November report is research, not an invented CVE. No verified code-signing certificate was established for the Linux Flatpak. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Require legitimate PS2 BIOS and game-image provenance, limit untrusted ISO and save-file imports, and review emulator patch cadence and upstream build provenance. Document who can enable network emulation, achievements, cover downloads, or disc-image access. A November 2026 public issue demonstrated guest-to-host execution from modified game images in tested Linux and Windows nightly versions; upstream merged a fix to master for the 2.10 milestone. Confirm the installed package contains that fix before accepting untrusted images.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:05:38Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [[BUG]: PCSX2 VIF guest-to-host Code Execution](https://github.com/PCSX2/pcsx2/issues/15164) (2026-11-06 UTC): Researcher reported a guest-to-host execution chain from modified PS2 images on official Linux and Windows v2.9.93/v2.9.94. PCSX2 merged fix PR #15166 on 2026-11-10 for its 2.10 milestone. No CVE was assigned in the reviewed NVD results; do not infer exact stable 2.8.2 exposure from the tested versions.

## Sources

- [macOS process and crash path](https://github.com/PCSX2/pcsx2/issues/10987) (Third party)
- [Homebrew Cask macOS bundle mapping](https://formulae.brew.sh/cask/pcsx2) (Third party)
- [PCSX2 Flathub package and icon](https://flathub.org/apps/net.pcsx2.PCSX2) (Third party)
- [Flatpak build manifest and launch command](https://github.com/PCSX2/pcsx2/blob/master/.github/workflows/scripts/linux/flatpak/net.pcsx2.PCSX2.json) (Third party)
- [Product-specific executable mapping](https://github.com/PCSX2/pcsx2/blob/master/.github/workflows/scripts/linux/flatpak/net.pcsx2.PCSX2.json) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://pcsx2.net/docs/setup/running/) (First party)
- [Publisher or project history](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/Docs/README.md) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PCSX2) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
