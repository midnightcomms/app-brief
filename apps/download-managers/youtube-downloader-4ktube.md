---
title: 4KTUBE
slug: youtube-downloader-4ktube
category: download-managers
summary: 4K YouTube Downloader – Download HD YouTube Videos, Playlists, and Music Instantly
vendor: Warlord Softwares
website: https://warlordsoftwares.com/trending-apps/4ktube-pro-best-youtube-video-downloader-linux/
chart_aliases:
- source_type: linux
  source_id: com.warlordsoftwares.youtube-downloader-4ktube
  name: 4KTUBE
  identity_source: https://flathub.org/apps/com.warlordsoftwares.youtube-downloader-4ktube
  corroboration_source: https://github.com/flathub/com.warlordsoftwares.youtube-downloader-4ktube/blob/master/com.warlordsoftwares.youtube-downloader-4ktube.yml
  scope_note: Exact ranked Flathub com.warlordsoftwares.youtube-downloader-4ktube Linux desktop package;
    other channels need separate endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact com.warlordsoftwares.youtube-downloader-4ktube Flathub desktop Flatpak; other distribution
    builds may use different executable paths.
  source: https://flathub.org/apps/com.warlordsoftwares.youtube-downloader-4ktube
  source_party: third-party
- name: Windows
  scope: Publisher Windows 10/11 desktop edition; executable and signer are not covered by this Linux
    Flatpak selector.
  source: https://warlordsoftwares.com/trending-apps/4ktube-pro-best-youtube-video-downloader-linux/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: python3
      role: Interpreter with required product-specific script-path marker
      source: https://warlordsoftwares.com/static/app_builds/flatpak/FLATPAK_4KTUBE.tar.gz
      source_party: first-party
      command_line_marker: /app/4ktube/4ktube.py
      require_marker: true
    paths:
    - value: /app/4ktube/4ktube.py
      role: Python application script copied from the SHA-256 pinned vendor archive
      source: https://github.com/flathub/com.warlordsoftwares.youtube-downloader-4ktube/blob/master/com.warlordsoftwares.youtube-downloader-4ktube.yml
      source_party: third-party
      detect: false
    - value: /app/bin/4ktube.sh
      role: Flatpak shell launcher; context only
      source: https://github.com/flathub/com.warlordsoftwares.youtube-downloader-4ktube/blob/master/com.warlordsoftwares.youtube-downloader-4ktube.yml
      source_party: third-party
      detect: false
recent_research: []
---

# 4KTUBE

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=4KTUBE). The reviewed NVD search returned no exact current CPE for 4KTUBE scoped to this linux package. Similar names, other editions, hardware, and dependencies are excluded.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/com.warlordsoftwares.youtube-downloader-4ktube) and [package manifest](https://github.com/flathub/com.warlordsoftwares.youtube-downloader-4ktube/blob/master/com.warlordsoftwares.youtube-downloader-4ktube.yml) establish the ranked Linux desktop identity. 4KTUBE is a desktop video and playlist downloader. This proprietary-tagged Flatpak installs its launcher under /app/bin and application content under /app/4ktube. Its Qt WebEngine configuration explicitly disables Chromium sandboxing inside the Flatpak.

## Operating system support

This card covers Linux through the exact Flathub desktop package com.warlordsoftwares.youtube-downloader-4ktube. The [publisher product page](https://warlordsoftwares.com/trending-apps/4ktube-pro-best-youtube-video-downloader-linux/) also documents a Windows 10/11 desktop edition. Its executable path and signer are not covered by this Linux Flatpak review.

## Endpoint footprint

The manifest copies the SHA-256 pinned vendor archive under /app/4ktube and installs its flatpak/4ktube.sh launcher in /app/bin. Inspection of that exact archive shows the launcher uses /bin/sh and execs python3 /app/4ktube/4ktube.py. Hunt for a python3 process with that exact script path in the command line; the bare interpreter or script basename alone is too broad. Confirm the installed ref, remote, commit, and process lineage before attributing a hit.

## Network telemetry

Video, playlist, and media-CDN destinations vary with user input. Do not treat a generic video-site domain as package-specific presence; confirm the package ref and launcher.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [Flathub listing](https://flathub.org/apps/com.warlordsoftwares.youtube-downloader-4ktube) attributes this package to Warlord Softwares. The [listed application icon](https://dl.flathub.org/media/com/warlordsoftwares/youtube-downloader-4ktube/f618ae5f85bea88f8bbe00e01bc132c7/icons/128x128/com.warlordsoftwares.youtube-downloader-4ktube.png) is a visual identity cue, not an endpoint detector. Publisher attribution on a store listing does not by itself prove that the exact Flatpak ID is vendor controlled. The [publisher product page](https://warlordsoftwares.com/trending-apps/4ktube-pro-best-youtube-video-downloader-linux/) names Rishabh Bhardwaj as the developer and gives a Dehradun, Uttarakhand, India contact location. This is a publisher location, not a verified incorporation or founding date.

## Analyst notes

Use the exact Flatpak ID com.warlordsoftwares.youtube-downloader-4ktube with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** The client fetches remote media and writes to Downloads/Documents. Its embedded browser is configured with Chromium sandbox flags disabled; review local containment, update ownership, and allowed content.

**Questions and evidence to request.** Which media services and output folders are approved? What component update process covers Qt WebEngine and download dependencies? Are content rights and file scanning addressed? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T14:02:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware article in the six months before this review was verified for this exact application. This is a coverage statement, not a safety claim.

## Sources

- [Product or publisher homepage](https://warlordsoftwares.com/trending-apps/4ktube-pro-best-youtube-video-downloader-linux/) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/com.warlordsoftwares.youtube-downloader-4ktube) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/com.warlordsoftwares.youtube-downloader-4ktube/blob/master/com.warlordsoftwares.youtube-downloader-4ktube.yml) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Pinned vendor package](https://warlordsoftwares.com/static/app_builds/flatpak/FLATPAK_4KTUBE.tar.gz) (First party; process image or interpreter behavior; reviewed 2026-12-28 UTC)
- [4KTUBE publisher product page](https://warlordsoftwares.com/trending-apps/4ktube-pro-best-youtube-video-downloader-linux/) (First party; Windows support, developer identity and India contact; reviewed 2026-12-28 UTC)
