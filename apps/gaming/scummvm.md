---
title: ScummVM
slug: scummvm
category: gaming
summary: Game-engine interpreter for classic adventure and role-playing game data.
vendor: The ScummVM Team
website: https://www.scummvm.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:29:48Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://www.scummvm.org/en/downloads/
  source_party: first-party
- name: macOS
  scope: Official macOS app; project CLI documentation names the native executable and default Applications path.
  source: https://www.scummvm.org/en/downloads/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.scummvm.ScummVM
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: "scummvm"
      role: "Official macOS app; project CLI documentation names the native executable and default Applications path."
      source: "https://docs.scummvm.org/en/v2.9.1/advanced_topics/command_line.html"
      source_party: "first-party"
      detect: true
    paths:
    - value: "/Applications/ScummVM.app/Contents/MacOS/scummvm"
      role: "Upstream documented example path; the app may be installed elsewhere"
      source: "https://docs.scummvm.org/en/v2.9.1/advanced_topics/command_line.html"
      source_party: "first-party"
      detect: true
  Linux:
    processes:
    - value: scummvm
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.scummvm.ScummVM/blob/master/scummvm_wrapper/scummvm_wrapper.py
      source_party: third-party
    paths:
    - value: /app/bin/scummvm
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.scummvm.ScummVM/blob/master/scummvm_wrapper/scummvm_wrapper.py
      source_party: third-party
    - value: ~/.var/app/org.scummvm.ScummVM/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# ScummVM

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:scummvm:scummvm:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ScummVM). NVD has the product family a:scummvm:scummvm; match affected versions to the installed Flathub build.

## Application brief

ScummVM replaces the original engine executables for supported adventure and role-playing games while reading separately supplied game data. The reviewed Flatpak starts a Python scummvm_wrapper that sets default soundfont configuration and then execs /app/bin/scummvm. Game content files, save data, and optional cloud synchronization are separate assets from the ScummVM image. The source project records its first public release on October 8, 2001. [Official product](https://www.scummvm.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.scummvm.ScummVM) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://www.scummvm.org/en/downloads/) (first-party).
- **macOS:** Official macOS app; project CLI documentation names the native executable and default Applications path. [Source](https://www.scummvm.org/en/downloads/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.scummvm.ScummVM) (third-party).

## Endpoint footprint

**macOS inventory.** The [ScummVM command-line guide](https://docs.scummvm.org/en/v2.9.1/advanced_topics/command_line.html) explicitly runs `/Applications/ScummVM.app/Contents/MacOS/scummvm` on macOS and cautions that users may place the app elsewhere. The process name is `scummvm`; this full path applies only when the app is in Applications.

The reviewed [Flatpak manifest](https://github.com/flathub/org.scummvm.ScummVM/blob/master/org.scummvm.ScummVM.yml) declares `scummvm_wrapper` as its launch command. The Linux process inventory includes `scummvm`, with executable path `/app/bin/scummvm`. The Flatpak per-app data and configuration root is `~/.var/app/org.scummvm.ScummVM/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The Flatpak permits network access. ScummVM documents optional cloud save and game-file synchronization with Dropbox, OneDrive, Google Drive, and Box; active destinations depend on the chosen provider and account. A cloud-provider DNS event does not establish ScummVM presence. Correlate the /app/bin/scummvm process with cloud settings, local save writes, and the org.scummvm.ScummVM Flatpak ID.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The ScummVM Team** [on the package listing](https://flathub.org/apps/org.scummvm.ScummVM) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

ScummVM is maintained by an international volunteer team rather than a single incorporated vendor in the reviewed sources. Its first public release was in October 2001; a single country of origin was not established. The current ScummVM icon appears on the official download page and Flathub listing, but visual similarity does not verify a binary. [History source](https://www.scummvm.org/news/archive/) (First Party). [Flathub package and icon](https://flathub.org/apps/org.scummvm.ScummVM) (Third party).

## Analyst notes

The reviewed Python scummvm_wrapper explicitly calls os.execve on /app/bin/scummvm. Detect the native scummvm image; the wrapper may appear briefly under an interpreter. The NVD ScummVM product family has no CVEs published in the reviewed six-month window, but game-engine dependencies need separate review. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Determine which game data and engines are allowed, whether optional cloud storage can sync sensitive files, and who owns cloud credentials. Review license and provenance of game assets, the broad home filesystem permission, game-file parsing risk, automatic updates, and save-data retention.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-06 through 2026-12-06 UTC and associated with the mapped CPE family; checked 2026-12-06T19:54:41Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Upstream macOS command-line executable path](https://docs.scummvm.org/en/v2.9.1/advanced_topics/command_line.html) (First party)
- [ScummVM Flathub package and icon](https://flathub.org/apps/org.scummvm.ScummVM) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.scummvm.ScummVM/blob/master/org.scummvm.ScummVM.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/org.scummvm.ScummVM/blob/master/scummvm_wrapper/scummvm_wrapper.py) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://www.scummvm.org/en/downloads/) (First party)
- [Publisher or project history](https://www.scummvm.org/news/archive/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ScummVM) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
