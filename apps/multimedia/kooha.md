---
title: Kooha
slug: kooha
category: multimedia
summary: Linux desktop screen recorder using desktop capture portals and local video output.
vendor: SeaDve / Dave Patrick
website: https://github.com/SeaDve/Kooha
chart_aliases:
- source_type: linux
  source_id: io.github.seadve.Kooha
  name: Kooha
  identity_source: https://flathub.org/apps/io.github.seadve.Kooha
  corroboration_source: https://github.com/SeaDve/Kooha/blob/main/src/meson.build
  scope_note: Exact stable Flathub io.github.seadve.Kooha package. Distribution and other release channels need
    separate endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact io.github.seadve.Kooha Flathub desktop Flatpak; other packaging can use different executable paths.
  source: https://flathub.org/apps/io.github.seadve.Kooha
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: kooha
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/io.github.seadve.Kooha/blob/master/io.github.seadve.Kooha.json
      source_party: third-party
    paths:
    - value: /app/bin/kooha
      role: Upstream Meson installs its Rust cargo target into bindir
      source: https://github.com/SeaDve/Kooha/blob/main/src/meson.build
      source_party: first-party
    - value: ~/.var/app/io.github.seadve.Kooha/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Kooha

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kooha). The reviewed NVD search returned no exact current CPE for Kooha scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/io.github.seadve.Kooha) and [exact package manifest](https://github.com/flathub/io.github.seadve.Kooha/blob/master/io.github.seadve.Kooha.json) establish the Linux desktop product identity. Kooha is a simple GNOME-oriented screen recorder with controls for capturing a screen or area and saving a local video. The Flathub build is `io.github.seadve.Kooha`, distinct from desktop portal services that mediate capture. Recording can include visible application windows, notifications, and optionally audio.

## Operating system support

This card covers the **Linux** desktop Flatpak `io.github.seadve.Kooha`. The [package listing](https://flathub.org/apps/io.github.seadve.Kooha) and [manifest](https://github.com/flathub/io.github.seadve.Kooha/blob/master/io.github.seadve.Kooha.json) establish that OS and channel. Other Linux distribution builds may differ. Native Windows and macOS endpoint indicators were not verified for this exact package and are not claimed here.

## Endpoint footprint

The current exact manifest declares `io.github.seadve.Kooha`, command `kooha`, a Meson build of the upstream Rust application, and permissions for graphics, audio, Wayland, and the Videos directory. The expected package image is `/app/bin/kooha`; verify the installed Flatpak ref and process path. The shared PipeWire and desktop portal processes are context rather than Kooha selectors. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/io.github.seadve.Kooha/`; that folder is context rather than an executable indicator.

## Network telemetry

The reviewed manifest does not request shared network access, and recording output is local by default. A user may later upload the resulting video with another app; that transfer is not Kooha network telemetry. No exclusive Kooha endpoint was established.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/io.github.seadve.Kooha/blob/master/io.github.seadve.Kooha.json) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

SeaDve/Dave Patrick is credited by the Flathub and upstream project pages. The Kooha camera/record icon and screenshots are visible on Flathub. A separately incorporated publisher, founding year, and country were not verified.

## Analyst notes

Use the exact Flatpak ID `io.github.seadve.Kooha` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** Screen capture can collect passwords, private messages, customer data, and meeting content. Microphone or system-audio capture and broad screen selection increase data exposure.

**Questions and evidence to request.** Confirm approved recording use, consent and notification rules, capture scope, audio permissions, storage location, retention and deletion, upload controls, package source, and patch ownership.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://github.com/SeaDve/Kooha) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/io.github.seadve.Kooha) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/io.github.seadve.Kooha/blob/master/io.github.seadve.Kooha.json) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/SeaDve/Kooha) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/SeaDve/Kooha/blob/main/src/meson.build) (First party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
