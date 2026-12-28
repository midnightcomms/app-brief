---
title: Legacy Launcher
slug: legacy-launcher
category: gaming
summary: Java Edition Minecraft launcher with profile, mod, version, and runtime management.
vendor: Legacy Launcher Team
website: https://llaun.ch/En
chart_aliases:
- source_type: linux
  source_id: ch.tlaun.TL
  name: Legacy Launcher
  identity_source: https://flathub.org/apps/ch.tlaun.TL
  corroboration_source: https://github.com/flathub/ch.tlaun.TL/blob/master/ch.tlaun.TL.yaml
  scope_note: Exact Flathub ch.tlaun.TL desktop Flatpak. Other channels require a separate endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact Flathub ch.tlaun.TL desktop Flatpak; other Linux packaging may use different paths.
  source: https://flathub.org/apps/ch.tlaun.TL
  source_party: third-party
- name: Windows
  scope: Upstream native distribution; this brief does not claim a verified endpoint selector for that channel.
  source: https://llaun.ch/En
  source_party: first-party
- name: macOS
  scope: Upstream native distribution; this brief does not claim a verified endpoint selector for that channel.
  source: https://llaun.ch/En
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: java
      role: Java runtime executing this Flatpak bootstrap JAR
      source: https://github.com/flathub/ch.tlaun.TL/blob/master/ch.tlaun.TL
      source_party: third-party
      command_line_marker: /app/lib/legacy_launcher/bootstrap.jar
      require_marker: true
    - value: ch.tlaun.TL
      role: Flatpak Bash wrapper; context only
      source: https://github.com/flathub/ch.tlaun.TL/blob/master/ch.tlaun.TL.yaml
      source_party: third-party
      detect: false
    paths:
    - value: /app/bin/ch.tlaun.TL
      role: Manifest installs Flatpak Bash wrapper here; context only
      source: https://github.com/flathub/ch.tlaun.TL/blob/master/ch.tlaun.TL.yaml
      source_party: third-party
      detect: false
    - value: /app/lib/legacy_launcher/bootstrap.jar
      role: Manifest stores bootstrap JAR here and wrapper executes it; marker context
      source: https://github.com/flathub/ch.tlaun.TL/blob/master/ch.tlaun.TL.yaml
      source_party: third-party
      detect: false
    - value: ~/.var/app/ch.tlaun.TL/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Legacy Launcher

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Legacy+Launcher). The reviewed NVD search returned no exact current CPE for Legacy Launcher scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[Legacy Launcher](https://llaun.ch/En) starts Minecraft: Java Edition and manages versions, modded profiles, and per-version game folders. The [Flathub manifest](https://github.com/flathub/ch.tlaun.TL/blob/master/ch.tlaun.TL.yaml) bundles Java, installs a bootstrap JAR, and delegates launcher/runtime updates to that bootstrap. The package ID retains the old TL Legacy name after the [official rebrand](https://llaun.ch/en/ex-tl-legacy), so the chart title and package ID intentionally differ.

## Operating system support

This card covers the **Linux** Flathub package `ch.tlaun.TL`. [The listing](https://flathub.org/apps/ch.tlaun.TL) and [manifest](https://github.com/flathub/ch.tlaun.TL/blob/master/ch.tlaun.TL.yaml) establish the package and delivery channel. [Windows](https://llaun.ch/En), [macOS](https://llaun.ch/En) are upstream distribution channels. Their executable paths and signers are outside this Flatpak selector.

## Endpoint footprint

The manifest installs `/app/bin/ch.tlaun.TL` and `/app/lib/legacy_launcher/bootstrap.jar`; the [wrapper](https://github.com/flathub/ch.tlaun.TL/blob/master/ch.tlaun.TL) uses `exec java -jar /app/lib/legacy_launcher/bootstrap.jar` with a target launcher JAR under `/var/data`. Use a Java process with that exact bootstrap JAR command-line marker; a bare `java` rule would be unacceptably broad. Subsequent Minecraft game processes need separate scope. The per-user Flatpak data directory is context only; confirm the installed ref, remote, commit, and executable path before attributing a process hit.

The upstream macOS distribution is separate from this Flatpak; its executable path remains a research gap in this review.

## Network telemetry

The Flatpak shares network access for account login, launcher/game metadata, downloads, and update flows. The manifest also exposes Discord IPC. No single remote hostname was validated as an exclusive installer or runtime selector; distinguish launcher, Minecraft, and mod repository traffic.

## Signing certificates

No Linux executable leaf certificate or product-specific signer subject was verified for this Flatpak. The [manifest](https://github.com/flathub/ch.tlaun.TL/blob/master/ch.tlaun.TL.yaml) establishes a package source and build rule, not a code-signing leaf. Confirm the configured Flatpak remote and installed commit for package provenance.

## Company and iconography

The official site credits the Legacy Launcher Team and documents the TL Legacy rebrand. A legal company, founding year, and country were not verified. Its Minecraft-themed launcher icon is shown on the Flathub and official download pages; it is distinct from Mojang/Microsoft branding.

## Analyst notes

The Flathub page states this package requires a valid paid Minecraft account. Examine bootstrap JAR provenance, target launcher JAR, downloaded game runtime, and user-selected mods separately. Presence does not establish account ownership or license compliance.

## TPRM intake considerations

**Potential risk.** The launcher handles account sessions and downloads game versions, runtimes, and optional mod components. Untrusted mod files and dynamic updates can introduce code and credential exposure.

**Questions and evidence to request.** Confirm official account policy, launcher trust and licensing, approved mod repositories, downloaded runtime provenance, credential storage, Discord integration, update integrity, and ownership of game data.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article published in the six months before this review was verified. This is a research coverage statement, not a safety guarantee.

## Sources

- [Publisher or project page](https://llaun.ch/En) (First party; function and publisher identity; reviewed 2026-12-28 UTC)
- [Exact Flathub listing](https://flathub.org/apps/ch.tlaun.TL) (Third party; package identity, icon, summary, and delivery channel; reviewed 2026-12-28 UTC)
- [Exact Flathub manifest](https://github.com/flathub/ch.tlaun.TL/blob/master/ch.tlaun.TL.yaml) (Third party; launch command, install rules, permissions, and source version; reviewed 2026-12-28 UTC)
- [Upstream source or project documentation](https://docs.llaun.ch/en/system-requirements) (First party; implementation and product scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; /app prefix and per-app data directory; reviewed 2026-12-28 UTC)
- [Exact Flatpak Java wrapper](https://github.com/flathub/ch.tlaun.TL/blob/master/ch.tlaun.TL) (Third party; bootstrap JAR and Java command-line marker; reviewed 2026-12-28 UTC)
- [Official launcher downloads](https://llaun.ch/En) (First party; Windows, macOS, and Linux availability; reviewed 2026-12-28 UTC)
- [Official rebrand history](https://llaun.ch/en/ex-tl-legacy) (First party; TL Legacy renamed Legacy Launcher; reviewed 2026-12-28 UTC)
