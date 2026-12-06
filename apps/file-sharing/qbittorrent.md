---
title: qBittorrent
slug: qbittorrent
category: file-sharing
summary: BitTorrent client with magnet links, trackers, and optional remote Web UI.
vendor: The qBittorrent Project
website: https://www.qbittorrent.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:19:22Z'
supported_os:
- name: Windows
  scope: Official desktop client; no Windows process path is inferred here.
  source: https://www.qbittorrent.org/download
  source_party: first-party
- name: macOS
  scope: Official desktop client; the macOS path below is observed in a user-submitted crash report.
  source: https://www.qbittorrent.org/download
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub package.
  source: https://flathub.org/apps/org.qbittorrent.qBittorrent
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: qbittorrent
      role: macOS desktop client process in a recent upstream crash report
      source: https://github.com/qbittorrent/qBittorrent/issues/25268
      source_party: third-party
    paths:
    - value: /Applications/qbittorrent.app/Contents/MacOS/qbittorrent
      role: macOS executable path in the same crash report; verify package placement
      source: https://github.com/qbittorrent/qBittorrent/issues/25268
      source_party: third-party
  Linux:
    processes:
    - value: qbittorrent
      role: Main Linux Flatpak process
      source: https://github.com/flathub/org.qbittorrent.qBittorrent/issues/223
      source_party: third-party
    paths:
    - value: /app/bin/qbittorrent
      role: Main Linux Flatpak executable image
      source: https://github.com/flathub/org.qbittorrent.qBittorrent/issues/223
      source_party: third-party
recent_research: []
---

# qBittorrent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=qbittorrent). An exact current NVD CPE for the qBittorrent Linux Flatpak build was not established in this review; do not match unrelated products or bundled components.

## Application brief

qBittorrent downloads and uploads files over the BitTorrent protocol using trackers, peer discovery, magnet links, and optional Web UI control. A single session can contact many peer IPs and expose locally held content to those peers. Torrent payloads and the client software need separate risk assessments. [Official product](https://www.qbittorrent.org/) (First party); [Flathub package](https://flathub.org/apps/org.qbittorrent.qBittorrent) (Third party).

## Operating system support

- **Windows:** Official desktop client; no Windows process path is inferred here. [Vendor source](https://www.qbittorrent.org/download) (first-party).
- **macOS:** Official desktop client; the process and path below are observed in a user-submitted crash report. [Vendor source](https://www.qbittorrent.org/download) (first-party).
- **Linux:** Reviewed Flathub package. [Store source](https://flathub.org/apps/org.qbittorrent.qBittorrent) (third-party).

## Endpoint footprint

A Flathub support issue identifies both `org.qbittorrent.qBittorrent` and `/app/bin/qbittorrent`; it also shows a package-specific configuration location under `~/.var/app/org.qbittorrent.qBittorrent/config/qBittorrent/`. The latter is a per-user data path and not a process-image detector. Native package installations may use `/usr/bin/qbittorrent`, outside this Flatpak-specific profile. The reviewed Linux process is `qbittorrent` and its executable path is `/app/bin/qbittorrent`. [Endpoint evidence](https://github.com/flathub/org.qbittorrent.qBittorrent/issues/223) (Third party). The Linux package does not establish Windows or macOS images. A separate [upstream macOS crash report](https://github.com/qbittorrent/qBittorrent/issues/25268) (Third party, user submitted) identifies `qbittorrent` at `/Applications/qbittorrent.app/Contents/MacOS/qbittorrent`; confirm installed build, path, and signature before attribution.

## Network telemetry

Expect tracker connections, peer traffic, DHT, and optional Web UI listeners when configured. Peer IPs and tracker domains are user- or torrent-specific and are unsuitable as fixed publisher indicators. Review listening ports, transfers, tracker list, initiating process, and configured download directory.

## Signing certificates

No product-specific code-signing certificate subject, serial, or fingerprint was established for this Linux Flatpak image. Verify the configured Flathub remote, installed app ID, build revision, and package provenance locally. Publisher display name is **The qBittorrent Project** from the [store listing](https://flathub.org/apps/org.qbittorrent.qBittorrent) (Third party); it is not a cryptographic signer assertion.

## Company and iconography

The Flathub listing attributes the product to the qBittorrent Project, an open-source maintainer community. A legally incorporated publisher and project founding location were not verified for this package. The product icon is visible in the official site and Flathub listing.

## Analyst notes

Presence alone does not establish an active torrent or unauthorized transfer. Check current transfers, upload ratio, data paths, Web UI exposure, peer connections, and whether a management interface has authentication enabled. Generated KQL, Sigma, and LogScale hunts use only the sourced Linux executable identity. They are presence leads and require endpoint context.

## TPRM intake considerations

**Potential risk.** Peer-to-peer transfer can disclose internal files, consume bandwidth, import malware, and create licensing exposure. Ask for approved use cases, Web UI access controls, permitted ports, tracker policy, data-loss prevention, transfer logging, and cleanup of downloaded files.

**Intake evidence to request.** Confirm the business owner, approved use, installation source and version, data classification, license, update owner, security contact, incident reporting route, and offboarding procedure. Record local Flatpak permissions and user overrides for the deployed build.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [qBittorrent official site](https://www.qbittorrent.org/) (First party)
- [Flathub product listing and icon](https://flathub.org/apps/org.qbittorrent.qBittorrent) (Third party)
- [Product and executable evidence](https://github.com/flathub/org.qbittorrent.qBittorrent/issues/223) (Third party)
- [NVD CPE keyword search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=qbittorrent) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
