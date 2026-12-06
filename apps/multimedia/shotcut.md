---
title: Shotcut
slug: shotcut
category: multimedia
summary: Cross-platform non-linear video editor built on Qt, MLT, and FFmpeg.
vendor: Meltytech, LLC
website: https://www.shotcut.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:28:18Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://www.shotcut.org/download/
  source_party: first-party
- name: macOS
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://www.shotcut.org/download/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.shotcut.Shotcut
  source_party: third-party
indicators:
  binaries:
  - value: shotcut.exe
    role: Native Windows editor image in a first-party GitHub security advisory; separate OS build.
    source: https://github.com/mltframework/shotcut/security/advisories/GHSA-r3f6-m5ww-9r4p
    source_party: first-party
    detect: false
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: shotcut
      role: Reviewed Flathub launch process
      source: https://github.com/mltframework/shotcut/blob/v26.11.15/src/CMakeLists.txt
      source_party: first-party
    paths:
    - value: /app/bin/shotcut
      role: Reviewed Flathub launch executable image
      source: https://github.com/mltframework/shotcut/blob/v26.11.15/src/CMakeLists.txt
      source_party: first-party
      detect: true
    - value: ~/.var/app/org.shotcut.Shotcut/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: shotcut
      role: macOS app-bundle native image; separate OS build.
      source: https://www.shotcut.org/stockmedia/Shotcut%20User%20Guide.pdf
      source_party: first-party
      detect: false
    paths: []
recent_research:
- title: 'New Version 26.9: Auto Duck and Adjustment Clip — Security Notice'
  url: https://www.shotcut.org/blog/new-release-26.9.27/
  published_utc: '2026-09-27'
  scope_note: First-party release notice lists network-download trust fixes and media-parsing/buffer-overflow
    hardening in 26.9.27; the reviewed Linux Flatpak pins later 26.11.15.
- title: 'Shotcut: the update check falls back to plain HTTP and the response’s URL reaches ShellExecute'
  url: https://github.com/mltframework/shotcut/security/advisories/GHSA-r3f6-m5ww-9r4p
  published_utc: '2026-09-28'
  scope_note: Maintainer-published GitHub advisory GHSA-r3f6-m5ww-9r4p analyses Windows 26.9.6
    and shared download code. No CVE is assigned; vendor release notes describe fixes in 26.9.27.
---

# Shotcut

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:meltytech:shotcut:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Shotcut). NVD has the product family a:meltytech:shotcut; match affected versions to the installed Flathub build. NVD application family a:meltytech:shotcut matches the current video editor. Do not count the original unrelated 2004 codebase, FFmpeg/MLT dependency CVEs, or the September 2026 GHSA without an assigned NVD CVE as a product CVE.

## Application brief

Shotcut is a non-linear video editor that imports media directly into a multitrack timeline, applies filters and transitions, edits audio, and exports through MLT and FFmpeg codecs. Optional features include captions/transcription, proxy editing, GPU processing, and external media plugins. The exact org.shotcut.Shotcut Linux Flatpak builds upstream v26.11.15 from pinned Git commit a95318e778bb1552118c0e7087012b24cae7bddc. Its native desktop image is /app/bin/shotcut, installed by the tagged CMake target. This build disables external launchers and MLT VST2, LV2, and OpenFX modules, while bundling significant FFmpeg/codec and Glaxnimate-related components. Windows and macOS release artifacts are separate builds. [Official product](https://www.shotcut.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.shotcut.Shotcut) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://www.shotcut.org/download/) (first-party).
- **macOS:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://www.shotcut.org/download/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.shotcut.Shotcut) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.shotcut.Shotcut/blob/master/org.shotcut.Shotcut.yaml) declares `shotcut` as its launch command. The Linux process inventory includes `shotcut`, with executable path `/app/bin/shotcut`. The Flatpak per-app data and configuration root is `~/.var/app/org.shotcut.Shotcut/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

Additional sourced paths (context only; excluded from detections):

- **Windows context path:** `%LOCALAPPDATA%\Meltytech\Shotcut\` — Windows log, cache, and presets directory from the product FAQ. [Source](https://www.shotcut.org/FAQ/) (First party).
- **macOS context path:** `/Applications/Shotcut.app/Contents/MacOS/shotcut` — Typical macOS native image path given by the first-party user guide. [Source](https://www.shotcut.org/stockmedia/Shotcut%20User%20Guide.pdf) (First party).
- **macOS context path:** `~/Library/Application Support/Meltytech/Shotcut/` — macOS log, cache, and presets directory. [Source](https://www.shotcut.org/FAQ/) (First party).
- **Linux context path:** `~/.var/app/org.shotcut.Shotcut/data/Meltytech/Shotcut/` — Per-user Flatpak XDG data equivalent of upstream Linux log, cache, and presets directory. [Source](https://www.shotcut.org/FAQ/) (First party).
- **Linux context path:** `~/.var/app/org.shotcut.Shotcut/config/Meltytech/Shotcut.conf` — Flatpak XDG configuration equivalent of upstream Shotcut.conf; context only. [Source](https://www.shotcut.org/FAQ/) (First party).

## Network telemetry

The editor can run offline; Shotcut says it does not require network activation or send usage analytics. With network enabled, its version check contacts check.shotcut.org, optional speech-to-text/Whisper model retrieval can reach Shotcut infrastructure and model hosting such as huggingface.co, and users can edit media on network shares or open help links. The exact Flatpak grants network and host filesystem access. Observe connections with the /app/bin/shotcut image, Flatpak ID, feature action, and destination; generic FFmpeg or user-selected media-host traffic is not a reliable product indicator.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Meltytech, LLC** [on the package listing](https://flathub.org/apps/org.shotcut.Shotcut) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Meltytech, LLC is a California software company associated with Dan Dennedy, the MLT framework, and the current Shotcut editor. Third-party California registry-derived records date the legal entity to April 2011; Shotcut’s own FAQ distinguishes the 2004 namesake from the current 2011 rewrite. The project introduced a new Shotcut logo in September 2026, visible in its release page and press media kit. The product icon and Flathub developer label are not cryptographic signer proof; a separate 2025 Windows sample has a third-party observed Meltytech, LLC certificate subject. [History source](https://www.bizprofile.net/ca/oceanside/meltytech-llc) (Third Party). [Flathub package and icon](https://flathub.org/apps/org.shotcut.Shotcut) (Third party).

## Analyst notes

California registry-derived business data places Meltytech, LLC formation on 2011-04-21 in the United States. Shotcut’s first, unrelated codebase was announced in 2004; Dan Dennedy’s current Qt/MLT rewrite started from a 2011 project. The reviewed Flatpak is v26.11.15 and installs a native /app/bin/shotcut; the standalone portable Linux build has a different shell wrapper. A third-party indexed 2025 Windows shotcut.exe sample reported signer subject Meltytech, LLC, but no current 26.11.15 signing certificate was verified and that claim does not apply to this Linux Flatpak. NVD has the a:meltytech:shotcut CPE family but no product CVE published since 2026-06-06. The September GHSA and vendor security notice have no assigned CVE in the reviewed record, so they remain research links, not CVE rows. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Set policy for sensitive source footage, local caches and autosaves, project files, export destinations, network shares, and retention. Validate untrusted media, MLT XML projects, plugin packages, FFmpeg codec updates, and optional downloaded speech models against the installed build. Shotcut’s September 2026 release fixed HTTPS downgrade, certificate-error acceptance, unvalidated upgrade URLs, model digest handling, and QML descriptor handling; the reviewed 26.11.15 Flatpak is later, but verify installed revision and backports. That release also reports media parsing and buffer-overflow fixes in MLT and Shotcut. The Flathub build grants host filesystem and device/audio access, so review capture permissions and any enterprise override.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-06 through 2026-12-06 UTC and associated with the mapped CPE family; checked 2026-12-06T20:28:18Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

- [New Version 26.9: Auto Duck and Adjustment Clip — Security Notice](https://www.shotcut.org/blog/new-release-26.9.27/) (2026-09-27 UTC): First-party release notice lists network-download trust fixes and media-parsing/buffer-overflow hardening in 26.9.27; the reviewed Linux Flatpak pins later 26.11.15.
- [Shotcut: the update check falls back to plain HTTP and the response’s URL reaches ShellExecute](https://github.com/mltframework/shotcut/security/advisories/GHSA-r3f6-m5ww-9r4p) (2026-09-28 UTC): Maintainer-published GitHub advisory GHSA-r3f6-m5ww-9r4p analyses Windows 26.9.6 and shared download code. No CVE is assigned; vendor release notes describe fixes in 26.9.27.

## Sources

- [Shotcut Flathub package and icon](https://flathub.org/apps/org.shotcut.Shotcut) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.shotcut.Shotcut/blob/master/org.shotcut.Shotcut.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/mltframework/shotcut/blob/v26.11.15/src/CMakeLists.txt) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://www.shotcut.org/download/) (First party)
- [Publisher or project history](https://www.bizprofile.net/ca/oceanside/meltytech-llc) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Shotcut) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
