---
title: Azahar
slug: azahar
category: gaming
summary: Open-source Nintendo 3DS emulator and homebrew development environment for desktop and Android platforms.
vendor: Azahar Emulator Developers
website: https://www.azahar-emu.org/
chart_aliases:
- source_type: linux
  source_id: org.azahar_emu.Azahar
  name: Azahar
  identity_source: https://flathub.org/apps/org.azahar_emu.Azahar
  corroboration_source: https://github.com/flathub/org.azahar_emu.Azahar/blob/master/org.azahar_emu.Azahar.json
  scope_note: Exact Flathub package builds the upstream CMake target named azahar and launches it through azahar-launcher; /app/bin/azahar is derived from the Flatpak install prefix, not an observed installed-file scan.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:07:18Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package org.azahar_emu.Azahar; process and launcher path are scoped to this Flatpak, not the separate AppImage.
  source: https://flathub.org/api/v2/appstream/org.azahar_emu.Azahar
  source_party: third-party
- name: Windows
  scope: First-party standalone desktop release, without reviewed Windows installed process/path indicators in this card.
  source: https://www.azahar-emu.org/pages/download/
  source_party: first-party
- name: macOS
  scope: First-party standalone desktop release, without reviewed Mac installed process/path indicators in this card.
  source: https://www.azahar-emu.org/pages/download/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: azahar
      role: Emulator image launched by the reviewed Flatpak's azahar-launcher script
      source: https://github.com/flathub/org.azahar_emu.Azahar/blob/master/azahar-launcher.sh
      source_party: third-party
    paths:
    - value: /app/bin/azahar
      role: Native emulator image installed by the CMake target built in the exact Flatpak manifest
      source: https://github.com/flathub/org.azahar_emu.Azahar/blob/master/org.azahar_emu.Azahar.json
      source_party: third-party
    - value: /app/bin/azahar-launcher
      role: Flatpak-specific launcher installed by the package manifest; launcher context, not the sustained emulator image
      source: https://github.com/flathub/org.azahar_emu.Azahar/blob/master/org.azahar_emu.Azahar.json
      source_party: third-party
      detect: false
    - value: ~/.var/app/org.azahar_emu.Azahar/
      role: Flatpak-specific user data and configuration root; context only
      source: https://raccu.com/releases/tools/niko-patcher/documentation/
      source_party: third-party
      detect: false
recent_research:
- title: Azahar AM install-file guest-to-host code execution
  url: https://github.com/azahar-emu/azahar/security/advisories/GHSA-h74v-5mw8-qg8r
  published_utc: '2026-10-08'
  scope_note: Project advisory says malicious 3DS homebrew or install streams could reach native host code through version 2126.1.2; 2126.2 patches it. The advisory has no assigned CVE and does not establish that the currently listed 2127.1 Flatpak is vulnerable.
---

# Azahar

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Azahar). Exact Azahar CPE search returned no entries on 2026-12-10. An October 2026 project GHSA without a CVE is tracked separately from the NVD CVE table; predecessor Citra and Lime3DS CPEs are not product substitutes.

## Application brief

[Azahar](https://www.azahar-emu.org/) emulates Nintendo 3DS hardware and software on PCs and mobile devices. It renders game graphics at higher resolution, maps modern input devices, manages save states and emulated NAND data, and provides a debugging platform for 3DS homebrew. The project merges work from Lime3DS and PabloMK7's Citra fork. The [exact Flathub listing](https://flathub.org/api/v2/appstream/org.azahar_emu.Azahar) identifies a Linux desktop bundle **org.azahar_emu.Azahar**, with the Azahar Emulator Developers as publisher and an Azahar project homepage. A running emulator does not establish that a particular ROM or homebrew file is authorized or safe.

## Operating system support

- **Linux:** The [project's download page](https://www.azahar-emu.org/pages/download/) offers both Flathub and AppImage. This brief's endpoint pair is scoped to the reviewed Flathub package. Its current [Flathub metadata](https://flathub.org/api/v2/appstream/org.azahar_emu.Azahar) lists release **2127.1** at review.
- **Windows and macOS:** The project offers standalone desktop builds. No exact installed executable/folder pair for either channel was verified in this review, so no Windows or Mac detection is generated.
- **Android:** The project offers Android builds, but Android packages and process names are outside this Windows/macOS/Linux chart identity. Libretro cores are separate launch modes and should not be inferred from the standalone desktop package.

## Endpoint footprint

The [Flatpak manifest](https://github.com/flathub/org.azahar_emu.Azahar/blob/master/org.azahar_emu.Azahar.json) declares `azahar-launcher` as its command and installs that script to `/app/bin/azahar-launcher`. The [launcher source](https://github.com/flathub/org.azahar_emu.Azahar/blob/master/azahar-launcher.sh) starts the `azahar` emulator image through `prlimit`; `/app/bin/azahar-launcher` is context for that same package, not the long-running executable path. A [third-party integration guide](https://raccu.com/releases/tools/niko-patcher/documentation/) identifies `~/.var/app/org.azahar_emu.Azahar/data/azahar-emu` as a user-data location. The Flatpak ID and installation revision should be checked with the process when investigating, since native AppImage and forked builds may also call their binary `azahar`. The data folder is context only and is not a process-path detection.


The upstream [CMake target](https://github.com/azahar-emu/azahar/blob/master/src/citra_meta/CMakeLists.txt) names the output `azahar` and installs it to the build prefix's `bin` directory. The exact Flathub manifest builds this target with the Flatpak `/app` prefix, yielding `/app/bin/azahar` as a package-specific native image path. This is a build-rule derivation, not a sampled installed file.

The project offers **macOS** Azahar, but this review did not establish its current bundle image path or signing identity. The Linux launcher is not a Mac endpoint selector.

## Network telemetry

The reviewed [manifest](https://github.com/flathub/org.azahar_emu.Azahar/blob/master/org.azahar_emu.Azahar.json) grants network access and enables Discord Rich Presence at build time; emulated 3DS software may also use network functions. Those facts do not establish a universal Azahar service destination. No domain-only presence indicator was verified. Attribute network traffic to the emulator process and inspect the loaded title and session context before treating it as first-party or malicious.

## Signing certificates

The Flathub listing and project repository identify **Azahar Emulator Developers** as publisher, but no Linux package-signing certificate leaf, fingerprint, or installed Windows/macOS signer was sampled. A Flathub publisher label is not an Authenticode or Apple code-signing subject. Verify the remote, Flatpak ref and revision, installed binary hashes, and other-channel signatures locally before creating signer searches.

## Company and iconography

Azahar is a community-developed open-source project rather than a verified incorporated vendor. A [March 2025 first stable release announcement](https://github.com/azahar-emu/azahar/discussions/759) establishes the Azahar release line in **2025**, but no single legal founding country was established. The [project site](https://www.azahar-emu.org/) and [Flathub metadata](https://flathub.org/api/v2/appstream/org.azahar_emu.Azahar) carry its flower-themed Azahar icon. The exact Flatpak ID and repository are needed to distinguish official builds from predecessor Citra/Lime3DS packages and third-party forks; icon similarity is insufficient.

## Analyst notes

Azahar accepts 3DS game and homebrew content. That content can drive emulator parser and emulated-service code, making provenance of loaded files relevant to triage. The [October 2026 advisory](https://github.com/azahar-emu/azahar/security/advisories/GHSA-h74v-5mw8-qg8r) describes uninitialized heap disclosure and an unchecked guest-controlled write leading to native host execution from crafted install content on affected versions. The [2126.2 release announcement](https://github.com/azahar-emu/azahar/discussions/2651) says it fixes the advisory; the reviewed current Flathub 2127.1 follows that version. Check the actual installed revision because Flatpak, AppImage, Windows, and Mac update cadence can differ.

## TPRM intake considerations

**Potential risk.** Emulator execution crosses a complex untrusted-content boundary, especially when users load third-party homebrew or install files. The reviewed Flatpak requests network, display, audio, GPU, and read access to host files. The October 2026 guest-to-host advisory shows that emulator content can become native host execution on vulnerable builds, so source trust and patch level materially affect risk.

**Questions and evidence to request.** Establish legitimate business use and content licensing, allowed ROM/homebrew sources, file provenance and malware screening, installation channel, version and update owner, Flatpak effective permissions and overrides, save/key data locations, telemetry and Discord Rich Presence policy, security contact, advisory response SLA, and rollback/removal procedure. Require at least version 2126.2 for the disclosed issue and validate the current package revision.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:54:35Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

[“Azahar AM install-file guest-to-host code execution”](https://github.com/azahar-emu/azahar/security/advisories/GHSA-h74v-5mw8-qg8r) (project advisory, 2026-10-08) reports that crafted 3DS homebrew or install streams could disclose host memory and execute native code in Azahar versions through 2126.1.2. The project [announced a fix in 2126.2](https://github.com/azahar-emu/azahar/discussions/2651). The advisory discusses tested official Windows and Linux binaries, not a measured exploitation campaign in this environment; treat installed version and loaded file history as investigation priorities.

## Sources

- [Azahar product, project identity and supported OS](https://www.azahar-emu.org/) (First party)
- [Azahar desktop and Android distribution channels](https://www.azahar-emu.org/pages/download/) (First party)
- [Exact Flathub desktop ID, release, and icon](https://flathub.org/api/v2/appstream/org.azahar_emu.Azahar) (Third party)
- [Flatpak manifest and launcher install path](https://github.com/flathub/org.azahar_emu.Azahar/blob/master/org.azahar_emu.Azahar.json) (Third party)
- [Flatpak launcher process command](https://github.com/flathub/org.azahar_emu.Azahar/blob/master/azahar-launcher.sh) (Third party)
- [Flatpak user-data path corroboration](https://raccu.com/releases/tools/niko-patcher/documentation/) (Third party)
- [Project security advisory](https://github.com/azahar-emu/azahar/security/advisories/GHSA-h74v-5mw8-qg8r) (First party)
- [Project 2126.2 security-fix announcement](https://github.com/azahar-emu/azahar/discussions/2651) (First party)
- [Project first stable release announcement](https://github.com/azahar-emu/azahar/discussions/759) (First party)
- [NVD CPE query](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Azahar) (Third party)
