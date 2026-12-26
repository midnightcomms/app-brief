---
title: Déjà Dup Backups
slug: deja-dup-backups
category: productivity
summary: Linux backup and restore client supporting encrypted local and remote backup destinations.
vendor: Michael Terry / GNOME
website: https://dejadup.org/
chart_aliases:
- source_type: linux
  source_id: org.gnome.DejaDup
  name: Déjà Dup Backups
  identity_source: https://flathub.org/apps/org.gnome.DejaDup
  corroboration_source: https://fossies.org/linux/deja-dup/app/meson.build
  scope_note: Exact stable Flathub org.gnome.DejaDup package. Distribution and other release channels need separate
    endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact org.gnome.DejaDup Flathub desktop Flatpak; other packaging can use different executable paths.
  source: https://flathub.org/apps/org.gnome.DejaDup
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: deja-dup
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/org.gnome.DejaDup/blob/master/org.gnome.DejaDup.yaml
      source_party: third-party
    paths:
    - value: /app/bin/deja-dup
      role: Versioned Déjà Dup source archive shows the deja-dup executable install rule; expected Flatpak image
      source: https://fossies.org/linux/deja-dup/app/meson.build
      source_party: third-party
    - value: ~/.var/app/org.gnome.DejaDup/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Déjà Dup Backups

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=D%C3%A9j%C3%A0+Dup+Backups). The reviewed NVD search returned no exact current CPE for Déjà Dup Backups scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/org.gnome.DejaDup) and [exact package manifest](https://github.com/flathub/org.gnome.DejaDup/blob/master/org.gnome.DejaDup.yaml) establish the Linux desktop product identity. Déjà Dup provides scheduled, encrypted incremental backups and restore through a desktop interface. Its documentation and Flathub listing describe local and remote destinations, including cloud accounts. The exact chart package is `org.gnome.DejaDup`; the `restic` backend and storage provider are separate products.

## Operating system support

This card covers the **Linux** desktop Flatpak `org.gnome.DejaDup`. The [package listing](https://flathub.org/apps/org.gnome.DejaDup) and [manifest](https://github.com/flathub/org.gnome.DejaDup/blob/master/org.gnome.DejaDup.yaml) establish that OS and channel. Other Linux distribution builds may differ. Native Windows and macOS endpoint indicators were not verified for this exact package and are not claimed here.

## Endpoint footprint

The exact Flatpak manifest declares `org.gnome.DejaDup`, command `deja-dup`, a Meson build, `/app/bin` for packaged helpers, host filesystem access, and network access. The expected application launcher is `/app/bin/deja-dup` under the Flatpak prefix; validate the executable image on the installed ref because backends such as Restic can also run and are not distinctive proof of the GUI. The per-user Flatpak data root is contextual. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/org.gnome.DejaDup/`; that folder is context rather than an executable indicator.

## Network telemetry

Configured remote backup targets can include cloud object storage, network shares, or a user-selected server. No single endpoint covers all installations; network traffic can carry encrypted backup archives and metadata. Correlate the initiating process, configured destination, backup schedule, and volume before attributing a transfer.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/org.gnome.DejaDup/blob/master/org.gnome.DejaDup.yaml) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

The Flathub listing credits Michael Terry, while GNOME presents Déjà Dup in its application ecosystem. The backup icon is shown on the product and Flathub pages. An incorporated Déjà Dup publisher and its founding year/country were not established.

## Analyst notes

Use the exact Flatpak ID `org.gnome.DejaDup` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** The manifest permits broad filesystem access and network access; backups can contain full copies of sensitive files. Encryption and key recovery determine whether data is protected and recoverable.

**Questions and evidence to request.** Document backup scope and exclusions, destination geography, encryption algorithm and key custody, account permissions, restore testing, retention/deletion, provider subprocesses, package channel, and incident response for compromised backup credentials.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://dejadup.org/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.gnome.DejaDup) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/org.gnome.DejaDup/blob/master/org.gnome.DejaDup.yaml) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://gitlab.gnome.org/World/deja-dup) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://fossies.org/linux/deja-dup/app/meson.build) (Third party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
