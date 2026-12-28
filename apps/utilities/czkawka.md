---
title: Czkawka
slug: czkawka
category: utilities
summary: Local file analysis utility for duplicates, empty folders, similar media, and broken files.
vendor: Rafał Mikrut
website: https://github.com/qarmin/czkawka
chart_aliases:
- source_type: linux
  source_id: com.github.qarmin.czkawka
  name: Czkawka
  identity_source: https://flathub.org/apps/com.github.qarmin.czkawka
  corroboration_source: https://github.com/flathub/com.github.qarmin.czkawka/blob/master/com.github.qarmin.czkawka.yaml
  scope_note: Exact Flathub com.github.qarmin.czkawka Linux desktop package; no other distribution is implied by
    these endpoint selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact com.github.qarmin.czkawka Flathub desktop Flatpak. Other Linux distribution builds can have different
    paths.
  source: https://flathub.org/apps/com.github.qarmin.czkawka
  source_party: third-party
- name: Windows
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://github.com/qarmin/czkawka/releases
  source_party: first-party
- name: macOS
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://github.com/qarmin/czkawka/releases
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: czkawka_gui
      role: Rust GTK GUI binary installed from target/release/czkawka_gui
      source: https://github.com/flathub/com.github.qarmin.czkawka/blob/master/com.github.qarmin.czkawka.yaml
      source_party: third-party
    paths:
    - value: /app/bin/czkawka_gui
      role: Exact Flatpak install command target for this GUI
      source: https://github.com/flathub/com.github.qarmin.czkawka/blob/master/com.github.qarmin.czkawka.yaml
      source_party: third-party
    - value: ~/.var/app/com.github.qarmin.czkawka/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Czkawka

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Czkawka). The reviewed NVD search returned no exact current CPE for Czkawka scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/com.github.qarmin.czkawka) identifies `com.github.qarmin.czkawka` as a Linux desktop package. [Its package manifest](https://github.com/flathub/com.github.qarmin.czkawka/blob/master/com.github.qarmin.czkawka.yaml) supplies the executable build and launch scope. Czkawka indexes and compares local files to find duplicates, similar images and video, empty files or directories, and other cleanup candidates. This ranked Flatpak builds the GTK `czkawka_gui` frontend; the project also ships a separate CLI and newer Krokiet frontend, which must not be conflated with this executable.

## Operating system support

Verified desktop availability for this product: **Linux**, **Windows**, **macOS**. This card's endpoint selectors cover only the Linux Flathub package `com.github.qarmin.czkawka`. The upstream release page lists Windows and macOS binaries, but they are different build channels and are not covered by this Flatpak executable path.

## Endpoint footprint

The package manifest builds `czkawka_gui` with Cargo and installs `./target/release/czkawka_gui` into `/app/bin/`. It also grants `--filesystem=host`, so the frontend can scan broad host files; a process hit does not reveal which folders were scanned or whether any deletion happened.

Reviewed Linux process or launch evidence: `czkawka_gui`. Reviewed package paths: `/app/bin/czkawka_gui`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/com.github.qarmin.czkawka/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

The manifest does not grant `--share=network`. The reviewed GUI is primarily a local file-analysis workflow; do not use project website traffic as a proxy for installation. File access and cleanup actions are more relevant telemetry.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/com.github.qarmin.czkawka/blob/master/com.github.qarmin.czkawka.yaml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

The upstream project and release assets identify Rafał Mikrut as maintainer. The project README points to its own repository and Flathub channel and warns that unrelated download sites are not official. The [Flathub listing](https://flathub.org/apps/com.github.qarmin.czkawka) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** Host filesystem access and duplicate-cleanup actions can expose sensitive filenames or remove needed data if scan targets and deletion options are not controlled.

**Questions and evidence to request.** Document approved scan roots, handling of sensitive folders, deletion review and restore procedures, package provenance, update owner, and whether the separately packaged CLI or Krokiet frontend is also permitted.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No date-verified, product-specific security or malware article from the preceding six months was identified during this review. This is a coverage finding, not a claim that the product is safe.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/com.github.qarmin.czkawka) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/com.github.qarmin.czkawka/blob/master/com.github.qarmin.czkawka.yaml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Publisher product page](https://github.com/qarmin/czkawka) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Upstream Windows availability](https://github.com/qarmin/czkawka/releases) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Upstream macOS availability](https://github.com/qarmin/czkawka/releases) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
- [Upstream project README](https://github.com/qarmin/czkawka/blob/master/README.md) (First party; project scope and official distribution channels; reviewed 2026-12-28 UTC)
