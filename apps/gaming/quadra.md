---
title: Quadra
slug: quadra
category: gaming
summary: Linux bootstrapper that runs the macOS Roblox Player and Studio through Rosemary.
vendor: QuadraHQ
website: https://quadrahq.org/
chart_aliases:
- source_type: linux
  source_id: org.quadrahq.Quadra
  name: Quadra
  identity_source: https://flathub.org/apps/org.quadrahq.Quadra
  corroboration_source: https://github.com/flathub/org.quadrahq.Quadra/blob/master/org.quadrahq.Quadra.yml
  scope_note: Exact Flathub org.quadrahq.Quadra Linux desktop package; no other distribution is implied by these
    endpoint selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact org.quadrahq.Quadra Flathub desktop Flatpak. Other Linux distribution builds can have different paths.
  source: https://flathub.org/apps/org.quadrahq.Quadra
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: quadra
      role: Native Quadra launcher explicitly installed by the exact Flatpak build
      source: https://github.com/flathub/org.quadrahq.Quadra/blob/master/org.quadrahq.Quadra.yml
      source_party: third-party
    - value: quadra-web-window
      role: Companion web-window executable explicitly installed by the build
      source: https://github.com/flathub/org.quadrahq.Quadra/blob/master/org.quadrahq.Quadra.yml
      source_party: third-party
    paths:
    - value: /app/bin/quadra
      role: Exact build command installs target/release/quadra here
      source: https://github.com/flathub/org.quadrahq.Quadra/blob/master/org.quadrahq.Quadra.yml
      source_party: third-party
    - value: /app/bin/quadra-web-window
      role: Exact build command installs the companion binary here
      source: https://github.com/flathub/org.quadrahq.Quadra/blob/master/org.quadrahq.Quadra.yml
      source_party: third-party
    - value: ~/.var/app/org.quadrahq.Quadra/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Quadra

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Quadra). The reviewed NVD search returned no exact current CPE for Quadra scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/org.quadrahq.Quadra) identifies `org.quadrahq.Quadra` as a Linux desktop package. [Its package manifest](https://github.com/flathub/org.quadrahq.Quadra/blob/master/org.quadrahq.Quadra.yml) supplies the executable build and launch scope. Quadra is a Linux bootstrapper for Roblox Player and Studio. It obtains and runs the macOS Roblox client through Rosemary; Quadra is not itself the Roblox Corporation client or publisher. The package builds Rust workspace targets and grants network access for account and game services.

## Operating system support

Verified desktop availability for this product: **Linux**. This card's endpoint selectors cover only the Linux Flathub package `org.quadrahq.Quadra`. Native builds and alternative Linux package channels need separate executable, path, and signer review before they can generate OS-specific presence detections.

## Endpoint footprint

The manifest builds the Rust workspace and explicitly installs `target/release/quadra` and `target/release/quadra-web-window` into `/app/bin/`. The latter is a companion application binary, so a separate hit should be interpreted with the main package ID rather than as an unrelated tool.

Reviewed Linux process or launch evidence: `quadra`, `quadra-web-window`. Reviewed package paths: `/app/bin/quadra`, `/app/bin/quadra-web-window`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/org.quadrahq.Quadra/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

## Network telemetry

The package requests network access. Quadra can contact Roblox authentication, game, and asset services when downloading or launching the macOS client and joining a game. No stable host list was verified for use as an installation detector; inspect destination, session context, and package process together.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/org.quadrahq.Quadra/blob/master/org.quadrahq.Quadra.yml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

QuadraHQ publishes the project site and source, while the Flathub metadata names aubree.wtf as the developer. The site describes Linux support and explicitly says Quadra is not affiliated with Roblox Corporation. The [Flathub listing](https://flathub.org/apps/org.quadrahq.Quadra) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** Running a downloaded third-party game client through a Linux compatibility layer crosses account, media, chat, and software provenance boundaries. The native package also installs a companion web-window executable.

**Questions and evidence to request.** Confirm whether Roblox use is approved, the source and integrity of downloaded client builds, account and chat policy, update ownership, compatibility-layer/kernel requirements, and controls for user-generated game content.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No date-verified, product-specific security or malware article from the preceding six months was identified during this review. This is a coverage finding, not a claim that the product is safe.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/org.quadrahq.Quadra) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/org.quadrahq.Quadra/blob/master/org.quadrahq.Quadra.yml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Publisher product page](https://quadrahq.org/) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
- [Quadra upstream README](https://github.com/QuadraHQ/Quadra/blob/main/README.md) (First party; macOS-client-on-Linux architecture and source relationship; reviewed 2026-12-28 UTC)
