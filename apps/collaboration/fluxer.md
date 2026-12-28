---
title: Fluxer
slug: fluxer
category: collaboration
summary: Desktop instant messaging client with text, voice, video, and screen sharing.
vendor: Fluxer Platform AB
website: https://fluxer.com/
chart_aliases:
- source_type: linux
  source_id: app.fluxer.Fluxer
  name: Fluxer
  identity_source: https://flathub.org/apps/app.fluxer.Fluxer
  corroboration_source: https://github.com/flathub/app.fluxer.Fluxer/blob/master/app.fluxer.Fluxer.yml
  scope_note: Exact Flathub app.fluxer.Fluxer desktop Flatpak. Other channels require a separate endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact Flathub app.fluxer.Fluxer desktop Flatpak; other Linux packaging may use different paths.
  source: https://flathub.org/apps/app.fluxer.Fluxer
  source_party: third-party
- name: Windows
  scope: Official Windows desktop download; no Windows endpoint selector reviewed here.
  source: https://fluxer.com/download
  source_party: first-party
- name: macOS
  scope: Official macOS desktop download; no Mac endpoint selector reviewed here.
  source: https://fluxer.com/download
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: fluxer
      role: Native Electron image executed by exact Flatpak wrapper
      source: https://github.com/flathub/app.fluxer.Fluxer/blob/master/app.fluxer.Fluxer.sh
      source_party: third-party
    - value: app.fluxer.Fluxer
      role: Flatpak launcher script; contextual command
      source: https://github.com/flathub/app.fluxer.Fluxer/blob/master/app.fluxer.Fluxer.yml
      source_party: third-party
      detect: false
    paths:
    - value: /app/fluxer/fluxer
      role: Exact wrapper executes this packaged image
      source: https://github.com/flathub/app.fluxer.Fluxer/blob/master/app.fluxer.Fluxer.sh
      source_party: third-party
    - value: /app/bin/app.fluxer.Fluxer
      role: Manifest installs launcher here; context only
      source: https://github.com/flathub/app.fluxer.Fluxer/blob/master/app.fluxer.Fluxer.yml
      source_party: third-party
      detect: false
    - value: ~/.var/app/app.fluxer.Fluxer/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Fluxer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Fluxer). The reviewed NVD search returned no exact current CPE for Fluxer scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

[Fluxer](https://fluxer.com/) is an instant messaging and voice/video collaboration service. Its [Flatpak manifest](https://github.com/flathub/app.fluxer.Fluxer/blob/master/app.fluxer.Fluxer.yml) builds the desktop Electron client from the upstream `fluxerapp/fluxer` source and packages text messaging, media, calling, and screen-sharing interfaces. This card covers that Linux client, not a browser visit to the service.

## Operating system support

This card covers the **Linux** Flathub package `app.fluxer.Fluxer`. [The listing](https://flathub.org/apps/app.fluxer.Fluxer) and [manifest](https://github.com/flathub/app.fluxer.Fluxer/blob/master/app.fluxer.Fluxer.yml) establish the package and delivery channel.  [Windows](https://fluxer.com/download) is also an upstream-supported desktop client, but its executable and path are not an active detector here. [macOS](https://fluxer.com/download) is also an upstream-supported desktop client, but its executable and path are not an active detector here.

## Endpoint footprint

The manifest installs `app.fluxer.Fluxer.sh` as `/app/bin/app.fluxer.Fluxer`; the [wrapper](https://github.com/flathub/app.fluxer.Fluxer/blob/master/app.fluxer.Fluxer.sh) executes `/app/fluxer/fluxer` through zypak. The native image name `fluxer` needs the exact path and package ref to separate it from unrelated names. The per-user Flatpak data directory is context only; confirm the installed ref, remote, commit, and executable path before attributing a process hit.

The upstream macOS build is separate from this Linux Flatpak; its executable path remains a research gap in this review.

## Network telemetry

The Flatpak has shared network access plus PipeWire, microphone/audio, and smart-card socket permissions. Chat content, attachments, calls, and screen share are plausible data flows to the service; no exclusive hostname list was verified from this package, so correlate with process and account session.

## Signing certificates

No Linux executable leaf certificate or product-specific signer subject was verified for this Flatpak. The [manifest](https://github.com/flathub/app.fluxer.Fluxer/blob/master/app.fluxer.Fluxer.yml) establishes a package source and build rule, not a code-signing leaf. Confirm the configured Flatpak remote and installed commit for package provenance.

[Official verification guidance](https://fluxer.com/help/verify-fluxer-download) names **Fluxer Platform AB** as the signer of Windows releases and says macOS releases are notarized. Those statements concern upstream native downloads, not a verified Linux Flatpak leaf certificate.

## Company and iconography

[Fluxer company information](https://fluxer.com/company-information) names **Fluxer Platform AB**, a Swedish limited company founded in **2025**, with Hampus Kraft as owner and CEO. Its main service is operated by that company; the [hosting statement](https://fluxer.com/help/hosting) says primary data is currently stored in Germany while voice and edge flows can cross other regions. The current icon is the Fluxer logo on the official site and Flathub listing, not a package receipt.

## Analyst notes

Review active calls and shared screens separately from text/attachment events. A generic service-domain hit could come from a browser; use the packaged executable and ref for endpoint attribution.

## TPRM intake considerations

**Potential risk.** Messages, files, audio, video, and screen content can carry confidential information to external participants and service infrastructure.

**Questions and evidence to request.** Request data-processing terms, hosting regions, encryption and retention details, admin controls, guest and external-organization policy, account lifecycle, screen-share defaults, audit export, and incident notification.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article published in the six months before this review was verified. This is a research coverage statement, not a safety guarantee.

## Sources

- [Publisher or project page](https://fluxer.com/) (First party; function and publisher identity; reviewed 2026-12-28 UTC)
- [Exact Flathub listing](https://flathub.org/apps/app.fluxer.Fluxer) (Third party; package identity, icon, summary, and delivery channel; reviewed 2026-12-28 UTC)
- [Exact Flathub manifest](https://github.com/flathub/app.fluxer.Fluxer/blob/master/app.fluxer.Fluxer.yml) (Third party; launch command, install rules, permissions, and source version; reviewed 2026-12-28 UTC)
- [Upstream source or project documentation](https://github.com/fluxerapp/fluxer) (First party; implementation and product scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; /app prefix and per-app data directory; reviewed 2026-12-28 UTC)
- [Flatpak launcher script](https://github.com/flathub/app.fluxer.Fluxer/blob/master/app.fluxer.Fluxer.sh) (Third party; native Electron image path; reviewed 2026-12-28 UTC)
- [Official desktop downloads](https://fluxer.com/download) (First party; Windows, macOS, and Linux desktop availability; reviewed 2026-12-28 UTC)
- [Company information](https://fluxer.com/company-information) (First party; legal publisher, 2025 founding, Sweden; reviewed 2026-12-28 UTC)
- [Hosting information](https://fluxer.com/help/hosting) (First party; regional data-flow caveat; reviewed 2026-12-28 UTC)
- [Download verification](https://fluxer.com/help/verify-fluxer-download) (First party; upstream Windows signer name and Mac notarization; reviewed 2026-12-28 UTC)
