---
title: Waywallen
slug: waywallen
category: personalization
summary: Dynamic Linux wallpaper manager with daemon, UI, display integrations, and plugins.
vendor: waywallen contributors
website: https://github.com/waywallen/waywallen
chart_aliases:
- source_type: linux
  source_id: org.waywallen.waywallen
  name: waywallen
  identity_source: https://flathub.org/apps/org.waywallen.waywallen
  corroboration_source: https://github.com/flathub/org.waywallen.waywallen/blob/master/org.waywallen.waywallen.yml
  scope_note: Exact Flathub org.waywallen.waywallen desktop Flatpak. Other channels require a separate endpoint
    review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact Flathub org.waywallen.waywallen desktop Flatpak; other Linux packaging may use different paths.
  source: https://flathub.org/apps/org.waywallen.waywallen
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: waywallen
      role: Exact Flatpak command and installed wallpaper daemon
      source: https://github.com/flathub/org.waywallen.waywallen/blob/master/org.waywallen.waywallen.yml
      source_party: third-party
    - value: waywallen-ui
      role: Installed graphical UI companion
      source: https://github.com/flathub/org.waywallen.waywallen/blob/master/org.waywallen.waywallen.yml
      source_party: third-party
    - value: waywallen-image-renderer
      role: Image plugin renderer; contextual child process
      source: https://github.com/flathub/org.waywallen.waywallen/blob/master/org.waywallen.waywallen.yml
      source_party: third-party
      detect: false
    - value: waywallen-video-renderer
      role: Video plugin renderer; contextual child process
      source: https://github.com/flathub/org.waywallen.waywallen/blob/master/org.waywallen.waywallen.yml
      source_party: third-party
      detect: false
    paths:
    - value: /app/bin/waywallen
      role: Upstream Lito install tree under manifest --prefix /app
      source: https://github.com/waywallen/waywallen/blob/main/BUILD.md
      source_party: first-party
    - value: /app/bin/waywallen-ui
      role: Upstream Lito install tree under manifest --prefix /app
      source: https://github.com/waywallen/waywallen/blob/main/BUILD.md
      source_party: first-party
    - value: /app/share/waywallen/plugins/
      role: Plugin install root; context only
      source: https://github.com/waywallen/waywallen/blob/main/BUILD.md
      source_party: first-party
      detect: false
    - value: ~/.var/app/org.waywallen.waywallen/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Waywallen

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=waywallen). The reviewed NVD search returned no exact current CPE for Waywallen scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[Waywallen](https://github.com/waywallen/waywallen) manages dynamic wallpapers across Linux displays. The upstream [build documentation](https://github.com/waywallen/waywallen/blob/main/BUILD.md) describes a Rust daemon, separate UI, renderer bridge, and plugins for image/video and online sources; the [Flatpak manifest](https://github.com/flathub/org.waywallen.waywallen/blob/master/org.waywallen.waywallen.yml) installs the Lito build under `/app`. Third-party plugins can be added from ZIP packages, creating a separate code provenance question.

## Operating system support

This card covers the **Linux** Flathub package `org.waywallen.waywallen`. [The listing](https://flathub.org/apps/org.waywallen.waywallen) and [manifest](https://github.com/flathub/org.waywallen.waywallen/blob/master/org.waywallen.waywallen.yml) establish the package and delivery channel. Additional native operating systems were not verified for this exact product review.

## Endpoint footprint

The manifest runs `lito install --profile flatpak --prefix /app` and declares `command: waywallen`. Upstream build docs list installed `bin/waywallen` and `bin/waywallen-ui`, yielding `/app/bin/waywallen` and `/app/bin/waywallen-ui`; plugin renderers are installed deeper in the plugin tree and should be correlated as children or context rather than standalone presence rules. The per-user Flatpak data directory is context only; confirm the installed ref, remote, commit, and executable path before attributing a process hit.

## Network telemetry

The Flatpak shares network access for plugin sources and online wallpaper discovery; it also has read access to Pictures, Videos, and several Steam folders. Destinations depend on installed plugins and user-selected sources. Do not use Wallhaven, Sketchfab, or Pixiv domains alone to infer Waywallen installation.

## Signing certificates

No Linux executable leaf certificate or product-specific signer subject was verified for this Flatpak. The [manifest](https://github.com/flathub/org.waywallen.waywallen/blob/master/org.waywallen.waywallen.yml) establishes a package source and build rule, not a code-signing leaf. Confirm the configured Flatpak remote and installed commit for package provenance.

## Company and iconography

Waywallen is a contributor-led project credited to hypengw on Flathub. No incorporated publisher, founding year, or country was verified. Its branded W/landscape icon appears in the upstream repository and Flathub listing.

## Analyst notes

The UI may close while the daemon remains running. Verify daemon, UI, plugin list, Flatpak ref, and any display backend before explaining a moving wallpaper or remote image fetch.

## TPRM intake considerations

**Potential risk.** Plugins execute with user privileges and can consume local media, Steam assets, GPU resources, and network data. Remote wallpaper downloads and plugin updates widen supply-chain exposure.

**Questions and evidence to request.** Request approved plugins and sources, plugin review/update process, media and Steam folder access, desktop performance budget, network/proxy controls, and rollback procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article published in the six months before this review was verified. This is a research coverage statement, not a safety guarantee.

## Sources

- [Publisher or project page](https://github.com/waywallen/waywallen) (First party; function and publisher identity; reviewed 2026-12-28 UTC)
- [Exact Flathub listing](https://flathub.org/apps/org.waywallen.waywallen) (Third party; package identity, icon, summary, and delivery channel; reviewed 2026-12-28 UTC)
- [Exact Flathub manifest](https://github.com/flathub/org.waywallen.waywallen/blob/master/org.waywallen.waywallen.yml) (Third party; launch command, install rules, permissions, and source version; reviewed 2026-12-28 UTC)
- [Upstream source or project documentation](https://github.com/waywallen/waywallen/blob/main/BUILD.md) (First party; implementation and product scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; /app prefix and per-app data directory; reviewed 2026-12-28 UTC)
- [Upstream project README](https://github.com/waywallen/waywallen/blob/main/README.md) (First party; daemon, UI, plugin, and Flatpak behavior; reviewed 2026-12-28 UTC)
