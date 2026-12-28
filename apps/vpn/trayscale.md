---
title: Trayscale
slug: trayscale
category: vpn
summary: Unofficial graphical control client for a locally running Tailscale daemon.
vendor: DeedleFake
website: https://github.com/DeedleFake/trayscale
chart_aliases:
- source_type: linux
  source_id: dev.deedles.Trayscale
  name: Trayscale
  identity_source: https://flathub.org/apps/dev.deedles.Trayscale
  corroboration_source: https://github.com/flathub/dev.deedles.Trayscale/blob/master/dev.deedles.Trayscale.yml
  scope_note: Exact Flathub dev.deedles.Trayscale desktop Flatpak. Other channels require a separate endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact Flathub dev.deedles.Trayscale desktop Flatpak; other Linux packaging may use different paths.
  source: https://flathub.org/apps/dev.deedles.Trayscale
  source_party: third-party
- name: macOS
  scope: Upstream macOS build is explicitly unmaintained and untested; no Mac endpoint selector reviewed here.
  source: https://github.com/DeedleFake/trayscale/blob/master/README.md
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: trayscale
      role: Exact Flatpak command and installed Go GUI binary
      source: https://github.com/flathub/dev.deedles.Trayscale/blob/master/dev.deedles.Trayscale.yml
      source_party: third-party
    paths:
    - value: /app/bin/trayscale
      role: Manifest calls upstream dist.sh install with FLATPAK_DEST=/app; script installs trayscale in bin
      source: https://github.com/DeedleFake/trayscale/blob/master/dist.sh
      source_party: first-party
    - value: ~/.var/app/dev.deedles.Trayscale/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Trayscale

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trayscale). The reviewed NVD search returned no exact current CPE for Trayscale scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[Trayscale](https://github.com/DeedleFake/trayscale) is an unofficial GUI that controls the separate Tailscale daemon through its local interface. The [Flatpak manifest](https://github.com/flathub/dev.deedles.Trayscale/blob/master/dev.deedles.Trayscale.yml) grants read access to `/run/tailscale` and network access; it does not itself establish that Tailscale is installed, enrolled, or connected.

## Operating system support

This card covers the **Linux** Flathub package `dev.deedles.Trayscale`. [The listing](https://flathub.org/apps/dev.deedles.Trayscale) and [manifest](https://github.com/flathub/dev.deedles.Trayscale/blob/master/dev.deedles.Trayscale.yml) establish the package and delivery channel.  [macOS](https://github.com/DeedleFake/trayscale/blob/master/README.md) is also an upstream-supported desktop/server distribution, but its executable and path are not an active detector here.

## Endpoint footprint

The manifest declares `command: trayscale` and calls `./dist.sh install "$FLATPAK_DEST"`. The [upstream installer](https://github.com/DeedleFake/trayscale/blob/master/dist.sh) places the built Go binary into that destination’s `bin`, yielding `/app/bin/trayscale`. Check for the daemon and its socket separately. The per-user Flatpak data directory is context only; confirm the installed ref, remote, commit, and executable path before attributing a process hit.

The upstream macOS build is separate from this Linux Flatpak; its executable path remains a research gap in this review.

## Network telemetry

The GUI can request state and configuration from the local Tailscale daemon and has shared network permission. Tailnet traffic is usually attributable to `tailscaled`, not this GUI; no remote service domain is an exclusive Trayscale installation selector.

## Signing certificates

No Linux executable leaf certificate or product-specific signer subject was verified for this Flatpak. The [manifest](https://github.com/flathub/dev.deedles.Trayscale/blob/master/dev.deedles.Trayscale.yml) establishes a package source and build rule, not a code-signing leaf. Confirm the configured Flatpak remote and installed commit for package provenance.

## Company and iconography

Trayscale is credited to DeedleFake and published as source code; it is not the official Tailscale client. No separate legal publisher, founding year, or country was verified. Its triangular/tray style Flathub icon should not be confused with Tailscale’s brand.

## Analyst notes

Do not infer VPN connectivity from GUI presence. Confirm `tailscaled` state, tailnet identity, policy, and route configuration before drawing access conclusions.

## TPRM intake considerations

**Potential risk.** The GUI can change daemon settings and expose peer or tailnet metadata to a local user; a mistaken trust in unofficial tooling can confuse support ownership.

**Questions and evidence to request.** Determine the approved Tailscale tenancy, who can alter routes or exit nodes, local socket access, endpoint enrollment, update owner, remote support path, audit logs, and responsibility split between this GUI and the daemon.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article published in the six months before this review was verified. This is a research coverage statement, not a safety guarantee.

## Sources

- [Publisher or project page](https://github.com/DeedleFake/trayscale) (First party; function and publisher identity; reviewed 2026-12-28 UTC)
- [Exact Flathub listing](https://flathub.org/apps/dev.deedles.Trayscale) (Third party; package identity, icon, summary, and delivery channel; reviewed 2026-12-28 UTC)
- [Exact Flathub manifest](https://github.com/flathub/dev.deedles.Trayscale/blob/master/dev.deedles.Trayscale.yml) (Third party; launch command, install rules, permissions, and source version; reviewed 2026-12-28 UTC)
- [Upstream source or project documentation](https://github.com/DeedleFake/trayscale/blob/master/dist.sh) (First party; implementation and product scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; /app prefix and per-app data directory; reviewed 2026-12-28 UTC)
- [Upstream install script](https://github.com/DeedleFake/trayscale/blob/master/dist.sh) (First party; binary installation into bin directory; reviewed 2026-12-28 UTC)
- [Upstream macOS support caveat](https://github.com/DeedleFake/trayscale/blob/master/README.md) (First party; Mac installation instructions and maintenance caveat; reviewed 2026-12-28 UTC)
