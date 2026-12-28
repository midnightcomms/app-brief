---
title: Mousam
slug: mousam
category: utilities
summary: GNOME weather application using Open-Meteo forecasts without an account.
vendor: Amit Chaudhary
website: https://amit9838.github.io/mousam/
chart_aliases:
- source_type: linux
  source_id: io.github.amit9838.mousam
  name: Mousam
  identity_source: https://flathub.org/apps/io.github.amit9838.mousam
  corroboration_source: https://github.com/flathub/io.github.amit9838.mousam/blob/master/io.github.amit9838.mousam.json
  scope_note: Exact Flathub io.github.amit9838.mousam desktop Flatpak. Other channels require a separate endpoint
    review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact Flathub io.github.amit9838.mousam desktop Flatpak; other Linux packaging may use different paths.
  source: https://flathub.org/apps/io.github.amit9838.mousam
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: python3
      role: Python interpreter running the exact Mousam script
      source: https://github.com/amit9838/mousam/blob/master/src/mousam.in
      source_party: first-party
      command_line_marker: /app/bin/mousam
      require_marker: true
    - value: mousam
      role: Flatpak command and launcher script name; context only
      source: https://github.com/flathub/io.github.amit9838.mousam/blob/master/io.github.amit9838.mousam.json
      source_party: third-party
      detect: false
    paths:
    - value: /app/bin/mousam
      role: Upstream Meson rule installs script into bindir under Flatpak /app prefix; marker context
      source: https://github.com/flathub/io.github.amit9838.mousam/blob/master/io.github.amit9838.mousam.json
      source_party: third-party
      detect: false
    - value: ~/.var/app/io.github.amit9838.mousam/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Mousam

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Mousam). The reviewed NVD search returned no exact current CPE for Mousam scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[Mousam](https://amit9838.github.io/mousam/) displays current conditions, hourly and seven-day forecasts, air quality, and weather graphs. The [Flathub listing](https://flathub.org/apps/io.github.amit9838.mousam) says its data comes from Open-Meteo without account registration. The exact package builds a Python/GTK app; it is distinct from the Open-Meteo service itself.

## Operating system support

This card covers the **Linux** Flathub package `io.github.amit9838.mousam`. [The listing](https://flathub.org/apps/io.github.amit9838.mousam) and [manifest](https://github.com/flathub/io.github.amit9838.mousam/blob/master/io.github.amit9838.mousam.json) establish the package and delivery channel. Additional native operating systems were not verified for this exact product review.

## Endpoint footprint

The manifest declares `command: mousam`; the [upstream Meson rule](https://github.com/amit9838/mousam/blob/master/src/meson.build) installs `mousam` to Flatpak bindir `/app/bin`, and its [launcher](https://github.com/amit9838/mousam/blob/master/src/mousam.in) uses Python. Use the script path as a command-line marker on the `python3` process to avoid a broad interpreter match. The per-user Flatpak data directory is context only; confirm the installed ref, remote, commit, and executable path before attributing a process hit.

## Network telemetry

Shared network access supports Open-Meteo weather retrieval. Location queries can reveal city or coordinates, but no exact service hostname was confirmed from the package build; inspect process-linked DNS and the configured locations rather than assume all Open-Meteo traffic means Mousam.

## Signing certificates

No Linux executable leaf certificate or product-specific signer subject was verified for this Flatpak. The [manifest](https://github.com/flathub/io.github.amit9838.mousam/blob/master/io.github.amit9838.mousam.json) establishes a package source and build rule, not a code-signing leaf. Confirm the configured Flatpak remote and installed commit for package provenance.

## Company and iconography

The Flathub listing credits Amit Chaudhary and the project page is hosted under that developer’s account. No incorporated publisher, founding year, or country was verified. The application uses a weather/cloud icon on its GNOME-style listing.

## Analyst notes

Network requests are feature-driven and may be absent offline. Confirm the Flatpak ref plus the Python script marker before attributing weather-service traffic.

## TPRM intake considerations

**Potential risk.** Saved locations and weather lookups can expose home, office, or travel patterns to a forecast provider.

**Questions and evidence to request.** Determine stored-location precision, provider/data-processing terms, retention, account absence, proxy policy, network allowlist, and package update owner.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article published in the six months before this review was verified. This is a research coverage statement, not a safety guarantee.

## Sources

- [Publisher or project page](https://amit9838.github.io/mousam/) (First party; function and publisher identity; reviewed 2026-12-28 UTC)
- [Exact Flathub listing](https://flathub.org/apps/io.github.amit9838.mousam) (Third party; package identity, icon, summary, and delivery channel; reviewed 2026-12-28 UTC)
- [Exact Flathub manifest](https://github.com/flathub/io.github.amit9838.mousam/blob/master/io.github.amit9838.mousam.json) (Third party; launch command, install rules, permissions, and source version; reviewed 2026-12-28 UTC)
- [Upstream source or project documentation](https://github.com/amit9838/mousam/blob/master/src/meson.build) (First party; implementation and product scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; /app prefix and per-app data directory; reviewed 2026-12-28 UTC)
- [Upstream Python launcher](https://github.com/amit9838/mousam/blob/master/src/mousam.in) (First party; interpreter and application entry point; reviewed 2026-12-28 UTC)
