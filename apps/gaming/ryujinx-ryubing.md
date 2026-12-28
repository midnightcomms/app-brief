---
title: Ryujinx (Ryubing)
slug: ryujinx-ryubing
category: gaming
summary: Community Flatpak for the Ryubing fork of the Ryujinx Nintendo Switch emulator.
vendor: Ryubing contributors
website: https://ryujinx.app/
chart_aliases:
- source_type: linux
  source_id: app.ryujinx.Ryujinx
  name: Ryujinx (Ryubing)
  identity_source: https://flathub.org/apps/app.ryujinx.Ryujinx
  corroboration_source: https://codeberg.org/barthalion/app.ryujinx.Ryujinx/src/branch/master/app.ryujinx.Ryujinx.yml
  scope_note: Exact Flathub app.ryujinx.Ryujinx Linux desktop package; no other distribution is implied by these
    endpoint selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact app.ryujinx.Ryujinx Flathub desktop Flatpak. Other Linux distribution builds can have different paths.
  source: https://flathub.org/apps/app.ryujinx.Ryujinx
  source_party: third-party
- name: Windows
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://docs.ryujinx.app/guides/setup-guide/
  source_party: first-party
- name: macOS
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://docs.ryujinx.app/guides/setup-guide/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: Ryujinx
      role: Native .NET emulator launched by upstream Ryujinx.sh from the exact AppImage
      source: https://git.ryujinx.app/projects/Ryubing/src/branch/master/distribution/linux/Ryujinx.sh
      source_party: first-party
    paths:
    - value: /app/bin/Ryujinx
      role: Native executable copied from AppImage usr/lib into /app/bin and invoked by Ryujinx.sh
      source: https://git.ryujinx.app/projects/Ryubing/src/branch/master/distribution/linux/Ryujinx.sh
      source_party: first-party
    - value: /app/bin/ryujinx-wrapper
      role: Community Flatpak shell wrapper; context only
      source: https://codeberg.org/barthalion/app.ryujinx.Ryujinx/src/branch/master/app.ryujinx.Ryujinx.yml
      source_party: third-party
      detect: false
    - value: /app/bin/Ryujinx.sh
      role: Upstream AppImage shell launcher copied into /app/bin; context only
      source: https://git.ryujinx.app/projects/Ryubing/src/branch/master/distribution/linux/Ryujinx.sh
      source_party: first-party
      detect: false
    - value: ~/.var/app/app.ryujinx.Ryujinx/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Ryujinx (Ryubing)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ryujinx+%28Ryubing%29). The reviewed NVD search returned no exact current CPE for Ryujinx (Ryubing) scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/app.ryujinx.Ryujinx) identifies `app.ryujinx.Ryujinx` as a Linux desktop package. [Its package manifest](https://codeberg.org/barthalion/app.ryujinx.Ryujinx/src/branch/master/app.ryujinx.Ryujinx.yml) supplies the executable build and launch scope. Ryubing continues the Ryujinx Nintendo Switch emulator, written in C#, for locally supplied games, keys and console firmware. The ranked `app.ryujinx.Ryujinx` package is an unverified community Flatpak that repackages a pinned Ryubing AppImage; it must not be confused with the older archived `org.ryujinx.Ryujinx` Flatpak.

## Operating system support

Verified desktop availability for this product: **Linux**, **Windows**, **macOS**. This card's endpoint selectors cover only the Linux Flathub package `app.ryujinx.Ryujinx`. The upstream setup guide lists Windows, macOS and Linux. Only the exact Linux community Flatpak has executable/path evidence here; Windows/macOS process, install path and signing subjects remain gaps.

## Endpoint footprint

The exact [Codeberg-hosted Flatpak manifest](https://codeberg.org/barthalion/app.ryujinx.Ryujinx/src/branch/master/app.ryujinx.Ryujinx.yml) extracts the pinned Ryubing AppImage, copies its `usr/lib` contents to `/app/bin`, and installs `/app/bin/ryujinx-wrapper`. The [community wrapper](https://codeberg.org/barthalion/app.ryujinx.Ryujinx/src/branch/master/ryujinx-wrapper) invokes `Ryujinx.sh`; the [upstream launcher](https://git.ryujinx.app/projects/Ryubing/src/branch/master/distribution/linux/Ryujinx.sh) executes the sibling `Ryujinx` native .NET image. Match the exact Flatpak ref because another Ryujinx package ID previously existed.

Reviewed Linux process or launch evidence: `Ryujinx`. Reviewed package paths: `/app/bin/Ryujinx`, `/app/bin/ryujinx-wrapper`, `/app/bin/Ryujinx.sh`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/app.ryujinx.Ryujinx/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

The package grants network access for optional game-service, update or community functionality, while actual destinations depend on user configuration. A Ryubing project-domain visit or Discord endpoint alone is not evidence of this community Flatpak. Tie traffic to the `/app/bin/Ryujinx` process and installed ref.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://codeberg.org/barthalion/app.ryujinx.Ryujinx/src/branch/master/app.ryujinx.Ryujinx.yml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

Ryubing contributors publish the upstream emulator and documentation. Flathub explicitly marks `app.ryujinx.Ryujinx` as an unverified community package, not a publisher-verified build. The Switch-like app icon in the listing is visual context only. The [Flathub listing](https://flathub.org/apps/app.ryujinx.Ryujinx) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** Games, firmware, keys and emulator plugins from untrusted sources may create malware, intellectual-property and data exposure. The community package is not publisher-verified and its upstream distribution has undergone project and hosting changes.

**Questions and evidence to request.** Confirm game/firmware/key provenance, permission to use the emulator, AppImage checksum and Flatpak remote/commit, account or multiplayer use, save-data handling, update ownership and whether the community packaging is acceptable.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No date-verified, product-specific security or malware article from the preceding six months was identified during this review. This is a coverage finding, not a claim that the product is safe.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/app.ryujinx.Ryujinx) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://codeberg.org/barthalion/app.ryujinx.Ryujinx/src/branch/master/app.ryujinx.Ryujinx.yml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Executable or launch rule](https://git.ryujinx.app/projects/Ryubing/src/branch/master/distribution/linux/Ryujinx.sh) (First party; exact executable name or install location; reviewed 2026-12-28 UTC)
- [Publisher product page](https://ryujinx.app/) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Upstream Windows availability](https://docs.ryujinx.app/guides/setup-guide/) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Upstream macOS availability](https://docs.ryujinx.app/guides/setup-guide/) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
- [Community Flatpak launcher](https://codeberg.org/barthalion/app.ryujinx.Ryujinx/src/branch/master/ryujinx-wrapper) (Third party; launcher chain into Ryujinx.sh; reviewed 2026-12-28 UTC)
- [Upstream setup guide](https://docs.ryujinx.app/guides/setup-guide/) (First party; Windows, macOS and Linux availability; reviewed 2026-12-28 UTC)
