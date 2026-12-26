---
title: Transmission
slug: transmission
category: file-sharing
summary: BitTorrent peer-to-peer download and upload client using the GTK desktop interface.
vendor: The Transmission Project
website: https://transmissionbt.com/
chart_aliases:
- source_type: linux
  source_id: com.transmissionbt.Transmission
  name: Transmission
  identity_source: https://flathub.org/apps/com.transmissionbt.Transmission
  corroboration_source: https://github.com/transmission/transmission/blob/main/gtk/CMakeLists.txt
  scope_note: Exact stable Flathub com.transmissionbt.Transmission package. Distribution and other release channels
    need separate endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact com.transmissionbt.Transmission Flathub desktop Flatpak; other packaging can use different executable
    paths.
  source: https://flathub.org/apps/com.transmissionbt.Transmission
  source_party: third-party
- name: Windows
  scope: Upstream native release; executable and signer not covered by this Linux Flatpak selector.
  source: https://transmissionbt.com/download.html
  source_party: first-party
- name: macOS
  scope: Upstream native release; executable and signer not covered by this Linux Flatpak selector.
  source: https://transmissionbt.com/download.html
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: transmission-gtk
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/com.transmissionbt.Transmission/blob/master/com.transmissionbt.Transmission.json
      source_party: third-party
    paths:
    - value: /app/bin/transmission-gtk
      role: Upstream CMake installs transmission-gtk into CMAKE_INSTALL_BINDIR
      source: https://github.com/transmission/transmission/blob/main/gtk/CMakeLists.txt
      source_party: first-party
    - value: ~/.var/app/com.transmissionbt.Transmission/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Transmission

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:transmissionbt:transmission:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Transmission). NVD dictionary names the Transmission product family. Compare affected versions and the exact linux package before attributing a vulnerability; the CPE is not a package receipt.

## Application brief

[The Flathub listing](https://flathub.org/apps/com.transmissionbt.Transmission) and [exact package manifest](https://github.com/flathub/com.transmissionbt.Transmission/blob/master/com.transmissionbt.Transmission.json) establish the Linux desktop product identity. Transmission is a BitTorrent client with peer discovery, magnet links, encrypted peer transport, and local download management. The exact ranked item is the GTK Linux Flatpak `com.transmissionbt.Transmission`; it is distinct from the Qt build and the headless daemon. Flathub marks this package community provided and unverified by the Transmission Project.

## Operating system support

This card covers the **Linux** desktop Flatpak `com.transmissionbt.Transmission`. The [package listing](https://flathub.org/apps/com.transmissionbt.Transmission) and [manifest](https://github.com/flathub/com.transmissionbt.Transmission/blob/master/com.transmissionbt.Transmission.json) establish that OS and channel. Other Linux distribution builds may differ. Transmission publishes native Windows and macOS releases. The reviewed selector covers only the GTK Linux Flatpak. Other editions, including the daemon and Qt interface, need separate paths. The official Windows MSI signing arrangement described on the download page does not establish a signer for this community Flatpak.

## Endpoint footprint

The exact manifest declares `com.transmissionbt.Transmission`, command `transmission-gtk`, and CMake options that build the GTK interface while disabling the daemon, utility tools, and macOS interface. The expected Flatpak GUI image is `/app/bin/transmission-gtk`. Distinguish it from `transmission-daemon` and other package variants. The manifest grants host filesystem and network access; confirm the installed ref before attributing activity. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/com.transmissionbt.Transmission/`; that folder is context rather than an executable indicator.

## Network telemetry

BitTorrent intentionally contacts trackers, DHT nodes, and peers on changing addresses and ports. Magnet links and torrent content determine remote endpoints; no exclusive vendor domain proves installation. Correlate `transmission-gtk`, protocol patterns, local listening port, downloaded torrent metadata, and authorized business use.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/com.transmissionbt.Transmission/blob/master/com.transmissionbt.Transmission.json) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

The Transmission Project develops the upstream application. Its gear-and-download style icon appears on the Flathub page, but the exact Flathub package is explicitly unverified and community maintained. No separate incorporated publisher or founding year/country was verified from the reviewed product sources.

## Analyst notes

Use the exact Flatpak ID `com.transmissionbt.Transmission` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** Peer-to-peer sharing can expose the organization’s public IP address, upload content, and consume bandwidth. Downloaded files may carry malware or licensing risk; broad host file access increases the stakes.

**Questions and evidence to request.** Determine approved torrent use, content provenance and licensing review, download directories, upload and seeding policy, listening ports, proxy/VPN requirements, malware scanning, package origin, and patch responsibility.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-26 through 2026-12-26 UTC and mention this product explicitly; checked 2026-12-26T21:28:01Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-149681](https://nvd.nist.gov/vuln/detail/CVE-2026-149681) | 2026-12-10 | Transmission 3.00 and 4.0.0 before 4.1.5 contains an out-of-bounds read vulnerability in libtransmission block handling that fails to validate received piece indexes and offsets. Malicious BitTorrent peers or web seed controllers can send out-of-range PIECE messages or oversized web seed responses to crash the client or exhaust memory. | 8.7 (v4.0, HIGH) |

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://transmissionbt.com/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/com.transmissionbt.Transmission) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/com.transmissionbt.Transmission/blob/master/com.transmissionbt.Transmission.json) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/transmission/transmission) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [Upstream desktop downloads](https://transmissionbt.com/download.html) (First party; Windows and macOS support; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/transmission/transmission/blob/main/gtk/CMakeLists.txt) (First party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
