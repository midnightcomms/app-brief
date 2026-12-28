---
title: Bootqt
slug: bootqt
category: utilities
summary: Linux GUI for writing bootable USB media and downloading distribution images.
vendor: Giant Pink Robots!
website: https://github.com/giantpinkrobots/bootqt
chart_aliases:
- source_type: linux
  source_id: io.github.giantpinkrobots.bootqt
  name: Bootqt
  identity_source: https://flathub.org/apps/io.github.giantpinkrobots.bootqt
  corroboration_source: https://github.com/flathub/io.github.giantpinkrobots.bootqt/blob/master/io.github.giantpinkrobots.bootqt.yml
  scope_note: Exact Flathub io.github.giantpinkrobots.bootqt Linux desktop package; no other distribution is implied
    by these endpoint selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact io.github.giantpinkrobots.bootqt Flathub desktop Flatpak. Other Linux distribution builds can have
    different paths.
  source: https://flathub.org/apps/io.github.giantpinkrobots.bootqt
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: python3
      role: Python interpreter running the exact Bootqt application script; require command-line marker
      source: https://github.com/giantpinkrobots/bootqt/blob/master/data/bootqt-launch.sh.in
      source_party: first-party
      command_line_marker: /app/lib/bootqt/bootqt.py
      require_marker: true
    paths:
    - value: /app/lib/bootqt/bootqt.py
      role: Exact Flatpak builds the upstream Meson rule that installs this Python file; command-line context only
      source: https://github.com/flathub/io.github.giantpinkrobots.bootqt/blob/master/io.github.giantpinkrobots.bootqt.yml
      source_party: third-party
      detect: false
    - value: /app/bin/bootqt-launch.sh
      role: Meson-installed shell launcher; context only, not a distinct native process image
      source: https://github.com/giantpinkrobots/bootqt/blob/master/meson.build
      source_party: first-party
      detect: false
    - value: ~/.var/app/io.github.giantpinkrobots.bootqt/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Bootqt

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Bootqt). The reviewed NVD search returned no exact current CPE for Bootqt scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/io.github.giantpinkrobots.bootqt) identifies `io.github.giantpinkrobots.bootqt` as a Linux desktop package. [Its package manifest](https://github.com/flathub/io.github.giantpinkrobots.bootqt/blob/master/io.github.giantpinkrobots.bootqt.yml) supplies the executable build and launch scope. Bootqt creates bootable USB drives from image files, can fetch Linux distribution releases, and can install Ventoy for multiboot media. The exact Flatpak builds a Python-based Qt application with Meson. Image downloads and removable-media writes are separate functions and should be logged independently.

## Operating system support

Verified desktop availability for this product: **Linux**. This card's endpoint selectors cover only the Linux Flathub package `io.github.giantpinkrobots.bootqt`. Native builds and alternative Linux package channels need separate executable, path, and signer review before they can generate OS-specific presence detections.

## Endpoint footprint

The upstream Meson rule installs `bootqt-launch.sh` to the Flatpak binary directory and installs `bootqt.py` under `/app/lib/bootqt`. The [launch template](https://github.com/giantpinkrobots/bootqt/blob/master/data/bootqt-launch.sh.in) invokes Python with `/app/lib/bootqt/bootqt.py`; the safe process selector is therefore `python3` **only with** that exact command-line marker. The manifest grants host filesystem, device and network access for image and media operations.

Reviewed Linux process or launch evidence: `python3`. Reviewed package paths: `/app/lib/bootqt/bootqt.py`, `/app/bin/bootqt-launch.sh`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/io.github.giantpinkrobots.bootqt/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

## Network telemetry

Bootqt can download distribution images and Ventoy resources in addition to reading local images. Those destinations vary by selected distribution and mirror; a Bootqt installation should be attributed from the guarded Python command line and Flatpak ref, not an image mirror alone.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/io.github.giantpinkrobots.bootqt/blob/master/io.github.giantpinkrobots.bootqt.yml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

The Giant Pink Robots! project repository is the product source and displays its pink boot-drive artwork. The Flathub package metadata uses the same project identity but is a separate distribution channel. The [Flathub listing](https://flathub.org/apps/io.github.giantpinkrobots.bootqt) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** Writing arbitrary images or installing a multiboot loader to USB can overwrite data and create unapproved boot media. The package also has broad host, device and network permissions.

**Questions and evidence to request.** Identify approved image and Ventoy sources, hash-verification procedure, removable-media policy, UDisks or direct-device permissions, download retention, and the operator responsible for release updates.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No date-verified, product-specific security or malware article from the preceding six months was identified during this review. This is a coverage finding, not a claim that the product is safe.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/io.github.giantpinkrobots.bootqt) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/io.github.giantpinkrobots.bootqt/blob/master/io.github.giantpinkrobots.bootqt.yml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Executable or launch rule](https://github.com/giantpinkrobots/bootqt/blob/master/meson.build) (First party; exact executable name or install location; reviewed 2026-12-28 UTC)
- [Publisher product page](https://github.com/giantpinkrobots/bootqt) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
- [Bootqt launch template](https://github.com/giantpinkrobots/bootqt/blob/master/data/bootqt-launch.sh.in) (First party; Python executable invocation and exact application script marker; reviewed 2026-12-28 UTC)
