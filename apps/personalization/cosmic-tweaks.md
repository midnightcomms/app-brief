---
title: COSMIC Tweaks
slug: cosmic-tweaks
category: personalization
summary: COSMIC desktop customization utility for themes, panel layouts, and snapshots.
vendor: edfloreshz / cosmic-utils
website: https://github.com/cosmic-utils/tweaks
chart_aliases:
- source_type: linux
  source_id: dev.edfloreshz.CosmicTweaks
  name: Tweaks
  identity_source: https://flathub.org/apps/dev.edfloreshz.CosmicTweaks
  corroboration_source: https://github.com/flathub/dev.edfloreshz.CosmicTweaks/blob/master/dev.edfloreshz.CosmicTweaks.json
  scope_note: Exact Flathub dev.edfloreshz.CosmicTweaks desktop Flatpak. Other channels require a separate endpoint
    review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact Flathub dev.edfloreshz.CosmicTweaks desktop Flatpak; other Linux packaging may use different paths.
  source: https://flathub.org/apps/dev.edfloreshz.CosmicTweaks
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: cosmic-ext-tweaks
      role: Exact manifest command and installed native executable
      source: https://github.com/flathub/dev.edfloreshz.CosmicTweaks/blob/master/dev.edfloreshz.CosmicTweaks.json
      source_party: third-party
    paths:
    - value: /app/bin/cosmic-ext-tweaks
      role: Manifest explicitly installs the Cargo release binary under /app/bin
      source: https://github.com/flathub/dev.edfloreshz.CosmicTweaks/blob/master/dev.edfloreshz.CosmicTweaks.json
      source_party: third-party
    - value: ~/.var/app/dev.edfloreshz.CosmicTweaks/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# COSMIC Tweaks

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Tweaks). The reviewed NVD search returned no exact current CPE for COSMIC Tweaks scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[COSMIC Tweaks](https://github.com/cosmic-utils/tweaks) exposes customization beyond the base COSMIC desktop settings, including color schemes, panel/dock layout, and snapshots. The [exact Flatpak manifest](https://github.com/flathub/dev.edfloreshz.CosmicTweaks/blob/master/dev.edfloreshz.CosmicTweaks.json) builds `cosmic-ext-tweaks` from source and installs it as a native Linux binary.

## Operating system support

This card covers the **Linux** Flathub package `dev.edfloreshz.CosmicTweaks`. [The listing](https://flathub.org/apps/dev.edfloreshz.CosmicTweaks) and [manifest](https://github.com/flathub/dev.edfloreshz.CosmicTweaks/blob/master/dev.edfloreshz.CosmicTweaks.json) establish the package and delivery channel. Additional native operating systems were not verified for this exact product review.

## Endpoint footprint

The manifest declares `command: cosmic-ext-tweaks` and explicitly runs `install -Dm0755 ./target/release/cosmic-ext-tweaks -t /app/bin/`. The `/app/bin/cosmic-ext-tweaks` path is therefore package scoped; verify the Flathub ref when distinguishing similarly named desktop utilities. The per-user Flatpak data directory is context only; confirm the installed ref, remote, commit, and executable path before attributing a process hit.

## Network telemetry

The Flatpak allows network access and write access to `xdg-config/cosmic`; theme download is described by the listing. No exclusive remote host was verified. COSMIC settings changes occur locally through the settings daemon and config files.

## Signing certificates

No Linux executable leaf certificate or product-specific signer subject was verified for this Flatpak. The [manifest](https://github.com/flathub/dev.edfloreshz.CosmicTweaks/blob/master/dev.edfloreshz.CosmicTweaks.json) establishes a package source and build rule, not a code-signing leaf. Confirm the configured Flatpak remote and installed commit for package provenance.

## Company and iconography

The project is maintained under cosmic-utils and credits edfloreshz in the Flathub listing. No incorporated publisher, founding year, or country was established. The COSMIC-style settings icon denotes the utility but can resemble other desktop configuration tools.

## Analyst notes

The application can alter user desktop configuration and contact the COSMIC settings daemon. Confirm whether the change is policy-approved before attributing a new layout or theme to malicious activity.

## TPRM intake considerations

**Potential risk.** User-level desktop configuration and downloaded color schemes can affect usability and supportability; writable COSMIC settings are part of the package scope.

**Questions and evidence to request.** Review approved desktop baseline, who may change themes/layouts, snapshot backup and rollback, downloaded scheme provenance, update responsibility, and user configuration retention.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article published in the six months before this review was verified. This is a research coverage statement, not a safety guarantee.

## Sources

- [Publisher or project page](https://github.com/cosmic-utils/tweaks) (First party; function and publisher identity; reviewed 2026-12-28 UTC)
- [Exact Flathub listing](https://flathub.org/apps/dev.edfloreshz.CosmicTweaks) (Third party; package identity, icon, summary, and delivery channel; reviewed 2026-12-28 UTC)
- [Exact Flathub manifest](https://github.com/flathub/dev.edfloreshz.CosmicTweaks/blob/master/dev.edfloreshz.CosmicTweaks.json) (Third party; launch command, install rules, permissions, and source version; reviewed 2026-12-28 UTC)
- [Upstream source or project documentation](https://github.com/cosmic-utils/tweaks) (First party; implementation and product scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; /app prefix and per-app data directory; reviewed 2026-12-28 UTC)
