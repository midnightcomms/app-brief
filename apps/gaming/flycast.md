---
title: Flycast
slug: flycast
category: gaming
summary: Sega Dreamcast, Naomi and Atomiswave emulator with desktop and mobile builds.
vendor: Flyinghead
website: https://github.com/flyinghead/flycast
chart_aliases:
- source_type: linux
  source_id: org.flycast.Flycast
  name: Flycast
  identity_source: https://flathub.org/apps/org.flycast.Flycast
  corroboration_source: https://github.com/flathub/org.flycast.Flycast/blob/master/org.flycast.Flycast.yml
  scope_note: Exact Flathub org.flycast.Flycast Linux desktop package; no other distribution is implied by these
    endpoint selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact org.flycast.Flycast Flathub desktop Flatpak. Other Linux distribution builds can have different paths.
  source: https://flathub.org/apps/org.flycast.Flycast
  source_party: third-party
- name: Windows
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://github.com/flyinghead/flycast
  source_party: first-party
- name: macOS
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://github.com/flyinghead/flycast
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: flycast
      role: Native standalone executable installed by CMake
      source: https://github.com/flyinghead/flycast/blob/master/CMakeLists.txt
      source_party: first-party
    paths:
    - value: /app/bin/flycast
      role: CMake standalone target install destination CMAKE_INSTALL_BINDIR
      source: https://github.com/flyinghead/flycast/blob/master/CMakeLists.txt
      source_party: first-party
    - value: ~/.var/app/org.flycast.Flycast/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Flycast

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Flycast). The reviewed NVD search returned no exact current CPE for Flycast scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/org.flycast.Flycast) identifies `org.flycast.Flycast` as a Linux desktop package. [Its package manifest](https://github.com/flathub/org.flycast.Flycast/blob/master/org.flycast.Flycast.yml) supplies the executable build and launch scope. Flycast emulates Sega Dreamcast, Naomi, Naomi 2 and Atomiswave systems. Its standalone app loads local game and BIOS content, interfaces with graphics and controllers, and may use network services. The ranked Flatpak builds the native standalone target; the upstream Libretro core is a distinct build mode.

## Operating system support

Verified desktop availability for this product: **Linux**, **Windows**, **macOS**. This card's endpoint selectors cover only the Linux Flathub package `org.flycast.Flycast`. The upstream repository documents Windows and macOS desktop builds. Their process names, app paths and code-signing evidence are not established by this Linux manifest.

## Endpoint footprint

The manifest declares `command: flycast` and builds the upstream CMake project. For the standalone Unix target, upstream installs `${PROJECT_NAME}` to `${CMAKE_INSTALL_BINDIR}`; the Flatpak prefix yields `/app/bin/flycast`. The package grants device access and read-only host filesystem access, so game content can be read from user-selected locations.

Reviewed Linux process or launch evidence: `flycast`. Reviewed package paths: `/app/bin/flycast`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/org.flycast.Flycast/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

The manifest grants network access. Multiplayer or content-related requests vary with configuration and game; no fixed Flycast hostname is suitable as a package-presence selector. Confirm the `flycast` executable and installed Flatpak ref first.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/org.flycast.Flycast/blob/master/org.flycast.Flycast.yml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

Flyinghead maintains the open-source Flycast project and its Dreamcast-themed icon. The upstream README documents Windows and macOS distribution alongside the Linux Flatpak. The [Flathub listing](https://flathub.org/apps/org.flycast.Flycast) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** Game and BIOS files from untrusted sources are parsed by a high-performance emulator with GPU, controller, filesystem and optional network access.

**Questions and evidence to request.** Define approved game/BIOS sources and license handling, package update cadence, controller and filesystem access, and whether online play is allowed.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No date-verified, product-specific security or malware article from the preceding six months was identified during this review. This is a coverage finding, not a claim that the product is safe.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/org.flycast.Flycast) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/org.flycast.Flycast/blob/master/org.flycast.Flycast.yml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Executable or launch rule](https://github.com/flyinghead/flycast/blob/master/CMakeLists.txt) (First party; exact executable name or install location; reviewed 2026-12-28 UTC)
- [Publisher product page](https://github.com/flyinghead/flycast) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Upstream Windows availability](https://github.com/flyinghead/flycast) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Upstream macOS availability](https://github.com/flyinghead/flycast) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
