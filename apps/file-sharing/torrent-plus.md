---
title: Torrent+
slug: torrent-plus
category: file-sharing
summary: Windows Store BitTorrent client supporting torrent files and magnet links.
vendor: better app
website: https://www.microsoft.com/bg-bg/p/torrent/9nrlsxztvrk5
updated: '2026-12-07'
updated_utc: '2026-12-07T03:38:04Z'
supported_os:
- name: Windows
  scope: Native Microsoft Store package 9NRLSXZTVRK5; other distributions or platforms require separate evidence.
  source: https://www.microsoft.com/bg-bg/p/torrent/9nrlsxztvrk5
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: torrent.exe
    role: Product-specific Store executable; require matching package path
    source: https://www.bleepingcomputer.com/forums/t/817424/persistent-malware-malicious-scheduled-tasks-ssh-powershell-survive-frst/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\53058betterapp.TorrentDownloader-_
    role: Versioned Microsoft Store package root; validate full family suffix
    source: https://www.bleepingcomputer.com/forums/t/817424/persistent-malware-malicious-scheduled-tasks-ssh-powershell-survive-frst/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Torrent+

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Torrent+Downloader+HD). NVD keyword CPE lookup returned no exact record for this Store package or the better app Torrent Downloader HD listing.

## Application brief

The Microsoft Store description calls the product Torrent Downloader HD and says it accepts torrent files and magnet links, selects files within a torrent, and shares pieces through the BitTorrent protocol. The chart label is Torrent+; both map to Store ID 9NRLSXZTVRK5 and package 53058betterapp.TorrentDownloader-. This is not qBittorrent or an unrelated client named Torrent. [Store listing](https://www.microsoft.com/bg-bg/p/torrent/9nrlsxztvrk5) (third-party distribution metadata); [publisher catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NRLSXZTVRK5?market=BG&languages=en-US) (third-party package metadata).

## Endpoint footprint

A July 2026 FRST remediation post includes firewall rules for torrent.exe at 53058betterapp.torrentdownloader-_1.1.1.0_x64__90ct3cgs7yy6a\torrentdw\apps\torrent\torrent.exe. The rules are historical and marked No File, so they are not proof of a current install or live peer traffic. [Endpoint source](https://www.bleepingcomputer.com/forums/t/817424/persistent-malware-malicious-scheduled-tasks-ssh-powershell-survive-frst/) (third-party observation). Hunt for `torrent.exe` only when the process path begins `C:\Program Files\WindowsApps\53058betterapp.TorrentDownloader-_` and then confirm the complete family suffix `90ct3cgs7yy6a`. The file name on its own is insufficient attribution.

## Operating system support

The reviewed product identity is the Windows Store listing [9NRLSXZTVRK5](https://www.microsoft.com/bg-bg/p/torrent/9nrlsxztvrk5). This card does not claim macOS or Linux native binaries. Web or mobile use, where offered by the publisher, is a different presence question.

## Network telemetry

BitTorrent sessions can contact tracker services and many changing peer IPs over TCP and UDP; magnet discovery can add DHT traffic. The reviewed firewall entries permit a path but do not prove a peer connection. No fixed product-controlled hostname was verified, so hunt by the guarded executable, then examine destination diversity, protocol, bytes, and downloaded file context.

## Signing certificates

The Microsoft catalog records a package publisher and a PublisherCertificateName identity, but the reviewed endpoint evidence does not establish a human-readable signer for this executable or a certificate fingerprint. Verify the installed AppX and PE signatures before trusting a signer rule.

## Company and iconography

Microsoft Store records name the publisher “better app” and date this listing to 31 August 2023. A legal entity, founding date, and country were not verified. Use Store art for the product icon and keep the publisher display name separate from a measured file signer.

## Analyst notes

The generic torrent.exe name is collision prone. Require the 53058betterapp.TorrentDownloader-_ package prefix and, where available, the complete package family. A firewall allow rule with “No File” indicates stale configuration, not running software.

## TPRM intake considerations

**Potential risk.** Peer-to-peer transfer can expose device IPs and transfer untrusted or copyrighted files. The client may create large inbound/outbound flows and download executable payloads. Review acceptable use, data egress, copyright, and malware controls.

**Questions and evidence to request.** Require a documented business use, approved torrent sources, egress and bandwidth policy, content licensing, endpoint scanning of downloaded files, tracker and peer telemetry retention, update channel, package signer validation, and removal plan.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:38:04Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month threat-intelligence or security article was verified as specifically assessing this exact Store package. Similar product names, generic platform advisories, and diagnostic posts are not assigned as product incidents without scope confirmation.

## Sources

- [Microsoft Store product description](https://www.microsoft.com/bg-bg/p/torrent/9nrlsxztvrk5) (Third party)
- [Microsoft package and release metadata](https://displaycatalog.mp.microsoft.com/v7.0/products/9NRLSXZTVRK5?market=BG&languages=en-US) (Third party)
- [FRST executable and package path observation](https://www.bleepingcomputer.com/forums/t/817424/persistent-malware-malicious-scheduled-tasks-ssh-powershell-survive-frst/) (Third party)
- [NVD CPE lookup](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Torrent+Downloader+HD) (Third party)
