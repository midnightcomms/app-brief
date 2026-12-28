---
title: Mullvad Browser
slug: mullvad-browser
category: browsers
summary: Free the internet from mass surveillance
vendor: Mullvad VPN AB
website: https://mullvad.net/browser
chart_aliases:
- source_type: linux
  source_id: net.mullvad.MullvadBrowser
  name: Mullvad Browser
  identity_source: https://flathub.org/apps/net.mullvad.MullvadBrowser
  corroboration_source: https://github.com/flathub/net.mullvad.MullvadBrowser/blob/master/net.mullvad.MullvadBrowser.yml
  scope_note: Exact ranked Flathub net.mullvad.MullvadBrowser Linux desktop package; other channels need
    separate endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact net.mullvad.MullvadBrowser Flathub desktop Flatpak; other distribution builds may use different
    executable paths.
  source: https://flathub.org/apps/net.mullvad.MullvadBrowser
  source_party: third-party
- name: Windows
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://mullvad.net/en/download/browser/windows
  source_party: first-party
- name: macOS
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://mullvad.net/en/download/browser/macos
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: mullvadbrowser.real
      role: Native process image at a product-specific Flatpak path
      source: https://cdn.mullvad.net/browser/16.0.4/mullvad-browser-linux-x86_64-16.0.4.tar.xz
      source_party: first-party
    paths:
    - value: /app/lib/mullvad-browser/mullvadbrowser.real
      role: Native browser image in SHA-256 pinned vendor archive copied to this Flatpak path
      source: https://cdn.mullvad.net/browser/16.0.4/mullvad-browser-linux-x86_64-16.0.4.tar.xz
      source_party: first-party
      detect: true
    - value: /app/bin/mullvad-browser
      role: Generated Flatpak launch wrapper; context only
      source: https://github.com/flathub/net.mullvad.MullvadBrowser/blob/master/net.mullvad.MullvadBrowser.yml
      source_party: third-party
      detect: false
    - value: /app/lib/mullvad-browser/start-mullvad-browser
      role: Bundled browser shell launch script; context only
      source: https://cdn.mullvad.net/browser/16.0.4/mullvad-browser-linux-x86_64-16.0.4.tar.xz
      source_party: first-party
      detect: false
recent_research:
- title: Mullvad Browser 16.0
  url: https://mullvad.net/en/blog/2026/11/6/mullvad-browser-160
  published_utc: '2026-11-06'
  scope_note: Publisher release notes discuss the Firefox ESR transition security/privacy audit, DNS changes,
    and stable Linux ARM support; this is a release security note, not an exploit report.
---

# Mullvad Browser

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Mullvad+Browser). The reviewed NVD search returned no exact current CPE for Mullvad Browser scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/net.mullvad.MullvadBrowser) and [package manifest](https://github.com/flathub/net.mullvad.MullvadBrowser/blob/master/net.mullvad.MullvadBrowser.yml) establish the ranked Linux desktop identity. Mullvad Browser is a privacy-oriented browser developed with the Tor Project to reduce tracking and fingerprinting. This Flatpak bundles the browser under /app/lib/mullvad-browser and installs a launcher that executes the bundled start script. It is a browser distribution; it does not itself route traffic over Tor.

## Operating system support

This card covers Linux through the exact Flathub desktop package net.mullvad.MullvadBrowser. The [publisher platform page](https://mullvad.net/en/download/browser/windows) also documents Windows and macOS desktop releases. Their endpoint executable names, install paths, and signing identities remain unreviewed here.

## Endpoint footprint

The manifest moves the SHA-256 pinned Mullvad Browser archive into /app/lib/mullvad-browser and installs a wrapper at /app/bin/mullvad-browser. That wrapper calls start-mullvad-browser. Inspection of the exact pinned x86_64 and ARM64 vendor archives identifies the native mullvadbrowser.real image under the bundled Browser directory; use /app/lib/mullvad-browser/mullvadbrowser.real as the package-scoped selector. The wrapper and start script are launch context only. Confirm the installed ref, remote, commit, and process lineage before attributing a hit.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

The browser can visit arbitrary user-selected sites. A Mullvad domain may identify downloads or updates but does not by itself establish browser use. Confirm the Flatpak ID and browser launch context.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [publisher history](https://mullvad.net/en/about) identifies Mullvad VPN AB, its parent Amagicom AB, founders Fredrik Strömberg and Daniel Berntsson, and a March 2009 VPN-service launch. It dates the Mullvad Browser collaboration with the Tor Project to April 2023; the VPN-service date is not the browser founding date. Mullvad lists a Gothenburg, Sweden address. The [browser listing icon](https://flathub.org/apps/net.mullvad.MullvadBrowser) is a visual identity cue, not an executable detector.

## Analyst notes

Use the exact Flatpak ID net.mullvad.MullvadBrowser with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** Privacy controls can reduce conventional web telemetry. Browser downloads, external sites, extension policy, and data handling need the same intake review as any managed browser.

**Questions and evidence to request.** Will use be allowed alongside the managed browser? Which extensions, downloads, and update channels are permitted? Is VPN use required or prohibited? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Mullvad Browser 16.0](https://mullvad.net/en/blog/2026/11/6/mullvad-browser-160) (2026-11-06; first party). Publisher release notes discuss the Firefox ESR transition security/privacy audit, DNS changes, and stable Linux ARM support; this is a release security note, not an exploit report.

## Sources

- [Product or publisher homepage](https://mullvad.net/browser) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/net.mullvad.MullvadBrowser) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/net.mullvad.MullvadBrowser/blob/master/net.mullvad.MullvadBrowser.yml) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Publisher platform support](https://mullvad.net/en/download/browser/macos) (First party; Windows and macOS desktop availability; reviewed 2026-12-28 UTC)
- [Publisher release notes: Mullvad Browser 16.0](https://mullvad.net/en/blog/2026/11/6/mullvad-browser-160) (First party; scoped security finding; reviewed 2026-12-28 UTC)
- [Pinned vendor package](https://cdn.mullvad.net/browser/16.0.4/mullvad-browser-linux-x86_64-16.0.4.tar.xz) (First party; process image or interpreter behavior; reviewed 2026-12-28 UTC)
- [Pinned ARM64 Mullvad Browser archive](https://cdn.mullvad.net/browser/16.0.4/mullvad-browser-linux-aarch64-16.0.4.tar.xz) (First party; SHA-256 verified native image name for ARM64; reviewed 2026-12-28 UTC)
- [Mullvad company history](https://mullvad.net/en/about) (First party; founders, service timeline and browser launch; reviewed 2026-12-28 UTC)
