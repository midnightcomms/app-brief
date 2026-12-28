---
title: Popsicle
slug: popsicle
category: utilities
summary: Linux utility that writes one image to multiple USB devices with optional verification.
vendor: System76
website: https://github.com/pop-os/popsicle
chart_aliases:
- source_type: linux
  source_id: com.system76.Popsicle
  name: Popsicle
  identity_source: https://flathub.org/apps/com.system76.Popsicle
  corroboration_source: https://github.com/flathub/com.system76.Popsicle/blob/master/com.system76.Popsicle.yaml
  scope_note: Exact Flathub com.system76.Popsicle Linux desktop package; no other distribution is implied by these
    endpoint selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact com.system76.Popsicle Flathub desktop Flatpak. Other Linux distribution builds can have different
    paths.
  source: https://flathub.org/apps/com.system76.Popsicle
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: popsicle-gtk
      role: GTK desktop executable named by exact Flatpak command and upstream Makefile
      source: https://github.com/pop-os/popsicle/blob/1.3.1/Makefile
      source_party: first-party
    paths:
    - value: /app/bin/popsicle-gtk
      role: Makefile bindir from prefix=/app and GTK_BIN install target
      source: https://github.com/pop-os/popsicle/blob/1.3.1/Makefile
      source_party: first-party
    - value: ~/.var/app/com.system76.Popsicle/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Popsicle

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Popsicle). The reviewed NVD search returned no exact current CPE for Popsicle scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/com.system76.Popsicle) identifies `com.system76.Popsicle` as a Linux desktop package. [Its package manifest](https://github.com/flathub/com.system76.Popsicle/blob/master/com.system76.Popsicle.yaml) supplies the executable build and launch scope. Popsicle flashes an ISO or IMG image to multiple connected USB devices in parallel. Its GTK interface can display progress and verify the write with an MD5 or SHA-256 checksum. The Flatpak uses the System76 source archive and `make install prefix=/app`.

## Operating system support

Verified desktop availability for this product: **Linux**. This card's endpoint selectors cover only the Linux Flathub package `com.system76.Popsicle`. Native builds and alternative Linux package channels need separate executable, path, and signer review before they can generate OS-specific presence detections.

## Endpoint footprint

The manifest runs `make install prefix=/app`; the upstream release Makefile sets `bindir=$(prefix)/bin` and installs the GTK executable under that directory. The Flatpak command is `popsicle-gtk`. It requests `org.freedesktop.UDisks2` system-bus access for removable-media operations, so endpoint review should also inspect UDisks2 activity.

Reviewed Linux process or launch evidence: `popsicle-gtk`. Reviewed package paths: `/app/bin/popsicle-gtk`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/com.system76.Popsicle/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

## Network telemetry

No `--share=network` permission appears in the reviewed Flatpak manifest. USB write activity, source image path, UDisks2 authorization, and checksum verification matter more than network telemetry for this package.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/com.system76.Popsicle/blob/master/com.system76.Popsicle.yaml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

System76 develops Popsicle in its Pop!_OS organization; the project artwork and icon are published with the source and displayed by Flathub. The [Flathub listing](https://flathub.org/apps/com.system76.Popsicle) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** Image writing can overwrite removable media and may be used to prepare unapproved boot media or copy sensitive disk images.

**Questions and evidence to request.** Set approved image sources and hashes, authorized USB media and user roles, UDisks2 policy, logging of device writes, and a process for verifying and disposing of flashed media.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No date-verified, product-specific security or malware article from the preceding six months was identified during this review. This is a coverage finding, not a claim that the product is safe.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/com.system76.Popsicle) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/com.system76.Popsicle/blob/master/com.system76.Popsicle.yaml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Executable or launch rule](https://github.com/pop-os/popsicle/blob/1.3.1/Makefile) (First party; exact executable name or install location; reviewed 2026-12-28 UTC)
- [Publisher product page](https://github.com/pop-os/popsicle) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
- [Upstream release Makefile](https://github.com/pop-os/popsicle/blob/1.3.1/Makefile) (First party; GTK executable and /app/bin install derivation; reviewed 2026-12-28 UTC)
