---
title: Vesktop
slug: vesktop
category: collaboration
summary: Custom Electron Discord client with Vencord features and screen-sharing support.
vendor: Vencord Contributors
website: https://vesktop.dev/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:25:10Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://vesktop.dev/install/
  source_party: first-party
- name: macOS
  scope: Official macOS desktop release; recorded executable observation is limited to older version 1.5.3.
  source: https://vesktop.dev/install/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/dev.vencord.Vesktop
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Vesktop
      role: Observed macOS version 1.5.3 main image; context only
      source: https://github.com/Vencord/Vesktop/issues/727
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Vesktop.app/Contents/MacOS/Vesktop
      role: Observed macOS version 1.5.3 binary; context only
      source: https://github.com/Vencord/Vesktop/issues/727
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: vesktop.bin
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/dev.vencord.Vesktop/blob/master/startvesktop
      source_party: third-party
    paths:
    - value: /app/bin/vesktop/vesktop.bin
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/dev.vencord.Vesktop/blob/master/startvesktop
      source_party: third-party
    - value: ~/.var/app/dev.vencord.Vesktop/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Vesktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Vesktop). No exact current NVD CPE was returned for the reviewed Vesktop product search; similar names and dependencies are excluded.

## Application brief

Vesktop wraps Discord web functionality in Electron and adds Vencord customization, plugins, richer screen sharing, and desktop integration. The reviewed Flatpak extracts an AppImage and uses startvesktop to invoke /app/bin/vesktop/vesktop.bin via zypak. Plugin or custom client features expand its attack surface beyond a stock browser session. [Official product](https://vesktop.dev/) (First party); [exact Flathub listing](https://flathub.org/apps/dev.vencord.Vesktop) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://vesktop.dev/install/) (first-party).
- **macOS:** Official macOS desktop release; recorded executable observation is limited to older version 1.5.3. [Source](https://vesktop.dev/install/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/dev.vencord.Vesktop) (third-party).

## Endpoint footprint

A [project issue report](https://github.com/Vencord/Vesktop/issues/727) shows version 1.5.3 launched from `/Applications/Vesktop.app/Contents/MacOS/Vesktop`. This older observation is context only; the [current Homebrew cask](https://formulae.brew.sh/cask/vesktop) uses lowercase `vesktop.app`, and its inner executable was not verified. (Third-party observation and package catalog).

The reviewed [Flatpak manifest](https://github.com/flathub/dev.vencord.Vesktop/blob/master/dev.vencord.Vesktop.yml) declares `startvesktop` as its launch command. The Linux process inventory includes `vesktop.bin`, with executable path `/app/bin/vesktop/vesktop.bin`. The Flatpak per-app data and configuration root is `~/.var/app/dev.vencord.Vesktop/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Most user traffic reaches Discord services and media endpoints; plugin features may add destinations. Correlate vesktop.bin with the Flathub ID, account activity, plugin inventory, and remote URLs rather than relying on Discord DNS alone.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Vencord Contributors** [on the package listing](https://flathub.org/apps/dev.vencord.Vesktop) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Vesktop is a Vencord community project with a public repository created in March 2023. The reviewed sources did not establish an incorporated publisher or country of origin. The official site and Flathub package show current product iconography. [History source](https://api.github.com/repos/Vencord/Vesktop) (Third Party). [Flathub package and icon](https://flathub.org/apps/dev.vencord.Vesktop) (Third party).

## Analyst notes

The script /app/bin/startvesktop is not the native image. The reviewed launcher invokes /app/bin/vesktop/vesktop.bin, which is the path used in generated hunts. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review account ownership, retention of chat and file transfers, plugin trust, screen-sharing permissions, voice capture, update provenance, and whether a third-party Discord client is acceptable under policy.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:30:42Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Vesktop Flathub package and icon](https://flathub.org/apps/dev.vencord.Vesktop) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/dev.vencord.Vesktop/blob/master/dev.vencord.Vesktop.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/dev.vencord.Vesktop/blob/master/startvesktop) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://vesktop.dev/install/) (First party)
- [Publisher or project history](https://api.github.com/repos/Vencord/Vesktop) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Vesktop) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
