---
title: Blanket
slug: blanket
category: music
summary: GNOME ambient-sound player with presets, custom sounds, and MPRIS integration.
vendor: Rafael Mardojai CM
website: https://apps.gnome.org/Blanket/
chart_aliases:
- source_type: linux
  source_id: com.rafaelmardojai.Blanket
  name: Blanket
  identity_source: https://flathub.org/apps/com.rafaelmardojai.Blanket
  corroboration_source: https://github.com/flathub/com.rafaelmardojai.Blanket/blob/master/com.rafaelmardojai.Blanket.json
  scope_note: Exact Flathub com.rafaelmardojai.Blanket desktop Flatpak. Other channels require a separate endpoint
    review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact Flathub com.rafaelmardojai.Blanket desktop Flatpak; other Linux packaging may use different paths.
  source: https://flathub.org/apps/com.rafaelmardojai.Blanket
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
      role: Python interpreter for the packaged Blanket launch script
      source: https://github.com/rafaelmardojai/blanket/blob/master/blanket/blanket.in
      source_party: first-party
      command_line_marker: /app/bin/blanket
      require_marker: true
    - value: blanket
      role: Flatpak launch command and Python script filename; context only
      source: https://github.com/flathub/com.rafaelmardojai.Blanket/blob/master/com.rafaelmardojai.Blanket.json
      source_party: third-party
      detect: false
    paths:
    - value: /app/bin/blanket
      role: Meson installs the Python entry script to bindir under the Flatpak /app prefix; marker context
      source: https://github.com/flathub/com.rafaelmardojai.Blanket/blob/master/com.rafaelmardojai.Blanket.json
      source_party: third-party
      detect: false
    - value: ~/.var/app/com.rafaelmardojai.Blanket/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Blanket

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Blanket). The reviewed NVD search returned no exact current CPE for Blanket scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[Blanket](https://apps.gnome.org/Blanket/) plays ambient sounds for focus or rest, with saved presets, user-provided sounds, optional background start, and MPRIS controls. The [Flathub manifest](https://github.com/flathub/com.rafaelmardojai.Blanket/blob/master/com.rafaelmardojai.Blanket.json) builds the upstream Meson/Python app; the launcher is a script, so a generic `python3` image needs a path marker.

## Operating system support

This card covers the **Linux** Flathub package `com.rafaelmardojai.Blanket`. [The listing](https://flathub.org/apps/com.rafaelmardojai.Blanket) and [manifest](https://github.com/flathub/com.rafaelmardojai.Blanket/blob/master/com.rafaelmardojai.Blanket.json) establish the package and delivery channel. Additional native operating systems were not verified for this exact product review.

## Endpoint footprint

The package command is `blanket`. Its [Meson rule](https://github.com/rafaelmardojai/blanket/blob/master/blanket/meson.build) installs the generated entry script into the Flatpak bindir, `/app/bin/blanket`; the [script template](https://github.com/rafaelmardojai/blanket/blob/master/blanket/blanket.in) uses a Python shebang. Hunt for a Python process with that exact script path in its command line, not every `python3` process. The per-user Flatpak data directory is context only; confirm the installed ref, remote, commit, and executable path before attributing a process hit.

## Network telemetry

The exact Flatpak manifest has no shared network permission. Playback uses local packaged or user-added audio and PulseAudio; network traffic is not an expected package indicator absent local permission overrides.

## Signing certificates

No Linux executable leaf certificate or product-specific signer subject was verified for this Flatpak. The [manifest](https://github.com/flathub/com.rafaelmardojai.Blanket/blob/master/com.rafaelmardojai.Blanket.json) establishes a package source and build rule, not a code-signing leaf. Confirm the configured Flatpak remote and installed commit for package provenance.

## Company and iconography

The project credits Rafael Mardojai CM on Flathub and GNOME Apps. No separate incorporated publisher, founding year, or country was verified. Its blanket/wave icon is available on the GNOME and Flathub product pages.

## Analyst notes

Custom sounds may be business content or third-party media. A Python process is too generic for product attribution without the script marker and package ref.

## TPRM intake considerations

**Potential risk.** Locally added audio files can contain untrusted content or licensing concerns, and background playback may affect user attention or endpoint resource use.

**Questions and evidence to request.** Confirm custom-sound sources, local storage, content licensing, user controls for background start, desktop audio policy, and package update ownership.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article published in the six months before this review was verified. This is a research coverage statement, not a safety guarantee.

## Sources

- [Publisher or project page](https://apps.gnome.org/Blanket/) (Third party; function and publisher identity; reviewed 2026-12-28 UTC)
- [Exact Flathub listing](https://flathub.org/apps/com.rafaelmardojai.Blanket) (Third party; package identity, icon, summary, and delivery channel; reviewed 2026-12-28 UTC)
- [Exact Flathub manifest](https://github.com/flathub/com.rafaelmardojai.Blanket/blob/master/com.rafaelmardojai.Blanket.json) (Third party; launch command, install rules, permissions, and source version; reviewed 2026-12-28 UTC)
- [Upstream source or project documentation](https://github.com/rafaelmardojai/blanket/blob/master/blanket/meson.build) (First party; implementation and product scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; /app prefix and per-app data directory; reviewed 2026-12-28 UTC)
- [Upstream Python launcher](https://github.com/rafaelmardojai/blanket/blob/master/blanket/blanket.in) (First party; interpreter and application entry point; reviewed 2026-12-28 UTC)
