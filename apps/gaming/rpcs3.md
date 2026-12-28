---
title: RPCS3
slug: rpcs3
category: gaming
summary: PlayStation 3 emulator and debugger for locally supplied game and firmware files.
vendor: RPCS3 Developers
website: https://rpcs3.net/
chart_aliases:
- source_type: linux
  source_id: net.rpcs3.RPCS3
  name: RPCS3
  identity_source: https://flathub.org/apps/net.rpcs3.RPCS3
  corroboration_source: https://github.com/flathub/net.rpcs3.RPCS3/blob/master/net.rpcs3.RPCS3.yaml
  scope_note: Exact Flathub net.rpcs3.RPCS3 Linux desktop package; no other distribution is implied by these endpoint
    selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact net.rpcs3.RPCS3 Flathub desktop Flatpak. Other Linux distribution builds can have different paths.
  source: https://flathub.org/apps/net.rpcs3.RPCS3
  source_party: third-party
- name: Windows
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://github.com/RPCS3/rpcs3
  source_party: first-party
- name: macOS
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://github.com/RPCS3/rpcs3
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: rpcs3
      role: Native emulator executable from upstream CMake target
      source: https://github.com/RPCS3/rpcs3/blob/master/rpcs3/CMakeLists.txt
      source_party: first-party
    paths:
    - value: /app/bin/rpcs3
      role: Unix CMake install(TARGETS rpcs3 RUNTIME DESTINATION CMAKE_INSTALL_BINDIR)
      source: https://github.com/RPCS3/rpcs3/blob/master/rpcs3/CMakeLists.txt
      source_party: first-party
    - value: ~/.var/app/net.rpcs3.RPCS3/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# RPCS3

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RPCS3). The reviewed NVD search returned no exact current CPE for RPCS3 scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/net.rpcs3.RPCS3) identifies `net.rpcs3.RPCS3` as a Linux desktop package. [Its package manifest](https://github.com/flathub/net.rpcs3.RPCS3/blob/master/net.rpcs3.RPCS3.yaml) supplies the executable build and launch scope. RPCS3 emulates PlayStation 3 hardware and software and includes debugging and compatibility tools. It loads locally supplied games and firmware, uses graphics APIs and can connect to optional online services. The Flathub manifest builds this native upstream project rather than bundling a portable upstream AppImage.

## Operating system support

Verified desktop availability for this product: **Linux**, **Windows**, **macOS**. This card's endpoint selectors cover only the Linux Flathub package `net.rpcs3.RPCS3`. The current upstream repository lists Windows, Linux and macOS. Windows and macOS processes, install paths and signing subjects are outside this Linux Flatpak review.

## Endpoint footprint

The exact manifest declares `command: rpcs3` and compiles the upstream `rpcs3` CMake module. Its Unix install rule places the `rpcs3` runtime target in `${CMAKE_INSTALL_BINDIR}`, which is `/app/bin` in the Flatpak. The package grants all devices, network access, read-only home access, and removable-media paths; a process hit does not establish which game image was used.

Reviewed Linux process or launch evidence: `rpcs3`. Reviewed package paths: `/app/bin/rpcs3`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/net.rpcs3.RPCS3/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

Possible traffic includes update checks, compatibility information, Discord presence, and game-specific online functions. The Flatpak permits network access, but no single remote destination is unique to RPCS3; use the package ref and process path with any destination evidence.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/net.rpcs3.RPCS3/blob/master/net.rpcs3.RPCS3.yaml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

The RPCS3 Developers publish the source, emulator website and logo. The project describes itself as a PlayStation 3 emulator and debugger, with builds for Windows, Linux and macOS. The [Flathub listing](https://flathub.org/apps/net.rpcs3.RPCS3) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** A complex emulator parses external firmware, game images and patches and uses high-privilege graphics and input device paths. Unapproved ROM or firmware sourcing adds legal and malware exposure.

**Questions and evidence to request.** Record approved firmware and game-image provenance, local data retention, package update ownership, device access policy, and whether Discord or online play integrations are enabled.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No date-verified, product-specific security or malware article from the preceding six months was identified during this review. This is a coverage finding, not a claim that the product is safe.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/net.rpcs3.RPCS3) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/net.rpcs3.RPCS3/blob/master/net.rpcs3.RPCS3.yaml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Executable or launch rule](https://github.com/RPCS3/rpcs3/blob/master/rpcs3/CMakeLists.txt) (First party; exact executable name or install location; reviewed 2026-12-28 UTC)
- [Publisher product page](https://rpcs3.net/) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Upstream Windows availability](https://github.com/RPCS3/rpcs3) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Upstream macOS availability](https://github.com/RPCS3/rpcs3) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
