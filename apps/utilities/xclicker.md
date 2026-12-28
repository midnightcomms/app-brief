---
title: XClicker
slug: xclicker
category: utilities
summary: X11 desktop auto clicker with configurable click timing and hotkeys.
vendor: Elliot (Robiot)
website: https://github.com/robiot/xclicker
chart_aliases:
- source_type: linux
  source_id: xyz.xclicker.xclicker
  name: XClicker
  identity_source: https://flathub.org/apps/xyz.xclicker.xclicker
  corroboration_source: https://github.com/flathub/xyz.xclicker.xclicker/blob/master/xyz.xclicker.xclicker.yml
  scope_note: Exact Flathub xyz.xclicker.xclicker desktop Flatpak. Other channels require a separate endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact Flathub xyz.xclicker.xclicker desktop Flatpak; other Linux packaging may use different paths.
  source: https://flathub.org/apps/xyz.xclicker.xclicker
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: xclicker
      role: Exact Flatpak launch command and installed native executable
      source: https://github.com/flathub/xyz.xclicker.xclicker/blob/master/xyz.xclicker.xclicker.yml
      source_party: third-party
    paths:
    - value: /app/bin/xclicker
      role: Manifest explicitly installs src/xclicker into this image path
      source: https://github.com/flathub/xyz.xclicker.xclicker/blob/master/xyz.xclicker.xclicker.yml
      source_party: third-party
    - value: ~/.var/app/xyz.xclicker.xclicker/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# XClicker

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=XClicker). The reviewed NVD search returned no exact current CPE for XClicker scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[XClicker](https://github.com/robiot/xclicker) automates pointer clicks on X11 desktops with timing, click type, and repeat controls. The [Flathub manifest](https://github.com/flathub/xyz.xclicker.xclicker/blob/master/xyz.xclicker.xclicker.yml) packages the upstream Meson project and declares only X11 display access, shared IPC, and PulseAudio. It is an automation utility; its presence does not itself imply abuse.

## Operating system support

This card covers the **Linux** Flathub package `xyz.xclicker.xclicker`. [The listing](https://flathub.org/apps/xyz.xclicker.xclicker) and [manifest](https://github.com/flathub/xyz.xclicker.xclicker/blob/master/xyz.xclicker.xclicker.yml) establish the package and delivery channel. Additional native operating systems were not verified for this exact product review.

## Endpoint footprint

The exact manifest declares `command: xclicker` and explicitly installs `src/xclicker` as `/app/bin/xclicker`. Look for the image name together with that Flatpak path or the `xyz.xclicker.xclicker` ref; `xclicker` alone is a weak selector. The per-user Flatpak data directory is context only; confirm the installed ref, remote, commit, and executable path before attributing a process hit.

## Network telemetry

The reviewed Flatpak manifest has no `--share=network` permission. Routine network telemetry is therefore not an expected attribution signal for this package; permissions can be changed by local overrides.

## Signing certificates

No Linux executable leaf certificate or product-specific signer subject was verified for this Flatpak. The [manifest](https://github.com/flathub/xyz.xclicker.xclicker/blob/master/xyz.xclicker.xclicker.yml) establishes a package source and build rule, not a code-signing leaf. Confirm the configured Flatpak remote and installed commit for package provenance.

## Company and iconography

The upstream repository credits Elliot (Robiot); no incorporated publisher, founding year, or country was verified. The Flathub icon is a mouse-pointer/click graphic. The icon identifies a product listing, not an installed application.

## Analyst notes

Correlate automated clicking with the user session and approved testing or accessibility workflows. Inspect process command line and the installed Flatpak ref before classifying activity.

## TPRM intake considerations

**Potential risk.** An automated clicker can drive repetitive user-interface actions and may bypass workflow intent or trigger unintended transactions.

**Questions and evidence to request.** Identify the approved use case, permitted applications, user access, hotkey configuration, test environment, and whether automation logs or session recordings are retained.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article published in the six months before this review was verified. This is a research coverage statement, not a safety guarantee.

## Sources

- [Publisher or project page](https://github.com/robiot/xclicker) (First party; function and publisher identity; reviewed 2026-12-28 UTC)
- [Exact Flathub listing](https://flathub.org/apps/xyz.xclicker.xclicker) (Third party; package identity, icon, summary, and delivery channel; reviewed 2026-12-28 UTC)
- [Exact Flathub manifest](https://github.com/flathub/xyz.xclicker.xclicker/blob/master/xyz.xclicker.xclicker.yml) (Third party; launch command, install rules, permissions, and source version; reviewed 2026-12-28 UTC)
- [Upstream source or project documentation](https://github.com/robiot/xclicker) (First party; implementation and product scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; /app prefix and per-app data directory; reviewed 2026-12-28 UTC)
