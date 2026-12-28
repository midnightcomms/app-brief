---
title: Red YouTube Client
slug: red-youtube-client
category: media
summary: Linux desktop YouTube client with television mode, media controls and downloads.
vendor: Keshav Bhatt
website: https://github.com/keshavbhatt/red
chart_aliases:
- source_type: linux
  source_id: com.ktechpit.red
  name: Red
  identity_source: https://flathub.org/apps/com.ktechpit.red
  corroboration_source: https://github.com/flathub/com.ktechpit.red/blob/master/com.ktechpit.red.yaml
  scope_note: Exact Flathub com.ktechpit.red Linux desktop package; no other distribution is implied by these endpoint
    selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact com.ktechpit.red Flathub desktop Flatpak. Other Linux distribution builds can have different paths.
  source: https://flathub.org/apps/com.ktechpit.red
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: red
      role: Native Qt executable installed by upstream CMake target
      source: https://github.com/keshavbhatt/red/blob/master/src/CMakeLists.txt
      source_party: first-party
    paths:
    - value: /app/bin/red
      role: CMake RUNTIME DESTINATION bin under Flatpak /app prefix
      source: https://github.com/keshavbhatt/red/blob/master/src/CMakeLists.txt
      source_party: first-party
    - value: ~/.var/app/com.ktechpit.red/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Red YouTube Client

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=KTechPit+Red). The reviewed NVD search returned no exact current CPE for Red YouTube Client scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/com.ktechpit.red) identifies `com.ktechpit.red` as a Linux desktop package. [Its package manifest](https://github.com/flathub/com.ktechpit.red/blob/master/com.ktechpit.red.yaml) supplies the executable build and launch scope. Red packages a native Qt YouTube client with desktop, TV, and music modes, SponsorBlock support, media keys and a video downloader. It can sign into a Google account and present subscriptions and history; this app is distinct from the wider YouTube website or a browser tab.

## Operating system support

Verified desktop availability for this product: **Linux**. This card's endpoint selectors cover only the Linux Flathub package `com.ktechpit.red`. Native builds and alternative Linux package channels need separate executable, path, and signer review before they can generate OS-specific presence detections.

## Endpoint footprint

The exact manifest selects `command: red` and builds the upstream CMake project. The upstream `src/CMakeLists.txt` defines the `red` executable and installs its runtime target to `${CMAKE_INSTALL_BINDIR}`; with the Flatpak `/app` prefix this yields `/app/bin/red`. The Flatpak grants network, audio, and download-directory access.

Reviewed Linux process or launch evidence: `red`. Reviewed package paths: `/app/bin/red`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/com.ktechpit.red/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

## Network telemetry

Normal use contacts YouTube and related Google media/authentication endpoints; sponsor filtering or video download can add content requests. These shared services are not unique to Red, so attribute through the `red` process, package ref, and user session rather than a destination hostname alone.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/com.ktechpit.red/blob/master/com.ktechpit.red.yaml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

The Flathub listing identifies Keshav Bhatt as developer and links the upstream Red repository. Its red application icon is package artwork, not proof of binary identity. The [Flathub listing](https://flathub.org/apps/com.ktechpit.red) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** Google sign-in, video downloads, and media playback may move account data and copyrighted or sensitive content through a third-party client.

**Questions and evidence to request.** Decide whether Google sign-in is allowed, whether downloads may contain regulated data, where downloaded media is stored, and who maintains this community Flatpak and its upstream dependency updates.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No date-verified, product-specific security or malware article from the preceding six months was identified during this review. This is a coverage finding, not a claim that the product is safe.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/com.ktechpit.red) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/com.ktechpit.red/blob/master/com.ktechpit.red.yaml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Executable or launch rule](https://github.com/keshavbhatt/red/blob/master/src/CMakeLists.txt) (First party; exact executable name or install location; reviewed 2026-12-28 UTC)
- [Publisher product page](https://github.com/keshavbhatt/red) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
