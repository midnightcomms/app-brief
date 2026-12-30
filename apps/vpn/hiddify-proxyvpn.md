---
title: Hiddify ProxyVPN
slug: hiddify-proxyvpn
category: vpn
summary: Open-source desktop VPN and proxy client that routes traffic through user-supplied profiles or configured free services.
vendor: Hiddify
website: https://hiddify.com/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:30:38Z'
supported_os:
- name: Windows
  scope: Microsoft Store item 9NDGWM32BNXK, published as Hiddify ProxyVPN; the reviewed Windows build uses the Hiddify.App.Win MSIX identity.
  source: https://www.microsoft.com/en-us/p/hiddify-proxyvpn/9ndgwm32bnxk
  source_party: third-party
- name: macOS
  scope: Vendor-supported desktop client; its package executable and path were not reviewed for a macOS detection here.
  source: https://hiddify.com/app/How-to-install-Hiddify-app/
  source_party: first-party
- name: Linux
  scope: Vendor-supported AppImage, DEB, and RPM distribution; Linux process and path evidence is outside this Windows Store chart review.
  source: https://hiddify.com/app/How-to-install-Hiddify-app/
  source_party: first-party
indicators:
  binaries:
  - value: Hiddify.exe
    role: Main Windows desktop process named in the publisher's CMake build and MSIX packaging flow
    source: https://github.com/hiddify/hiddify-app/blob/main/windows/CMakeLists.txt
    source_party: first-party
  - value: HiddifyCoreEngine.exe
    role: Optional separate proxy engine in newer Windows builds; use with the main process or package identity
    source: https://github.com/hiddify/hiddify-app/blob/main/windows/CMakeLists.txt
    source_party: first-party
    detect: false
  - value: HiddifyAdmin.exe
    role: Elevation helper used to install the VPN service, not a persistent presence indicator
    source: https://github.com/hiddify/hiddify-app/blob/main/windows/CMakeLists.txt
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\Hiddify.App.Win_
    role: Expected MSIX package prefix derived from the published package identity; confirm the installed package folder before use
    source: https://github.com/hiddify/hiddify-app/blob/main/windows/packaging/msix/make_config.yaml
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# Hiddify ProxyVPN

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Hiddify). No exact Hiddify client product CPE was returned; components and protocols have separate vulnerability scope.

## Application brief

[Hiddify](https://hiddify.com/) is an open-source client for VPN and proxy connections. Users import a provider or self-hosted profile, select a proxy, and can route the entire device or selected traffic through it. The client supports VLESS, VMess, Trojan, WireGuard, and other protocols through its engine. The [publisher's Store release documentation](https://github.com/hiddify/hiddify-app/blob/main/docs/microsoft-store.md) identifies **Hiddify ProxyVPN** as the reserved Windows Store name and `Hiddify.App.Win` as the MSIX identity. The ranked [Microsoft Store item 9NDGWM32BNXK](https://www.microsoft.com/en-us/p/hiddify-proxyvpn/9ndgwm32bnxk) names Hiddify as publisher. This brief's executable evidence concerns the publisher's Windows build; validate the installed Store package version and identity before treating a process hit as that exact Store edition.

## Operating system support

The [publisher's installation guide](https://hiddify.com/app/How-to-install-Hiddify-app/) covers Windows, macOS, and Linux. The Windows Store MSIX is distinct from a direct EXE installer, portable ZIP, and the older `Hiddify.HiddifyNext` Store product. macOS and Linux are product support claims here, not additional completed chart OS detections.

## Endpoint footprint

The [Windows CMake build](https://github.com/hiddify/hiddify-app/blob/main/windows/CMakeLists.txt) sets `BINARY_NAME` to `Hiddify`, installs `HiddifyCoreEngine.exe` when available, and includes `HiddifyAdmin.exe` for VPN service elevation. Hunt for `Hiddify.exe` as the principal process, then corroborate with MSIX package inventory. The optional core and elevation helper are contextual process names and do not generate standalone hunts. The `Hiddify.App.Win` [MSIX identity](https://github.com/hiddify/hiddify-app/blob/main/windows/packaging/msix/make_config.yaml) implies a versioned WindowsApps package folder, but the exact installed path has not been observed in the reviewed sources; the prefix above is context only.

The macOS edition has a separate installation channel. A current Mac executable image and path were not established in this review, so the generated endpoint detections do not assert macOS presence.

## Network telemetry

Tunnel destinations depend on the imported profile or chosen free service. The [publisher's usage guide](https://hiddify.com/app/How-to-use-Hiddify-app/) describes subscription links, dynamically selected proxies, VPN and system-proxy modes, and optional sharing. No fixed Hiddify hostname uniquely establishes a connected client. Correlate `Hiddify.exe` with the local proxy listener, VPN interface changes, and actual remote destination in your environment; do not treat traffic to the project website as an agent beacon.

## Signing certificates

The [MSIX build configuration](https://github.com/hiddify/hiddify-app/blob/main/windows/packaging/msix/make_config.yaml) records package `Publisher: CN=8CB43675-F44B-4AA5-9372-E8727781BDC4`. This is a packaging identity, **not** an independently observed Authenticode signer for an installed `Hiddify.exe`. The [release pipeline notes](https://github.com/hiddify/hiddify-app/blob/main/docs/microsoft-store.md) say the Store re-signs submitted MSIX packages. Confirm the current executable and package signatures on an endpoint before applying a signer allowlist; no leaf certificate fingerprint is established here.

## Company and iconography

The [project site](https://hiddify.com/) presents Hiddify as an open-source client and server project. The reviewed sources do not establish a legal entity's founding year or country of incorporation, so both remain **not established** for this card. The repository's [Windows icon asset](https://github.com/hiddify/hiddify-app/blob/main/windows/runner/resources/app_icon.ico) and official site provide visual identity; an icon is not authentication evidence.

## Analyst notes

The client has legitimate privacy and censorship-circumvention uses, but a VPN tunnel can also bypass corporate egress inspection. `Hiddify.exe` is a presence lead, not proof of use or abuse. Investigate its package identity, execution path, parent, version, signature, imported profile source, and outbound connections. Distinguish the current `Hiddify.App.Win` product from the older `Hiddify.HiddifyNext` Store identity and direct installer channels.

## TPRM intake considerations

**Potential risk.** A configured VPN can route endpoint traffic through an operator outside the organization and may handle confidential proxy credentials and subscription URLs. Connection sharing could expose a local listener. Update and signing behavior varies between Store and directly downloaded packages.

**Questions and evidence to request.** Identify the profile provider and jurisdiction, permitted tunnel modes, DNS and kill-switch policy, logging and diagnostic retention, certificate and update channel, local listener exposure, split-tunnel rules, enterprise deployment controls, and how credentials and configuration are removed on offboarding. Obtain an installed-package and signature sample before approving a signer-based policy.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:30:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-scoped malware or vulnerability research story published in the six-month review window was verified for this Windows Store edition. Publisher release notes and old, platform-specific issue reports do not establish a current Windows Store vulnerability.

## Sources

- [Hiddify product site](https://hiddify.com/) (First party; purpose and branding)
- [Hiddify installation guide](https://hiddify.com/app/How-to-install-Hiddify-app/) (First party; supported desktop systems and channels)
- [Hiddify usage guide](https://hiddify.com/app/How-to-use-Hiddify-app/) (First party; traffic and profile behavior)
- [Microsoft Store listing 9NDGWM32BNXK](https://www.microsoft.com/en-us/p/hiddify-proxyvpn/9ndgwm32bnxk) (Third party; chart identity)
- [Microsoft Store release pipeline](https://github.com/hiddify/hiddify-app/blob/main/docs/microsoft-store.md) (First party; package identity and signing flow)
- [Windows CMake build](https://github.com/hiddify/hiddify-app/blob/main/windows/CMakeLists.txt) (First party; process names)
- [MSIX build configuration](https://github.com/hiddify/hiddify-app/blob/main/windows/packaging/msix/make_config.yaml) (First party; package identity and Publisher field)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Hiddify) (Third party; searched 2026-12-29 UTC)
