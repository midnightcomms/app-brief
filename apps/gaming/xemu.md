---
title: xemu
slug: xemu
category: gaming
summary: Original Xbox emulator with game-image loading and optional network features.
vendor: xemu project
website: https://xemu.app/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:29:48Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://xemu.app/docs/
  source_party: first-party
- name: macOS
  scope: Official macOS app; native executable is observed in an upstream build issue.
  source: https://xemu.app/docs/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/app.xemu.xemu
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: "xemu"
      role: "Official macOS app; native executable is observed in an upstream build issue."
      source: "https://github.com/xemu-project/xemu/issues/2186"
      source_party: "third-party"
      detect: true
    paths:
    - value: "/Applications/xemu.app"
      role: "Homebrew Cask installed app bundle; other ZIP installs may be located elsewhere"
      source: "https://formulae.brew.sh/cask/xemu"
      source_party: "third-party"
      detect: false
  Linux:
    processes:
    - value: xemu
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/app.xemu.xemu/blob/master/app.xemu.xemu.yml
      source_party: third-party
    paths:
    - value: /app/bin/xemu
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/app.xemu.xemu/blob/master/app.xemu.xemu.yml
      source_party: third-party
    - value: ~/.var/app/app.xemu.xemu/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# xemu

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=xemu). No exact current NVD CPE was returned for the reviewed xemu product search; similar names and dependencies are excluded.

## Application brief

xemu emulates original Xbox hardware and loads BIOS, EEPROM, hard-disk, and game-disc images supplied by the user. The reviewed Flatpak builds a native xemu executable. It writes emulator data under the app sandbox and can use virtual networking features depending on configuration. [Official product](https://xemu.app/) (First party); [exact Flathub listing](https://flathub.org/apps/app.xemu.xemu) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://xemu.app/docs/) (first-party).
- **macOS:** Official macOS app; native executable is observed in an upstream build issue. [Source](https://xemu.app/docs/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/app.xemu.xemu) (third-party).

## Endpoint footprint

**macOS inventory.** An [upstream issue](https://github.com/xemu-project/xemu/issues/2186) records `xemu.app/Contents/MacOS/xemu` as the native Mac executable in a local build. [Homebrew Cask](https://formulae.brew.sh/cask/xemu) installs its current release as `/Applications/xemu.app`. The bundle path is Cask specific and context only; the native `xemu` image is a process indicator.

The reviewed [Flatpak manifest](https://github.com/flathub/app.xemu.xemu/blob/master/app.xemu.xemu.yml) declares `xemu` as its launch command. The Linux process inventory includes `xemu`, with executable path `/app/bin/xemu`. The Flatpak per-app data and configuration root is `~/.var/app/app.xemu.xemu/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Any network activity is feature-dependent, including updates or emulated networking; it does not prove a game title or externally hosted service. Correlate the xemu process with network configuration and the loaded game image.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **xemu project** [on the package listing](https://flathub.org/apps/app.xemu.xemu) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The xemu project’s public repository was created in February 2020. It is a community emulator, and the reviewed sources did not establish incorporation or a founding country. Its official site and Flathub listing display the xemu icon. [History source](https://api.github.com/repos/xemu-project/xemu) (Third Party). [Flathub package and icon](https://flathub.org/apps/app.xemu.xemu) (Third party).

## Analyst notes

The official xemu download guide explicitly lists Windows, macOS, and Linux; the generated process and path hunts are scoped to the reviewed Linux Flatpak. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Verify legality and provenance of BIOS and game images, control untrusted file parsing, document virtual networking and controller access, and maintain an update path for emulator and dependencies.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:30:42Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Observed macOS native executable](https://github.com/xemu-project/xemu/issues/2186) (Third party)
- [Homebrew Cask macOS bundle mapping](https://formulae.brew.sh/cask/xemu) (Third party)
- [xemu Flathub package and icon](https://flathub.org/apps/app.xemu.xemu) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/app.xemu.xemu/blob/master/app.xemu.xemu.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/app.xemu.xemu/blob/master/app.xemu.xemu.yml) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://xemu.app/docs/) (First party)
- [Publisher or project history](https://api.github.com/repos/xemu-project/xemu) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=xemu) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
