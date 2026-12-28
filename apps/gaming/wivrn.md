---
title: WiVRn Server
slug: wivrn
category: gaming
summary: Linux PC VR streaming server and dashboard for standalone headsets.
vendor: WiVRn contributors
website: https://wivrn.github.io/
chart_aliases:
- source_type: linux
  source_id: io.github.wivrn.wivrn
  name: WiVRn server
  identity_source: https://flathub.org/apps/io.github.wivrn.wivrn
  corroboration_source: https://github.com/flathub/io.github.wivrn.wivrn/blob/master/io.github.wivrn.wivrn.yml
  scope_note: Exact Flathub io.github.wivrn.wivrn Linux desktop package; no other distribution is implied by these
    endpoint selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact io.github.wivrn.wivrn Flathub desktop Flatpak. Other Linux distribution builds can have different
    paths.
  source: https://flathub.org/apps/io.github.wivrn.wivrn
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: wivrn-dashboard
      role: Native dashboard executable installed by upstream CMake
      source: https://github.com/WiVRn/WiVRn/blob/master/dashboard/CMakeLists.txt
      source_party: first-party
    - value: wivrn-server
      role: Native streaming server target installed by upstream server CMake
      source: https://github.com/WiVRn/WiVRn/blob/master/server/CMakeLists.txt
      source_party: first-party
    paths:
    - value: /app/bin/wivrn-dashboard
      role: Dashboard CMake install target under Flatpak /app prefix
      source: https://github.com/WiVRn/WiVRn/blob/master/dashboard/CMakeLists.txt
      source_party: first-party
    - value: /app/bin/wivrn-server
      role: Server CMake install target under Flatpak /app prefix
      source: https://github.com/WiVRn/WiVRn/blob/master/server/CMakeLists.txt
      source_party: first-party
    - value: ~/.var/app/io.github.wivrn.wivrn/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# WiVRn Server

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WiVRn+server). The reviewed NVD search returned no exact current CPE for WiVRn Server scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/io.github.wivrn.wivrn) identifies `io.github.wivrn.wivrn` as a Linux desktop package. [Its package manifest](https://github.com/flathub/io.github.wivrn.wivrn/blob/master/io.github.wivrn.wivrn.yml) supplies the executable build and launch scope. WiVRn runs a Linux PC-side server to stream rendered VR video, audio and tracking to a standalone headset client. Its dashboard configures the headset connection, OpenXR/OpenVR compatibility, app launching and streaming settings. The ranked Flatpak is the host-side server/dashboard; the separate Android/Quest headset app is not a Linux desktop process.

## Operating system support

Verified desktop availability for this product: **Linux**. This card's endpoint selectors cover only the Linux Flathub package `io.github.wivrn.wivrn`. The reviewed host server is a Linux desktop application. The project also distributes a headset client, but that mobile/headset target is a separate OS and package and does not create Windows or macOS host support.

## Endpoint footprint

The Flatpak manifest declares `command: wivrn-dashboard` and builds both dashboard and server targets. Upstream `dashboard/CMakeLists.txt` installs `wivrn-dashboard`; `server/CMakeLists.txt` installs `wivrn-server`. With the Flatpak `/app` prefix, both reside under `/app/bin`. The manifest permits network, Avahi, PipeWire, Steam data and OpenXR/OpenVR configuration paths; the server may run after dashboard setup.

Reviewed Linux process or launch evidence: `wivrn-dashboard`, `wivrn-server`. Reviewed package paths: `/app/bin/wivrn-dashboard`, `/app/bin/wivrn-server`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/io.github.wivrn.wivrn/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

## Network telemetry

WiVRn streams VR video, input and audio between a Linux host and a headset on the local network, with Avahi discovery. Peer IPs are headset-specific and may change; treat discovery and high-bandwidth stream traffic as context, not a unique installation indicator. Confirm dashboard/server process paths and paired headset.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/io.github.wivrn.wivrn/blob/master/io.github.wivrn.wivrn.yml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

The WiVRn open-source contributors publish the project site and source. The headset-and-PC icon on Flathub represents the host/dashboard app; it does not establish a client APK on the same machine. The [Flathub listing](https://flathub.org/apps/io.github.wivrn.wivrn) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** VR streaming can expose screen content, microphone/audio and controller or body-tracking data across a local network. Steam integration, OpenXR runtime configuration and headset pairing expand the trust boundary.

**Questions and evidence to request.** Define approved headsets and pairing method, LAN segmentation, codec and encryption configuration, audio/microphone permissions, Steam and OpenXR integration, telemetry retention and ownership of server/client updates.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No date-verified, product-specific security or malware article from the preceding six months was identified during this review. This is a coverage finding, not a claim that the product is safe.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/io.github.wivrn.wivrn) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/io.github.wivrn.wivrn/blob/master/io.github.wivrn.wivrn.yml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Executable or launch rule](https://github.com/WiVRn/WiVRn/blob/master/dashboard/CMakeLists.txt) (First party; exact executable name or install location; reviewed 2026-12-28 UTC)
- [Publisher product page](https://wivrn.github.io/) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
- [WiVRn server install rule](https://github.com/WiVRn/WiVRn/blob/master/server/CMakeLists.txt) (First party; wivrn-server target; reviewed 2026-12-28 UTC)
- [Upstream architecture and setup](https://wivrn.github.io/) (First party; Linux PC host and separate headset client; reviewed 2026-12-28 UTC)
