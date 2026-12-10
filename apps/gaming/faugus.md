---
title: Faugus
slug: faugus
category: gaming
summary: Linux desktop launcher for Windows games via UMU and Proton, with native-game and shortcut management.
vendor: Faugus
website: https://github.com/Faugus/faugus-launcher
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop Flatpak io.github.Faugus.faugus-launcher; other Linux packages can differ.
  source: https://flathub.org/apps/io.github.Faugus.faugus-launcher
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: faugus-launcher
      role: Flatpak launch command and short-lived shell entry point; may hand off to python3
      source: https://github.com/flathub/io.github.Faugus.faugus-launcher/blob/master/io.github.Faugus.faugus-launcher.yml
      source_party: third-party
      command_line_marker: /app/bin/faugus-launcher
    paths:
    - value: /app/bin/faugus-launcher
      role: Meson-installed Flatpak launch script; initial launch evidence only
      source: https://github.com/Faugus/faugus-launcher/blob/main/meson.build
      source_party: first-party
    - value: ~/.var/app/io.github.Faugus.faugus-launcher/
      role: Flatpak per-app configuration and data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: About the AUR malware attack
  url: https://github.com/Faugus/faugus-launcher/issues/739
  published_utc: '2026-06-14'
  scope_note: First-party statement says Faugus Launcher was not affected by the contemporaneous AUR malware attack; this is a distribution-channel context item, not a product compromise finding.
---

# Faugus

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Faugus+Launcher). NVD returned no CPE for either Faugus Launcher or Faugus on 2026-12-10; UMU, Wine, Proton, and games are separate products.

## Application brief

Faugus is a Linux desktop game launcher that runs Windows games through UMU and Proton, manages Wine prefixes, and can create desktop and Steam shortcuts. The reviewed [Flathub listing](https://flathub.org/apps/io.github.Faugus.faugus-launcher) is the exact `io.github.Faugus.faugus-launcher` package, built from the upstream [Faugus project](https://github.com/Faugus/faugus-launcher). It also supports native Linux games. The reviewed manifest pins upstream version 2.6.3 for x86-64; a different package format or later version must be scoped separately.

## Operating system support

The reviewed desktop identity is the [Linux Flatpak](https://flathub.org/apps/io.github.Faugus.faugus-launcher). Upstream also publishes Linux distro packages and an AppImage. A Windows game launched under Proton does not make Faugus itself a Windows client, and the sources do not establish a macOS build.

## Endpoint footprint

The [Flatpak manifest](https://github.com/flathub/io.github.Faugus.faugus-launcher/blob/master/io.github.Faugus.faugus-launcher.yml) declares `faugus-launcher` as its command. Upstream [Meson installation](https://github.com/Faugus/faugus-launcher/blob/main/meson.build) places that script in the Flatpak `/app/bin` directory. The [script](https://github.com/Faugus/faugus-launcher/blob/main/faugus-launcher) then `exec`s `/usr/bin/python3` into a Faugus module, normally `faugus.tray_only` at the reviewed source revision; some workflows use `faugus.runner`, `faugus.shortcut`, or `faugus.backup_daemon`. Thus `faugus-launcher` and `/app/bin/faugus-launcher` describe launch evidence, while a long-running process may be `python3`; a bare Python process is not a Faugus indicator. Confirm the Flatpak ID, package revision, and Python module command line.

The per-app data root is `~/.var/app/io.github.Faugus.faugus-launcher/` under [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html). Upstream [path management](https://github.com/Faugus/faugus-launcher/blob/main/faugus/path_manager.py) places game metadata, covers, logs, downloads, and configuration under Faugus-specific XDG directories, which the Flatpak remaps beneath that per-app root. It also defaults game prefixes to `~/Faugus/`. These user-data paths are context for corroboration, not process-image detections.

## Network telemetry

The [manifest](https://github.com/flathub/io.github.Faugus.faugus-launcher/blob/master/io.github.Faugus.faugus-launcher.yml) grants network access, home and mounted-volume filesystem access, all devices, and Steam and Discord integration surfaces. Proton Manager, game installers, cover art, and optional Legendary/Epic integration can contact different services. No exclusive Faugus FQDN was established. Correlate connections and file downloads with the exact Flatpak app ID, launcher invocation, game/prefix context, and child process rather than treating a shared GitHub or game-service domain as app presence.

## Signing certificates

No product-specific executable certificate subject, serial, or fingerprint was verified for the reviewed Linux Flatpak. The Flathub package and upstream GitHub namespace identify the project but are not an endpoint code-signing assertion. Verify the installed Flatpak remote, ref, revision, and file hashes before trust decisions.

## Company and iconography

Faugus is an independent MIT-licensed open-source project maintained under the Faugus GitHub account, which is linked directly from [Flathub](https://flathub.org/apps/io.github.Faugus.faugus-launcher). The Flathub listing shows the Faugus logo and screenshots; the upstream source refers to `io.github.Faugus.faugus-launcher.svg` for its icon. No incorporated company, founding year, or country of origin was independently established, so those fields should remain unverified.

## Analyst notes

The generated Linux process and path detections are launch leads, not proof that a particular game, installer, or network service ran. The shell-to-Python handoff means process-name-only telemetry can miss ongoing activity; use process ancestry, command line, Flatpak metadata, and filesystem evidence to resolve it. The first-party [June 2026 statement](https://github.com/Faugus/faugus-launcher/issues/739) says this project was not affected by an AUR malware attack; it does not validate every third-party package or mirror.

## TPRM intake considerations

**Potential risk.** The Flatpak requests broad home, mount, device, network, and IPC access, and its purpose is to execute third-party Windows game binaries with Proton. Game launchers, installers, overlays, mods, and compatibility tools can pull additional code and introduce separate licensing, provenance, and data-handling risks. Steam and Epic integration may expose account or library metadata.

**Questions and evidence to request.** Record the business owner and approved game use; installation remote, Flatpak revision and overrides; permission grants; account and credential handling; Proton runner and game download sources; patch owner; logs; incident contact; and offboarding process. Review the actual installed package before applying controls inferred from the current manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:31:20Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [About the AUR malware attack](https://github.com/Faugus/faugus-launcher/issues/739) (2026-06-14 UTC): The maintainer states Faugus Launcher was not affected. The item describes distribution-channel concern, not a verified Faugus compromise.

## Sources

- [Flathub package, icon, and product description](https://flathub.org/apps/io.github.Faugus.faugus-launcher) (Third party)
- [Flathub manifest and permissions](https://github.com/flathub/io.github.Faugus.faugus-launcher/blob/master/io.github.Faugus.faugus-launcher.yml) (Third party)
- [Upstream product and package channels](https://github.com/Faugus/faugus-launcher) (First party)
- [Meson launcher installation](https://github.com/Faugus/faugus-launcher/blob/main/meson.build) (First party)
- [Shell-to-Python launch logic](https://github.com/Faugus/faugus-launcher/blob/main/faugus-launcher) (First party)
- [Application paths and icon identity](https://github.com/Faugus/faugus-launcher/blob/main/faugus/path_manager.py) (First party)
- [Flatpak per-app directory conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Maintainer security statement](https://github.com/Faugus/faugus-launcher/issues/739) (First party)
- [NVD exact-product CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Faugus+Launcher) (Third party)
