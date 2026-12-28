---
title: Solaar
slug: solaar
category: utilities
summary: Linux configuration and pairing manager for Logitech wireless peripherals.
vendor: pwr-Solaar community
website: https://pwr-solaar.github.io/Solaar/
chart_aliases:
- source_type: linux
  source_id: io.github.pwr_solaar.solaar
  name: Solaar
  identity_source: https://flathub.org/apps/io.github.pwr_solaar.solaar
  corroboration_source: https://github.com/flathub/io.github.pwr_solaar.solaar/blob/master/io.github.pwr_solaar.solaar.yaml
  scope_note: Exact Flathub io.github.pwr_solaar.solaar desktop Flatpak. Other channels require a separate endpoint
    review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact Flathub io.github.pwr_solaar.solaar desktop Flatpak; other Linux packaging may use different paths.
  source: https://flathub.org/apps/io.github.pwr_solaar.solaar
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
      role: Python interpreter running the exact Solaar entry script
      source: https://github.com/flathub/io.github.pwr_solaar.solaar/blob/master/io.github.pwr_solaar.solaar.yaml
      source_party: third-party
      command_line_marker: /app/bin/solaar
      require_marker: true
    - value: solaar
      role: Flatpak launch command and Python script name; context only
      source: https://github.com/flathub/io.github.pwr_solaar.solaar/blob/master/io.github.pwr_solaar.solaar.yaml
      source_party: third-party
      detect: false
    paths:
    - value: /app/bin/solaar
      role: Manifest installs setup.py package with --prefix=/app and rewrites script shebang; marker context
      source: https://github.com/flathub/io.github.pwr_solaar.solaar/blob/master/io.github.pwr_solaar.solaar.yaml
      source_party: third-party
      detect: false
    - value: ~/.var/app/io.github.pwr_solaar.solaar/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Solaar

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Solaar). The reviewed NVD search returned no exact current CPE for Solaar scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[Solaar](https://pwr-solaar.github.io/Solaar/) pairs and configures supported Logitech receivers, keyboards, mice, and trackpads on Linux. The [Flathub manifest](https://github.com/flathub/io.github.pwr_solaar.solaar/blob/master/io.github.pwr_solaar.solaar.yaml) installs the upstream Python package, grants device access, and rewrites the installed `solaar` script shebang to Python 3. It does not manage unrelated peripheral brands.

## Operating system support

This card covers the **Linux** Flathub package `io.github.pwr_solaar.solaar`. [The listing](https://flathub.org/apps/io.github.pwr_solaar.solaar) and [manifest](https://github.com/flathub/io.github.pwr_solaar.solaar/blob/master/io.github.pwr_solaar.solaar.yaml) establish the package and delivery channel. Additional native operating systems were not verified for this exact product review.

## Endpoint footprint

The package runs `python3 setup.py install --prefix=/app --root=/` and then edits `$FLATPAK_DEST/bin/solaar`; this is direct evidence for `/app/bin/solaar`. Because the entry point is Python, use a `python3` process with `/app/bin/solaar` in the command line, and verify the Flatpak ref. A `solaar` command string alone can name the script but need not be the interpreter image. The per-user Flatpak data directory is context only; confirm the installed ref, remote, commit, and executable path before attributing a process hit.

## Network telemetry

The reviewed Flatpak manifest has device, desktop, and D-Bus permissions but no shared network permission. Expected observations center on local USB, Bluetooth, HID, and UPower interactions rather than product-specific network destinations.

## Signing certificates

No Linux executable leaf certificate or product-specific signer subject was verified for this Flatpak. The [manifest](https://github.com/flathub/io.github.pwr_solaar.solaar/blob/master/io.github.pwr_solaar.solaar.yaml) establishes a package source and build rule, not a code-signing leaf. Confirm the configured Flatpak remote and installed commit for package provenance.

## Company and iconography

Solaar is community maintained under the pwr-Solaar project and is separate from Logitech’s official corporate software. No Solaar legal entity, founding year, or country was verified. Its sun-like Solaar icon appears in the upstream project and Flathub entry.

## Analyst notes

Distinguish Solaar from Logitech Options and from raw USB receiver device presence. Hardware detection can occur without an interactive Solaar window.

## TPRM intake considerations

**Potential risk.** Pairing or reconfiguration of input devices can change trusted receiver relationships, device behavior, and input availability.

**Questions and evidence to request.** List approved device models and receivers, pairing authority, USB/HID permissions, firmware update process, configuration backup, input-device support ownership, and package remote/update cadence.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article published in the six months before this review was verified. This is a research coverage statement, not a safety guarantee.

## Sources

- [Publisher or project page](https://pwr-solaar.github.io/Solaar/) (First party; function and publisher identity; reviewed 2026-12-28 UTC)
- [Exact Flathub listing](https://flathub.org/apps/io.github.pwr_solaar.solaar) (Third party; package identity, icon, summary, and delivery channel; reviewed 2026-12-28 UTC)
- [Exact Flathub manifest](https://github.com/flathub/io.github.pwr_solaar.solaar/blob/master/io.github.pwr_solaar.solaar.yaml) (Third party; launch command, install rules, permissions, and source version; reviewed 2026-12-28 UTC)
- [Upstream source or project documentation](https://github.com/pwr-Solaar/Solaar/blob/master/setup.py) (First party; implementation and product scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; /app prefix and per-app data directory; reviewed 2026-12-28 UTC)
