---
title: mGBA
slug: mgba
category: gaming
summary: Open-source Game Boy Advance, Game Boy, and Game Boy Color emulator with a Qt desktop interface.
vendor: Vicki Pfau
website: https://mgba.io/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:39:22Z'
supported_os:
- name: Windows
  scope: Publisher desktop installers and portable archives; no Windows binary was reviewed for this Linux Flatpak chart identity.
  source: https://mgba.io/downloads.html
  source_party: first-party
- name: macOS
  scope: Publisher desktop release; no Mac executable path was reviewed for this Linux Flatpak chart identity.
  source: https://mgba.io/downloads.html
  source_party: first-party
- name: Linux
  scope: Flathub desktop package io.mgba.mGBA, distinct from the publisher's AppImage and Ubuntu packages.
  source: https://flathub.org/apps/io.mgba.mGBA
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: mgba-qt
      role: Qt GUI launcher declared by the exact Flathub package
      source: https://github.com/flathub/io.mgba.mGBA/blob/master/io.mgba.mGBA.json
      source_party: third-party
    paths:
    - value: /app/bin/mgba-qt
      role: Flatpak sandbox executable path implied by the package command and CMake installation into the app prefix
      source: https://github.com/flathub/io.mgba.mGBA/blob/master/io.mgba.mGBA.json
      source_party: third-party
recent_research: []
---

# mGBA

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=mGBA). No exact mGBA emulator CPE was returned; RetroArch and bundled libraries are separate product scopes.

## Application brief

[mGBA](https://mgba.io/) emulates Game Boy Advance and older Game Boy hardware. The desktop Qt frontend loads ROMs, save states, optional BIOS files, shaders, controllers, and debugging features. The [publisher download page](https://mgba.io/downloads.html) offers Windows, macOS, and Linux distributions. This completed chart record is the exact [Flathub `io.mgba.mGBA` package](https://flathub.org/apps/io.mgba.mGBA), which is a distinct installation channel from AppImage, native distro packages, and RetroArch's mGBA core.

## Operating system support

The publisher lists current desktop downloads for **Windows, macOS, and Linux**. Only the Linux Flathub launcher and path have been reviewed as endpoint indicators here. The other desktop releases are support context, not OS-specific detections from this card.

## Endpoint footprint

The exact Flathub [manifest](https://github.com/flathub/io.mgba.mGBA/blob/master/io.mgba.mGBA.json) sets `app-id` to `io.mgba.mGBA` and `command` to `mgba-qt`; its CMake build installs the Qt binary in the Flatpak `/app` prefix. The expected sandbox image is `/app/bin/mgba-qt`. Verify the Flatpak remote, ID, revision, and observed process path before calling a process hit this package. A standalone distro `mgba-qt` or a RetroArch process is not the same installation.

The macOS edition has a separate installation channel. A current Mac executable image and path were not established in this review, so the generated endpoint detections do not assert macOS presence.

## Network telemetry

The Flathub manifest grants network access, but the reviewed sources do not establish a stable mGBA beacon or vendor destination. ROMs and updates can come from user-selected or third-party locations. No DNS indicator is published; use process-linked traffic and user activity only as context.

## Signing certificates

No product-specific code-signing certificate or Linux executable signer was established for this Flatpak. Flathub repository metadata and the package ID identify a distribution channel, not an executable signing subject. Record the installed remote and commit for supply-chain review.

## Company and iconography

The [publisher's downloads page](https://mgba.io/downloads.html) credits **Vicki Pfau** and gives a 2013–2026 copyright range. The [official FAQ](https://mgba.io/faq.html) says the **project started in April 2013**. No incorporated company or country of origin was established in the reviewed sources. The official site's mGBA branding and Flathub icon are visual clues only.

## Analyst notes

Emulators legitimately execute game data in an emulated environment and may parse untrusted ROMs, save states, shaders, and archives. A `mgba-qt` hit needs the Flatpak app ID and revision for attribution. Verify ROM provenance, file access permissions, and whether development/debugging features are authorized.

## TPRM intake considerations

**Potential risk.** The app can access user-selected files and input devices; untrusted ROM and save-state parsing adds software attack surface. The [Flatpak manifest](https://github.com/flathub/io.mgba.mGBA/blob/master/io.mgba.mGBA.json) grants broad host filesystem and device permissions, which should be reviewed for managed endpoints.

**Questions and evidence to request.** Confirm approved software and ROM licensing, Flatpak source and update owner, sandbox permissions, local file retention, controller or device access, vulnerability patching, and whether network permission is needed for the intended use.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:37:50Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No verified mGBA-specific malware or vulnerability research story in the six-month window was found for this Flatpak. General emulator and game-file advisories do not establish a product-specific finding.

## Sources

- [mGBA official downloads](https://mgba.io/downloads.html) (First party; OS support, publisher, release context)
- [mGBA FAQ](https://mgba.io/faq.html) (First party; project start and product history)
- [Flathub listing](https://flathub.org/apps/io.mgba.mGBA) (Third party; exact Linux identity)
- [Flathub manifest](https://github.com/flathub/io.mgba.mGBA/blob/master/io.mgba.mGBA.json) (Third party; command, permissions, build scope)
- [Upstream desktop entry](https://github.com/mgba-emu/mgba/blob/master/res/mgba-qt.desktop) (First party; Qt launcher command)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=mGBA) (Third party; searched 2026-12-29 UTC)
