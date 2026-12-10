---
title: WireGuard
slug: wireguard
category: vpn
summary: Open-source VPN client and tunneling protocol with a Mac App Store app and separate Windows and Linux implementations.
vendor: WireGuard Development Team
website: https://www.wireguard.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Vendor MSI client and manager; driver, tunnel service, and user interface are separate components.
  source: https://www.wireguard.com/install/
  source_party: first-party
- name: macOS
  scope: Mac App Store app ID 1451685025, version 1.0.16 listed by vendor at review; sourced process and path are from an App Store crash report.
  source: https://www.wireguard.com/install/
  source_party: first-party
- name: Linux
  scope: Kernel module or bundled kernel support with distribution-specific wg and wg-quick user-space tools; no permanent GUI process implied.
  source: https://www.wireguard.com/install/
  source_party: first-party
indicators:
  binaries:
  - value: wireguard.exe
    role: Main Windows WireGuard client and manager executable
    source: https://github.com/WireGuard/wireguard-windows/blob/master/docs/buildrun.md
    source_party: first-party
  paths:
  - value: C:\Program Files\WireGuard\wireguard.exe
    role: Vendor-documented Windows installation path for manager update tasks
    source: https://github.com/WireGuard/wireguard-windows/blob/master/docs/enterprise.md
    source_party: first-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: WireGuard
      role: Main Mac App Store app process recorded in a product-specific crash report
      source: https://marc.info/?l=wireguard&m=158107465432745&q=p5
      source_party: third-party
    paths:
    - value: /Applications/WireGuard.app/Contents/MacOS/WireGuard
      role: Mac App Store application executable in the same crash report, which includes App Item ID 1451685025
      source: https://marc.info/?l=wireguard&m=158107465432745&q=p5
      source_party: third-party
  Linux:
    processes: []
    paths: []
recent_research: []
---

# WireGuard

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WireGuard). NVD maps an old WireGuard for Windows 0.5.3 CPE, but no exact Mac App Store 1.0.16 app CPE was found. Recent keyword CVEs for the Linux kernel, Zephyr, gateways, portals, and other VPN clients do not establish Mac app impact.

## Application brief

[WireGuard](https://www.wireguard.com/) is a VPN protocol and implementation that creates encrypted layer-3 tunnels between configured peers. Its [Mac application](https://apps.apple.com/us/app/wireguard/id1451685025) imports tunnel configurations, manages activation, and provides the system VPN interface through Apple's Network Extension framework. Windows uses a separate client, manager service, tunnel services, and driver; Linux commonly uses a kernel interface configured by `wg` or `wg-quick`. WireGuard is a technology and client, not a hosted VPN provider or predefined relay network. The peer's endpoint and route policy come from the organization's configuration.

## Operating system support

- **Windows:** The [vendor installation page](https://www.wireguard.com/install/) offers Windows 10/11 and supported Server builds. The [Windows source](https://github.com/WireGuard/wireguard-windows/blob/master/docs/buildrun.md) names `wireguard.exe` and the driver dependency. This is a separate installer from the Mac chart identity.
- **macOS:** The vendor links the Mac App Store application; the [exact listing](https://apps.apple.com/us/app/wireguard/id1451685025) names app ID **1451685025** and developer **WireGuard Development Team**. The [vendor installation page](https://www.wireguard.com/install/) lists v1.0.16 at review.
- **Linux:** The vendor documents packages for major distributions. A kernel VPN interface may be present with no enduring `wg` or `wg-quick` process; command execution alone is not installation proof. [Vendor installation page](https://www.wireguard.com/install/) (First party).

## Endpoint footprint

A [WireGuard mailing-list crash report](https://marc.info/?l=wireguard&m=158107465432745&q=p5) records process **`WireGuard`**, image **`/Applications/WireGuard.app/Contents/MacOS/WireGuard`**, and Apple **App Item ID 1451685025** together. A separate [Mac App Store metadata observation](https://apple.stackexchange.com/questions/479476/how-can-i-find-out-and-change-what-program-is-called-when-i-click-an-icon-in-the-launchpad?rq=1) records bundle ID `com.wireguard.macos`, Store ID 1451685025, and `/Applications/WireGuard.app`. The developer's [mobile configuration guide](https://github.com/WireGuard/wireguard-apple/blob/master/MOBILECONFIG.md) independently names `com.wireguard.macos`. The crash report is historical, so confirm the current package receipt, version, and signature before high-confidence attribution.

On Windows the [vendor source](https://github.com/WireGuard/wireguard-windows/blob/master/docs/buildrun.md) names `wireguard.exe`; its [enterprise guide](https://github.com/WireGuard/wireguard-windows/blob/master/docs/enterprise.md) uses `%PROGRAMFILES%\WireGuard\wireguard.exe` and names tunnel services `WireGuardTunnel$<name>`. The tunnel name is configured locally. On Linux, `wg` and `wg-quick` are transient configuration tools, and an active kernel tunnel is more reliably established by interfaces, routes, peer state, and configuration provenance than by a process-name hunt.

## Network telemetry

WireGuard normally sends encrypted UDP to the peer endpoint specified in its tunnel configuration. The listen port and peer IP or domain are configurable; **51820/UDP is a convention, not a product identity**. A handshake or UDP flow alone can belong to another WireGuard implementation or a commercial VPN using the protocol. Correlate peer address, socket ownership, tunnel interface, route changes, approved configuration, and endpoint process. No fixed vendor destination is included in generated detections.

## Signing certificates

The App Store identifies **WireGuard Development Team** as developer, and the vendor maintains [wireguard-apple](https://github.com/WireGuard/wireguard-apple). No current macOS leaf certificate subject, Team ID, serial, or fingerprint was verified for the installed Store app. Windows' driver-signing requirement described by the [vendor build guide](https://github.com/WireGuard/wireguard-windows/blob/master/docs/buildrun.md) does not identify the Mac app signer. Verify `codesign`, receipt, and bundle ID on a known-good Mac before signer searches.

## Company and iconography

WireGuard is an open-source software project led by **Jason A. Donenfeld**, not a single VPN service company. Its [public launch announcement](https://lists.zx2c4.com/pipermail/wireguard/2016-June/000002.html) dates to **2016**; development began earlier. A single country of origin was not established for the distributed project. The [official website](https://www.wireguard.com/) and [Mac Store listing](https://apps.apple.com/us/app/wireguard/id1451685025) supply the black-and-white wire-tunnel icon and branding. The icon or protocol name on another vendor's client does not identify this app.

## Analyst notes

The Mac process/path pair is a sourced Store-specific presence lead because the crash report includes the exact App Item ID. Verify `com.wireguard.macos`, `_MASReceipt`, package version, and signature locally. An installed app, an active tunnel, and an authorized peer are different states. Avoid attributing Windows 0.5.3 CPE vulnerabilities, Linux kernel defects, or commercial WireGuard-powered VPN apps to the Mac Store binary.

## TPRM intake considerations

**Potential risk.** A tunnel can bypass expected network inspection, reach restricted subnets, or route sensitive traffic through an unapproved peer if configuration controls are weak. Private keys and pre-shared keys require secure storage and rotation. Misconfigured `AllowedIPs`, DNS, or split tunneling can expose data or break monitoring; separate Windows and Linux components have distinct patch responsibilities.

**Questions and evidence to request.** Identify each peer and business owner, approved routes and DNS, key generation and custody, rotation/revocation, device enrollment, privileged configuration rights, logging and retention, egress policy, patch channel, version and signer evidence, tunnel kill-switch behavior, incident contact, and offboarding. Decide how active tunnel state will be verified independently of app presence.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:16:12Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month threat report was verified as affecting the exact Mac App Store client. Recent protocol roadmap articles and vulnerabilities in other WireGuard implementations are not app-specific findings for this chart identity.

## Sources

- [Official WireGuard installation and OS channels](https://www.wireguard.com/install/) (First party)
- [Exact WireGuard Mac App Store listing](https://apps.apple.com/us/app/wireguard/id1451685025) (Third party store)
- [Mac process, image path, and exact App Item ID in crash report](https://marc.info/?l=wireguard&m=158107465432745&q=p5) (Third party)
- [Independent Mac bundle ID, Store ID, and bundle path observation](https://apple.stackexchange.com/questions/479476/how-can-i-find-out-and-change-what-program-is-called-when-i-click-an-icon-in-the-launchpad?rq=1) (Third party)
- [Developer's macOS bundle ID and managed VPN configuration](https://github.com/WireGuard/wireguard-apple/blob/master/MOBILECONFIG.md) (First party)
- [Developer Windows executable and driver build guidance](https://github.com/WireGuard/wireguard-windows/blob/master/docs/buildrun.md) (First party)
- [Developer Windows enterprise install path and tunnel service](https://github.com/WireGuard/wireguard-windows/blob/master/docs/enterprise.md) (First party)
- [2016 project public launch](https://lists.zx2c4.com/pipermail/wireguard/2016-June/000002.html) (First party)
- [NVD WireGuard CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WireGuard) (Third party)
