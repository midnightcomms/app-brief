---
title: Cemu
slug: cemu
category: gaming
summary: Wii U emulator for running locally supplied games and homebrew on desktop systems.
vendor: Cemu Project
website: https://cemu.info/
chart_aliases:
- source_type: linux
  source_id: info.cemu.Cemu
  name: Cemu
  identity_source: https://flathub.org/apps/info.cemu.Cemu
  corroboration_source: https://github.com/flathub/info.cemu.Cemu/blob/master/info.cemu.Cemu.yml
  scope_note: Exact Flathub info.cemu.Cemu Linux desktop package; no other distribution is implied by these endpoint
    selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact info.cemu.Cemu Flathub desktop Flatpak. Other Linux distribution builds can have different paths.
  source: https://flathub.org/apps/info.cemu.Cemu
  source_party: third-party
- name: Windows
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://wiki.cemu.info/wiki/Performance_Guide
  source_party: first-party
- name: macOS
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://wiki.cemu.info/wiki/Performance_Guide
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: Cemu_relwithdebinfo
      role: Native emulator executable copied into /app/bin by the exact manifest
      source: https://github.com/flathub/info.cemu.Cemu/blob/master/info.cemu.Cemu.yml
      source_party: third-party
    paths:
    - value: /app/bin/Cemu_relwithdebinfo
      role: Native binary install target in manifest
      source: https://github.com/flathub/info.cemu.Cemu/blob/master/info.cemu.Cemu.yml
      source_party: third-party
    - value: /app/bin/Cemu-wrapper
      role: Flatpak launch wrapper for Discord IPC setup; context only
      source: https://github.com/flathub/info.cemu.Cemu/blob/master/info.cemu.Cemu.yml
      source_party: third-party
      detect: false
    - value: ~/.var/app/info.cemu.Cemu/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Cemu

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Cemu). The reviewed NVD search returned no exact current CPE for Cemu scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/info.cemu.Cemu) identifies `info.cemu.Cemu` as a Linux desktop package. [Its package manifest](https://github.com/flathub/info.cemu.Cemu/blob/master/info.cemu.Cemu.yml) supplies the executable build and launch scope. Cemu emulates Wii U hardware and software for locally supplied game images and homebrew. The ranked Flathub build compiles the upstream project with CMake and bundles game-profile and resource data; those files are package resources rather than independent executables.

## Operating system support

Verified desktop availability for this product: **Linux**, **Windows**, **macOS**. This card's endpoint selectors cover only the Linux Flathub package `info.cemu.Cemu`. The project wiki lists Windows, Linux and macOS. This Cemu Flatpak selector does not establish executable names on the Windows or macOS channels.

## Endpoint footprint

The manifest explicitly installs `bin/Cemu_relwithdebinfo` and `Cemu-wrapper` into `/app/bin/`. The wrapper arranges Discord IPC links before invoking `Cemu_relwithdebinfo`; the native executable is the process selector. The package mounts the host filesystem read-only and permits device, audio, and network access.

Reviewed Linux process or launch evidence: `Cemu_relwithdebinfo`. Reviewed package paths: `/app/bin/Cemu_relwithdebinfo`, `/app/bin/Cemu-wrapper`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/info.cemu.Cemu/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

Network access may cover updater, multiplayer, or Discord integration depending on configuration. The manifest permits `--share=network`; it does not establish a unique fixed service hostname. Correlate host traffic with the native process and configured game or integration use.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/info.cemu.Cemu/blob/master/info.cemu.Cemu.yml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

Cemu Project maintains the open-source emulator and its project website. The Flathub card uses the Cemu icon; the exact Flatpak package and upstream release downloads are different distribution paths. The [Flathub listing](https://flathub.org/apps/info.cemu.Cemu) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** Emulators process complex game and homebrew content, use graphics and input devices, and can import untrusted files. Release-channel provenance matters because a reported May 2026 compromise affected some upstream Linux downloads, outside this six-month article window and outside the reviewed Flatpak channel.

**Questions and evidence to request.** Identify permitted game-image and homebrew sources, verify Flatpak remote and commit, check content storage and backup, document update approvals, and review graphics, device, Discord, and network permissions.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

The public Cemu Linux release compromise reporting located in this review was published in May 2026, before the current six-month window. [Datadog Security Labs’ analysis](https://securitylabs.datadoghq.com/articles/backdoored-cemu-release-teampcp-supply-chain-campaign/) covers malicious upstream release assets, not this Flathub source build. No article published within the six-month window was verified as analyzing this exact Flatpak.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/info.cemu.Cemu) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/info.cemu.Cemu/blob/master/info.cemu.Cemu.yml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Publisher product page](https://cemu.info/) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Upstream Windows availability](https://wiki.cemu.info/wiki/Performance_Guide) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Upstream macOS availability](https://wiki.cemu.info/wiki/Performance_Guide) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
- [Cemu project performance guide](https://wiki.cemu.info/wiki/Performance_Guide) (First party; desktop OS availability; reviewed 2026-12-28 UTC)
- [Cemu release-channel compromise analysis](https://securitylabs.datadoghq.com/articles/backdoored-cemu-release-teampcp-supply-chain-campaign/) (Third party; May 2026 upstream release compromise; outside current six-month story window; reviewed 2026-12-28 UTC)
