---
title: Space Cadet Pinball
slug: space-cadet-pinball
category: gaming
summary: Linux engine recreating the classic Space Cadet Pinball game.
vendor: Andrey Muzychenko
website: https://github.com/k4zmu2a/SpaceCadetPinball
chart_aliases:
- source_type: linux
  source_id: com.github.k4zmu2a.spacecadetpinball
  name: Space Cadet Pinball
  identity_source: https://flathub.org/apps/com.github.k4zmu2a.spacecadetpinball
  corroboration_source: https://github.com/flathub/com.github.k4zmu2a.spacecadetpinball/blob/master/com.github.k4zmu2a.spacecadetpinball.yml
  scope_note: Exact Flathub com.github.k4zmu2a.spacecadetpinball desktop Flatpak. Other channels require a separate
    endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact Flathub com.github.k4zmu2a.spacecadetpinball desktop Flatpak; other Linux packaging may use different
    paths.
  source: https://flathub.org/apps/com.github.k4zmu2a.spacecadetpinball
  source_party: third-party
- name: Windows
  scope: Upstream Windows source build; exact executable path is not covered by this Flatpak.
  source: https://github.com/k4zmu2a/SpaceCadetPinball/blob/master/README.md
  source_party: first-party
- name: macOS
  scope: Upstream macOS build; exact bundle executable path is not covered by this Flatpak.
  source: https://github.com/k4zmu2a/SpaceCadetPinball/blob/master/README.md
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: SpaceCadetPinball
      role: Exact Flatpak command and installed game engine
      source: https://github.com/flathub/com.github.k4zmu2a.spacecadetpinball/blob/master/com.github.k4zmu2a.spacecadetpinball.yml
      source_party: third-party
    paths:
    - value: /app/bin/SpaceCadetPinball
      role: Manifest post-install copies native engine here
      source: https://github.com/flathub/com.github.k4zmu2a.spacecadetpinball/blob/master/com.github.k4zmu2a.spacecadetpinball.yml
      source_party: third-party
    - value: ~/.var/app/com.github.k4zmu2a.spacecadetpinball/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Space Cadet Pinball

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Space+Cadet+Pinball). The reviewed NVD search returned no exact current CPE for Space Cadet Pinball scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

The [upstream project](https://github.com/k4zmu2a/SpaceCadetPinball) reimplements the engine for the Space Cadet Pinball game. The [Flathub package](https://flathub.org/apps/com.github.k4zmu2a.spacecadetpinball) builds that engine and adds the game assets through a separate extra-data step. This distinction matters when attributing the executable versus the content bundle.

## Operating system support

This card covers the **Linux** Flathub package `com.github.k4zmu2a.spacecadetpinball`. [The listing](https://flathub.org/apps/com.github.k4zmu2a.spacecadetpinball) and [manifest](https://github.com/flathub/com.github.k4zmu2a.spacecadetpinball/blob/master/com.github.k4zmu2a.spacecadetpinball.yml) establish the package and delivery channel.  [Windows](https://github.com/k4zmu2a/SpaceCadetPinball/blob/master/README.md) is also an upstream-supported desktop/server distribution, but its executable and path are not an active detector here. [macOS](https://github.com/k4zmu2a/SpaceCadetPinball/blob/master/README.md) is also an upstream-supported desktop/server distribution, but its executable and path are not an active detector here.

## Endpoint footprint

The exact manifest sets `command: SpaceCadetPinball` and `install -Dm755 bin/SpaceCadetPinball -t ${FLATPAK_DEST}/bin/`, producing `/app/bin/SpaceCadetPinball`. The manifest also installs `apply_extra` for game assets; that helper is not the persistent game process. The per-user Flatpak data directory is context only; confirm the installed ref, remote, commit, and executable path before attributing a process hit.

The upstream macOS build is separate from this Linux Flatpak; its executable path remains a research gap in this review.

## Network telemetry

The reviewed package grants audio and display/GPU access but does not request shared network access. A network connection from a similarly named process needs separate validation of executable origin and any local Flatpak permission override.

## Signing certificates

No Linux executable leaf certificate or product-specific signer subject was verified for this Flatpak. The [manifest](https://github.com/flathub/com.github.k4zmu2a.spacecadetpinball/blob/master/com.github.k4zmu2a.spacecadetpinball.yml) establishes a package source and build rule, not a code-signing leaf. Confirm the configured Flatpak remote and installed commit for package provenance.

## Company and iconography

The upstream repository is maintained under k4zmu2a and the Flathub listing credits Andrey Muzychenko. No incorporated publisher, founding year, or country was verified. Its pinball-themed icon reflects the game and is shared with the listing.

## Analyst notes

Distinguish this reverse-engineered engine and its extra assets from the original Microsoft-bundled game. A filename alone can collide with repackaged copies.

## TPRM intake considerations

**Potential risk.** Game assets are acquired separately from the engine and run with desktop audio and GPU access; unapproved installation may create content provenance and use-policy issues.

**Questions and evidence to request.** Confirm the approved asset source and license, user installation scope, package remote and commit, update owner, and whether games are allowed on managed endpoints.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article published in the six months before this review was verified. This is a research coverage statement, not a safety guarantee.

## Sources

- [Publisher or project page](https://github.com/k4zmu2a/SpaceCadetPinball) (First party; function and publisher identity; reviewed 2026-12-28 UTC)
- [Exact Flathub listing](https://flathub.org/apps/com.github.k4zmu2a.spacecadetpinball) (Third party; package identity, icon, summary, and delivery channel; reviewed 2026-12-28 UTC)
- [Exact Flathub manifest](https://github.com/flathub/com.github.k4zmu2a.spacecadetpinball/blob/master/com.github.k4zmu2a.spacecadetpinball.yml) (Third party; launch command, install rules, permissions, and source version; reviewed 2026-12-28 UTC)
- [Upstream source or project documentation](https://github.com/k4zmu2a/SpaceCadetPinball) (First party; implementation and product scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; /app prefix and per-app data directory; reviewed 2026-12-28 UTC)
- [Upstream platform support](https://github.com/k4zmu2a/SpaceCadetPinball/blob/master/README.md) (First party; Windows, Linux, and macOS build support; reviewed 2026-12-28 UTC)
