---
title: Raspberry Pi Imager
slug: raspberry-pi-imager
category: utilities
summary: Raspberry Pi Imaging utility
vendor: Raspberry Pi Ltd
website: https://github.com/raspberrypi/rpi-imager
chart_aliases:
- source_type: linux
  source_id: org.raspberrypi.rpi-imager
  name: Raspberry Pi Imager
  identity_source: https://flathub.org/apps/org.raspberrypi.rpi-imager
  corroboration_source: https://github.com/flathub/org.raspberrypi.rpi-imager/blob/master/org.raspberrypi.rpi-imager.yaml
  scope_note: Exact ranked Flathub org.raspberrypi.rpi-imager Linux desktop package; other channels need
    separate endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact org.raspberrypi.rpi-imager Flathub desktop Flatpak; other distribution builds may use different
    executable paths.
  source: https://flathub.org/apps/org.raspberrypi.rpi-imager
  source_party: third-party
- name: Windows
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://www.raspberrypi.com/documentation/computers/imager.html
  source_party: first-party
- name: macOS
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://www.raspberrypi.com/documentation/computers/imager.html
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: rpi-imager
      role: Native executable image
      source: https://github.com/raspberrypi/rpi-imager/blob/59702384339f6096b9b84c98935384564a705fd1/src/linux/PlatformPackaging.cmake
      source_party: first-party
    paths:
    - value: /app/bin/rpi-imager
      role: Exact installed executable path for this Flatpak
      source: https://github.com/raspberrypi/rpi-imager/blob/59702384339f6096b9b84c98935384564a705fd1/src/linux/PlatformPackaging.cmake
      source_party: first-party
recent_research:
- title: Raspberry Pi Imager v2.1.0 release notes
  url: https://github.com/raspberrypi/rpi-imager/releases/tag/v2.1.0
  published_utc: '2026-12-14'
  scope_note: Upstream release describes privilege separation and helper hardening. The ranked Flatpak
    explicitly disables the Linux helper, so its helper findings must not be directly attributed to this
    package.
---

# Raspberry Pi Imager

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Raspberry+Pi+Imager). The reviewed NVD search returned no exact current CPE for Raspberry Pi Imager scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/org.raspberrypi.rpi-imager) and [package manifest](https://github.com/flathub/org.raspberrypi.rpi-imager/blob/master/org.raspberrypi.rpi-imager.yaml) establish the ranked Linux desktop identity. Raspberry Pi Imager fetches an operating-system catalog and writes selected images to SD cards or USB media. The exact Flatpak builds the upstream GUI, whose Linux packaging rule installs rpi-imager in bin. The manifest grants network and broad device access and explicitly disables its own telemetry and Linux helper for this package.

## Operating system support

This card covers Linux through the exact Flathub desktop package org.raspberrypi.rpi-imager. The [publisher platform page](https://www.raspberrypi.com/documentation/computers/imager.html) also documents Windows and macOS desktop releases. Their endpoint executable names, install paths, and signing identities remain unreviewed here.

## Endpoint footprint

The manifest declares rpi-imager and builds the pinned upstream source with CMake. Upstream src/linux/PlatformPackaging.cmake installs its rpi-imager target to bin under the Flatpak /app prefix, producing /app/bin/rpi-imager. This Flatpak disables its separate Linux privileged helper. Confirm the Flatpak ref, installation scope, remote, commit, and process lineage. A process hit is a presence lead, not proof of authorization.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

The application can download an image catalog and OS image files from Raspberry Pi or other selected sources. Network bytes and removable-device write events are the key context; the exact package path remains the presence selector.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [publisher terms](https://www.raspberrypi.com/terms-and-conditions/) identify Raspberry Pi Ltd as incorporated in England and Wales with a Cambridge registered office. That identifies the UK legal publisher; the founding year of this exact entity was not established here. The [listed Imager icon](https://flathub.org/apps/org.raspberrypi.rpi-imager) is visual branding, not a process indicator.

## Analyst notes

Use the exact Flatpak ID org.raspberrypi.rpi-imager with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** The tool can overwrite removable media and fetch operating system images. Managed systems need controls for target selection, image provenance, and device handling.

**Questions and evidence to request.** Who can image removable devices? Which OS images and sources are approved? How are image checksums, removable-media custody, and accidental overwrites handled? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Raspberry Pi Imager v2.1.0 release notes](https://github.com/raspberrypi/rpi-imager/releases/tag/v2.1.0) (2026-12-14; first party). The release describes privileged-writer hardening on native distributions. The ranked Flatpak explicitly disables that Linux helper, so its architecture and affectedness differ.

## Sources

- [Product or publisher homepage](https://github.com/raspberrypi/rpi-imager) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.raspberrypi.rpi-imager) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/org.raspberrypi.rpi-imager/blob/master/org.raspberrypi.rpi-imager.yaml) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Upstream executable install rule](https://github.com/raspberrypi/rpi-imager/blob/59702384339f6096b9b84c98935384564a705fd1/src/linux/PlatformPackaging.cmake) (First party; executable build/install behavior, matched to the manifest source; reviewed 2026-12-28 UTC)
- [Publisher platform support](https://www.raspberrypi.com/documentation/computers/imager.html) (First party; Windows and macOS desktop availability; reviewed 2026-12-28 UTC)
- [Raspberry Pi Imager v2.1.0 release notes](https://github.com/raspberrypi/rpi-imager/releases/tag/v2.1.0) (First party; security architecture and package-scope caveat; reviewed 2026-12-28 UTC)
- [Raspberry Pi Ltd legal terms](https://www.raspberrypi.com/terms-and-conditions/) (First party; UK incorporation and Cambridge office; reviewed 2026-12-28 UTC)
