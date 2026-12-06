---
title: Mocktail
slug: mocktail
category: gaming
summary: Community runtime for playing the Android Roblox client on Linux.
vendor: Mocktail Project Authors
website: https://mocktail.bigrat.space/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:28:18Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/space.bigrat.mocktail
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: mocktail
      role: Reviewed Flathub launch process
      source: https://github.com/komaruworld/mocktail/blob/f7e519bae1250c9eea8b624c89bfe28deb3adcbb/CMakeLists.txt
      source_party: first-party
    - source_party: first-party
      value: mocktail_updater
      role: Upstream-installed helper under /app/lib/mocktail; may run only for a relevant feature
        or error, context only
      source: https://github.com/komaruworld/mocktail/blob/f7e519bae1250c9eea8b624c89bfe28deb3adcbb/CMakeLists.txt
      detect: false
    - source_party: first-party
      value: mocktail_failure_dialog
      role: Upstream-installed helper under /app/lib/mocktail; may run only for a relevant feature
        or error, context only
      source: https://github.com/komaruworld/mocktail/blob/f7e519bae1250c9eea8b624c89bfe28deb3adcbb/CMakeLists.txt
      detect: false
    - source_party: first-party
      value: mocktail_webview_helper
      role: Upstream-installed helper under /app/lib/mocktail; may run only for a relevant feature
        or error, context only
      source: https://github.com/komaruworld/mocktail/blob/f7e519bae1250c9eea8b624c89bfe28deb3adcbb/CMakeLists.txt
      detect: false
    paths:
    - value: /app/bin/mocktail
      role: Reviewed Flathub launch executable image
      source: https://github.com/komaruworld/mocktail/blob/f7e519bae1250c9eea8b624c89bfe28deb3adcbb/CMakeLists.txt
      source_party: first-party
      detect: true
    - source_party: first-party
      value: /app/lib/mocktail/
      role: Upstream-installed helper and library directory
      source: https://github.com/komaruworld/mocktail/blob/f7e519bae1250c9eea8b624c89bfe28deb3adcbb/CMakeLists.txt
      detect: false
    - source_party: first-party
      value: /app/share/mocktail/metadata/roblox_signing_certificates.json
      role: Roblox APK verification metadata, not Mocktail code-signing certificate
      source: https://github.com/komaruworld/mocktail/blob/f7e519bae1250c9eea8b624c89bfe28deb3adcbb/CMakeLists.txt
      detect: false
    - value: ~/.var/app/space.bigrat.mocktail/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: Mocktail 1.0.3
  url: https://github.com/komaruworld/mocktail/releases/tag/1.0.3
  published_utc: '2026-08-16'
  scope_note: First-party release note says automatic Sober cookie import was removed for security
    concerns; explicitly applies only to native builds, not the reviewed Flatpak. No CVE was assigned.
---

# Mocktail

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Mocktail+Roblox). No exact current NVD CPE was returned for the reviewed Mocktail product search; similar names and dependencies are excluded. No exact NVD Mocktail Roblox product CPE was returned. Do not substitute the unrelated Huseyinnurbaki/mocktail mock-server project or Roblox Corporation client CPEs.

## Application brief

Mocktail is an experimental compatibility runtime that runs an Android x86-64 Roblox client on Linux by supplying Android ABI and JNI components and connecting graphics/input to SDL3 and Vulkan or OpenGL. It does not distribute the Roblox APK; it downloads the Android client on first launch, checks package signature and ABI before loading code, and retains a last-working copy if update fails. The reviewed space.bigrat.mocktail Flatpak builds the upstream f7e519bae1250c9eea8b624c89bfe28deb3adcbb revision. Its native GUI process is /app/bin/mocktail. The source also installs updater, failure-dialog, and webview helper executables under /app/lib/mocktail/. The package grants network, audio, GPU, Wayland/X11, and IPC. Upstream also tests FreeBSD through Linuxulator, but the reviewed desktop Flatpak targets Linux. [Official product](https://mocktail.bigrat.space/) (First party); [exact Flathub listing](https://flathub.org/apps/space.bigrat.mocktail) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/space.bigrat.mocktail) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/space.bigrat.mocktail/blob/master/space.bigrat.mocktail.yaml) declares `mocktail` as its launch command. The Linux process inventory includes `mocktail`, with executable path `/app/bin/mocktail`. The Flatpak per-app data and configuration root is `~/.var/app/space.bigrat.mocktail/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

First launch downloads a Roblox Android APK, then app sign-in, game discovery, session/voice traffic, updates, and embedded web content can contact Roblox-controlled or CDN endpoints. Mocktail itself may check its own update metadata and supports Discord Rich Presence; the exact host set varies with Roblox service behavior and enabled integrations. The Flatpak manifest grants network but no stable domain alone proves Mocktail installation; correlate the space.bigrat.mocktail package ID and /app/bin/mocktail or its helper images with the download event, package verification, and user account session. Roblox traffic from another browser or client must not be attributed to Mocktail.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Mocktail Project Authors** [on the package listing](https://flathub.org/apps/space.bigrat.mocktail) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Mocktail is an Apache-2.0 community project credited to komaruworld and contributors, with no verified incorporated entity or country of origin. It uses its own Mocktail logo on Flathub and upstream release pages, while displaying Roblox content only after the separate client is obtained. It states no affiliation with Roblox Corporation or VinegarHQ. GitHub records the repository opening in 2026. Neither the logo nor the Roblox package signature is a code-signing certificate for /app/bin/mocktail. [History source](https://api.github.com/repos/komaruworld/mocktail) (Third Party). [Flathub package and icon](https://flathub.org/apps/space.bigrat.mocktail) (Third party).

## Analyst notes

Tagged CMake creates a native mocktail target installed to CMAKE_INSTALL_BINDIR (/app/bin in Flatpak). It also installs mocktail_updater, mocktail_failure_dialog, and mocktail_webview_helper to CMAKE_INSTALL_LIBDIR/mocktail (/app/lib/mocktail). The source installs roblox_signing_certificates.json under /app/share/mocktail/metadata/; these certificates validate Roblox APKs and are not Mocktail executable code-signing certificates. The exact Flathub manifest pins source commit f7e519bae1250c9eea8b624c89bfe28deb3adcbb and command mocktail. NVD exact product CPE and six-month CVE keyword searches for Mocktail Roblox returned no results; an unrelated project named mocktail must not be mixed in. GitHub repository metadata records creation on August 11, 2026; this is the earliest verified project year, not a legal company founding date. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review the third-party runtime's access to Roblox credentials and session tokens, APK source and signature validation, update channel and rollback, embedded webview, native Android code execution, voice and chat content, Discord integration, GPU/audio permissions, and account/age-safety requirements. The project explicitly says it is independent of Roblox Corporation and VinegarHQ. The reviewed Flatpak version is tied to the pinned source revision, while the runtime can fetch a separate Android client; assess both update streams. Upstream removed automatic Sober cookie import in 1.0.3 due to security concerns, but says that change applied only to native packages, not this Flatpak. No product-specific CVE in the review window was verified.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:28:18Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Mocktail 1.0.3](https://github.com/komaruworld/mocktail/releases/tag/1.0.3) (2026-08-16 UTC): First-party release note says automatic Sober cookie import was removed for security concerns; explicitly applies only to native builds, not the reviewed Flatpak. No CVE was assigned.

## Sources

- [Mocktail Flathub package and icon](https://flathub.org/apps/space.bigrat.mocktail) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/space.bigrat.mocktail/blob/master/space.bigrat.mocktail.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/komaruworld/mocktail/blob/f7e519bae1250c9eea8b624c89bfe28deb3adcbb/CMakeLists.txt) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/komaruworld/mocktail/blob/f7e519bae1250c9eea8b624c89bfe28deb3adcbb/README.md) (First party)
- [Publisher or project history](https://api.github.com/repos/komaruworld/mocktail) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Mocktail+Roblox) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
