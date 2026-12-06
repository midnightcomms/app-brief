---
title: Flameshot
slug: flameshot
category: graphics
summary: Cross-platform screenshot capture and annotation utility with a command-line and DBus
  interface.
vendor: Flameshot contributors
website: https://flameshot.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:19:34Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://flameshot.org/
  source_party: first-party
- name: macOS
  scope: Official macOS release; the v14 image is recorded as version-specific context only.
  source: https://flameshot.org/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.flameshot.Flameshot
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: flameshot
      role: Observed Flameshot v14 macOS GUI image; context only pending v15 image verification
      source: https://github.com/flameshot-org/flameshot/issues/4964
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Flameshot.app/Contents/MacOS/flameshot
      role: Observed Flameshot v14 macOS GUI image; context only pending v15 image verification
      source: https://github.com/flameshot-org/flameshot/issues/4964
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: flameshot
      role: Reviewed Flathub launch process
      source: https://github.com/flameshot-org/flameshot/blob/master/src/CMakeLists.txt
      source_party: first-party
    paths:
    - value: /app/bin/flameshot
      role: Reviewed Flathub launch executable image
      source: https://github.com/flameshot-org/flameshot/blob/master/src/CMakeLists.txt
      source_party: first-party
      detect: true
    - value: ~/.var/app/org.flameshot.Flameshot/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: TOCTOU symlink attack via predictable /tmp path in Flameshot "Open With"
  url: https://github.com/flameshot-org/flameshot/security/advisories/GHSA-fqqf-4rj8-c392
  published_utc: '2026-06-25'
  scope_note: First-party product advisory for CVE-2026-62294, affecting Flameshot before 14.0.0.
    A same-host local user could use a predictable temporary filename and symlink to overwrite
    a victim-writable file when Open With saves an image. Reviewed manifest pins 15.0.0, beyond
    the patched version. GHSA shows CVSS v4 2.4 Low; NVD/GitHub CNA shows v4 5.1 Medium.
- title: OS Command Injection in flameshot-cli.exe (Windows CLI wrapper) via unescaped argument
    forwarding to cmd.exe
  url: https://github.com/flameshot-org/flameshot/security/advisories/GHSA-6qcf-hw42-mx5x
  published_utc: '2026-09-12'
  scope_note: First-party High advisory scoped to Windows flameshot-cli.exe version 14.0.0, with
    no CVE ID and no patched version stated in the advisory. It does not describe the Linux Flatpak
    /app/bin/flameshot image; do not create a Linux CVE row or detection from it.
---

# Flameshot

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Flameshot). No exact current NVD CPE was returned for the reviewed Flameshot product search; similar names and dependencies are excluded.

## Application brief

Flameshot captures a selected screen region or display and lets the user add text, arrows, shapes, highlights, blur/pixelation and other annotations before copying or saving the image. It also exposes CLI commands and a Linux DBus capture interface for keyboard shortcuts and automation. The exact org.flameshot.Flameshot Flatpak manifest sets flameshot as its command and builds upstream tag v15.0.0. Upstream CMake creates a native executable target named flameshot and installs it to the configured bindir; the Flatpak /app prefix makes its image /app/bin/flameshot. A bare flameshot process name is useful but should be coupled with /app/bin/flameshot and the Flatpak ID to distinguish native distro or similarly named packages. [Official product](https://flameshot.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.flameshot.Flameshot) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://flameshot.org/) (first-party).
- **macOS:** Official macOS release; the v14 image is recorded as version-specific context only. [Source](https://github.com/flameshot-org/flameshot/issues/4964) (Third party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.flameshot.Flameshot) (third-party).

## Endpoint footprint

A [v14.0.0 report](https://github.com/flameshot-org/flameshot/issues/4964) from an upstream user gives the process `flameshot` and path `/Applications/Flameshot.app/Contents/MacOS/flameshot`. The [v15 Homebrew cask](https://github.com/Homebrew/homebrew-cask/blob/main/Casks/f/flameshot.rb) confirms the `Flameshot.app` bundle name, but the v15 inner executable was not independently checked. The v14 image is retained as context only and excluded from generated detections.

The reviewed [Flatpak manifest](https://github.com/flathub/org.flameshot.Flameshot/blob/master/org.flameshot.Flameshot.yml) declares `flameshot` as its launch command. The Linux process inventory includes `flameshot`, with executable path `/app/bin/flameshot`. The Flatpak per-app data and configuration root is `~/.var/app/org.flameshot.Flameshot/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed Flatpak grants --share=network. Upstream CMake enables the update checker unless explicitly disabled and defines a GitHub releases API URL, https://api.github.com/repos/flameshot-org/flameshot/releases/latest; app preferences and launch context may govern whether a check occurs. The optional Imgur uploader historically used https://api.imgur.com/3/image, but upstream disabled it by default at compile time from v13 and the reviewed Flatpak v15.0.0 manifest does not pass -DENABLE_IMGUR. Therefore api.imgur.com is historical or custom-build context, not a reliable network indicator for this Flatpak. Correlate GitHub API traffic with /app/bin/flameshot and its package identity; unrelated GitHub traffic and a screenshot hotkey alone do not establish Flameshot installation.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Flameshot Developers** [on the package listing](https://flathub.org/apps/org.flameshot.Flameshot) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Flameshot is an open-source project maintained by its contributors rather than a verified incorporated company. Its first-party site dates project copyright to 2017 and hosts the distinctive flame logo, screenshots and platform download links. The source installs org.flameshot.Flameshot application icons and a macOS icon set. A repository commit marked verified by GitHub is not a code-signing certificate for an installed Flatpak or Windows binary; no exact signer was verified. [History source](https://flameshot.org/) (First Party). [Flathub package and icon](https://flathub.org/apps/org.flameshot.Flameshot) (Third party).

## Analyst notes

Exact chart identity is org.flameshot.Flameshot, a Linux desktop Flatpak. The Flathub manifest currently points at upstream v15.0.0 (commit f4f2e4e879f0e9b4cb7efb59f6b3f44ed05b1843) and names command flameshot; upstream src/CMakeLists.txt installs its flameshot executable into bindir, yielding /app/bin/flameshot. Search-engine Flathub app text still shows 14.0.0, so the user’s installed revision and the deployed store listing must be checked rather than inferred from master manifest alone. Flameshot offers Windows, macOS and Linux downloads; a v14 macOS image path was observed as context only, while no exact Windows image path or cryptographic signer subject was verified here. The official site has copyright from 2017 and third-party repository history dates creation to 2017-05-10; 2017 is project-start context, not incorporation. No product-origin country or separate legal entity was established. The logo and app icon are in upstream data/img/app. Network-feature evidence is the first-party https://github.com/flameshot-org/flameshot/blob/master/CMakeLists.txt; the historical upload URL is documented at first-party https://flameshot.org/docs/guide/imgur-help/. NVD CPE keyword search found no exact Flameshot CPE, yet NVD CVE product-name search found CVE-2026-62294; CPE absence must not suppress product CVEs. NVD/GitHub CNA reports CVSS v4 5.1 Medium for that CVE, while the repository advisory currently displays CVSS v4 2.4 Low; both are recorded as a source disagreement. The Windows-only GHSA-6qcf-hw42-mx5x has no CVE ID and is listed as research, not in CVES. The Linux executable inventory is detection eligible. The macOS image observation is context only until the current release image is verified. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Screen capture can include credentials, tokens, customer data and regulated records. Review screen-recording permissions, approved storage destinations, clipboard retention, screenshot file cleanup, DBus/CLI automation and whether users can invoke capture from scripts. The Flatpak grants network, xdg-pictures file access and X11 fallback; X11 capture/input exposure differs from Wayland portal mediation for screenshot capture. For the reviewed v15 source, the Imgur upload feature is compiled off by default, but custom builds can enable it and any third-party upload would require data-handling review. The June 2026 Open With temporary-file issue affected versions before 14.0.0 and was fixed upstream; check the actual installed Flatpak revision before assessing exposure. The September 2026 command injection advisory concerns a Windows-only flameshot-cli.exe wrapper and must not be applied to this Linux Flatpak.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-06 through 2026-12-06 UTC and mention this product explicitly; checked 2026-12-06T20:37:50Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-62294](https://nvd.nist.gov/vuln/detail/CVE-2026-62294) | 2026-07-15 | The Open With action in Flameshot before 14.0.0 used a predictable temporary PNG path and followed symlinks, allowing another local user to overwrite files writable by the victim. | 5.1 (v4.0, MEDIUM) |

## Threat intelligence and security research

- [TOCTOU symlink attack via predictable /tmp path in Flameshot "Open With"](https://github.com/flameshot-org/flameshot/security/advisories/GHSA-fqqf-4rj8-c392) (2026-06-25 UTC): First-party product advisory for CVE-2026-62294, affecting Flameshot before 14.0.0. A same-host local user could use a predictable temporary filename and symlink to overwrite a victim-writable file when Open With saves an image. Reviewed manifest pins 15.0.0, beyond the patched version. GHSA shows CVSS v4 2.4 Low; NVD/GitHub CNA shows v4 5.1 Medium.
- [OS Command Injection in flameshot-cli.exe (Windows CLI wrapper) via unescaped argument forwarding to cmd.exe](https://github.com/flameshot-org/flameshot/security/advisories/GHSA-6qcf-hw42-mx5x) (2026-09-12 UTC): First-party High advisory scoped to Windows flameshot-cli.exe version 14.0.0, with no CVE ID and no patched version stated in the advisory. It does not describe the Linux Flatpak /app/bin/flameshot image; do not create a Linux CVE row or detection from it.

## Sources

- [Flameshot Flathub package and icon](https://flathub.org/apps/org.flameshot.Flameshot) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.flameshot.Flameshot/blob/master/org.flameshot.Flameshot.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flameshot-org/flameshot/blob/master/src/CMakeLists.txt) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://flameshot.org/) (First party)
- [Publisher or project history](https://flameshot.org/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Flameshot) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
