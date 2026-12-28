---
title: Upscayl
slug: upscayl
category: graphics
summary: Desktop AI image upscaler using local GPU processing and downloadable models.
vendor: Upscayl
website: https://upscayl.org/
chart_aliases:
- source_type: linux
  source_id: org.upscayl.Upscayl
  name: Upscayl
  identity_source: https://flathub.org/apps/org.upscayl.Upscayl
  corroboration_source: https://github.com/flathub/org.upscayl.Upscayl/blob/master/org.upscayl.Upscayl.yml
  scope_note: Exact Flathub org.upscayl.Upscayl desktop Flatpak. Other channels require a separate endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact Flathub org.upscayl.Upscayl desktop Flatpak; other Linux packaging may use different paths.
  source: https://flathub.org/apps/org.upscayl.Upscayl
  source_party: third-party
- name: Windows
  scope: Official Windows desktop download; no Windows endpoint selector reviewed here.
  source: https://upscayl.org/download
  source_party: first-party
- name: macOS
  scope: Official macOS desktop download; no Mac endpoint selector reviewed here.
  source: https://upscayl.org/download
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: upscayl
      role: Electron application image invoked by the Flatpak launcher
      source: https://github.com/flathub/org.upscayl.Upscayl/blob/master/org.upscayl.Upscayl.yml
      source_party: third-party
    - value: upscayl-run
      role: Installed Flatpak launcher script; short-lived wrapper
      source: https://github.com/flathub/org.upscayl.Upscayl/blob/master/org.upscayl.Upscayl.yml
      source_party: third-party
      detect: false
    paths:
    - value: /app/upscayl/upscayl
      role: Manifest launcher executes this unpacked Electron image
      source: https://github.com/flathub/org.upscayl.Upscayl/blob/master/org.upscayl.Upscayl.yml
      source_party: third-party
    - value: /app/bin/upscayl-run
      role: Manifest installs Flatpak wrapper here; context only
      source: https://github.com/flathub/org.upscayl.Upscayl/blob/master/org.upscayl.Upscayl.yml
      source_party: third-party
      detect: false
    - value: ~/.var/app/org.upscayl.Upscayl/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Upscayl

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Upscayl). The reviewed NVD search returned no exact current CPE for Upscayl scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[Upscayl](https://upscayl.org/) enlarges raster images using local AI models and GPU acceleration. The [Flatpak manifest](https://github.com/flathub/org.upscayl.Upscayl/blob/master/org.upscayl.Upscayl.yml) unpacks an upstream Linux release archive into `/app/upscayl`, then installs a separate `upscayl-run` launcher. Local image processing and optional model or update retrieval should be assessed as different data flows.

## Operating system support

This card covers the **Linux** Flathub package `org.upscayl.Upscayl`. [The listing](https://flathub.org/apps/org.upscayl.Upscayl) and [manifest](https://github.com/flathub/org.upscayl.Upscayl/blob/master/org.upscayl.Upscayl.yml) establish the package and delivery channel.  [Windows](https://upscayl.org/download) is also an upstream-supported desktop/server distribution, but its executable and path are not an active detector here. [macOS](https://upscayl.org/download) is also an upstream-supported desktop/server distribution, but its executable and path are not an active detector here.

## Endpoint footprint

The manifest creates `/app/bin/upscayl-run`; that script calls `zypak-wrapper /app/upscayl/upscayl`. Use the native Electron image and its path for presence, while treating `upscayl-run` as a launcher. Other upstream packaging can place the same image under a different path. The per-user Flatpak data directory is context only; confirm the installed ref, remote, commit, and executable path before attributing a process hit.

The upstream macOS build is separate from this Linux Flatpak; its executable path remains a research gap in this review.

## Network telemetry

The Flatpak grants shared network access and home-folder access. The manifest does not establish a unique service destination; model downloads and release checks should be verified from observed traffic rather than attributed from the product domain alone.

## Signing certificates

No Linux executable leaf certificate or product-specific signer subject was verified for this Flatpak. The [manifest](https://github.com/flathub/org.upscayl.Upscayl/blob/master/org.upscayl.Upscayl.yml) establishes a package source and build rule, not a code-signing leaf. Confirm the configured Flatpak remote and installed commit for package provenance.

## Company and iconography

The upstream Upscayl project publishes the application at upscayl.org, and the Flathub listing uses its stylized upscaling arrow/lettermark. A distinct corporate legal entity, founding year, and country were not verified.

## Analyst notes

Image files can contain sensitive business content. Confirm processing mode, local image and model paths, and any remote feature before treating network access as data upload.

## TPRM intake considerations

**Potential risk.** The Flatpak can read the home folder and access the network. User-supplied images and models may contain sensitive or untrusted content, and GPU workloads can affect endpoint capacity.

**Questions and evidence to request.** Determine image data classes, whether cloud features are used, approved model sources, retention and temporary-file handling, update channel, GPU requirements, and license obligations.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article published in the six months before this review was verified. This is a research coverage statement, not a safety guarantee.

## Sources

- [Publisher or project page](https://upscayl.org/) (First party; function and publisher identity; reviewed 2026-12-28 UTC)
- [Exact Flathub listing](https://flathub.org/apps/org.upscayl.Upscayl) (Third party; package identity, icon, summary, and delivery channel; reviewed 2026-12-28 UTC)
- [Exact Flathub manifest](https://github.com/flathub/org.upscayl.Upscayl/blob/master/org.upscayl.Upscayl.yml) (Third party; launch command, install rules, permissions, and source version; reviewed 2026-12-28 UTC)
- [Upstream source or project documentation](https://github.com/upscayl/upscayl) (First party; implementation and product scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; /app prefix and per-app data directory; reviewed 2026-12-28 UTC)
- [Official platform downloads](https://upscayl.org/download) (First party; Windows, macOS, and Linux desktop availability; reviewed 2026-12-28 UTC)
