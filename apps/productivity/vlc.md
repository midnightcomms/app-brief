---
title: VLC media player
slug: vlc
category: productivity
summary: Media player that opens local files, discs, and network streams across many codecs.
vendor: VideoLAN
website: https://www.videolan.org/vlc/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:15:19Z'
chart_aliases:
- source_type: linux
  source_id: org.videolan.VLC
  name: VLC
  identity_source: https://flathub.org/apps/org.videolan.VLC
  corroboration_source: https://github.com/flathub/org.videolan.VLC/blob/a0f425f6a9a8f2d11735cf6abf10c64821a50ea2/org.videolan.VLC.yaml
  scope_note: The Flathub VLC package app ID and VideoLAN source identify the VLC media player profiled here.
supported_os:
- name: Windows
  scope: Desktop player; feature and version support follow the linked vendor requirements.
  source: https://www.videolan.org/vlc/
- name: macOS
  scope: Desktop player; feature and version support follow the linked vendor requirements.
  source: https://www.videolan.org/vlc/
- name: Linux
  scope: Desktop player; feature and version support follow the linked vendor requirements.
  source: https://www.videolan.org/vlc/
- name: Android
  scope: Mobile player; feature and version support follow the linked vendor requirements.
  source: https://www.videolan.org/vlc/
- name: iOS
  scope: Mobile player; feature and version support follow the linked vendor requirements.
  source: https://www.videolan.org/vlc/
indicators:
  binaries:
  - value: vlc.exe
    role: Windows application process
    source: https://github.com/ScoopInstaller/Extras/blob/master/bucket/vlc.json
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: VLC
      role: macOS player image observed in third-party macOS application verification research
      source: https://objectivebythesea.org/v2/talks/OBTS_v2_Wardle.pdf
      source_party: third-party
    paths:
    - value: /Applications/VLC.app/Contents/MacOS/VLC
      role: macOS player executable path observed in the same research; verify installed build
      source: https://objectivebythesea.org/v2/talks/OBTS_v2_Wardle.pdf
      source_party: third-party
  Linux:
    processes:
    - value: vlc.bin
      role: VLC executable launched by the Flathub wrapper
      source: https://github.com/flathub/org.videolan.VLC/blob/a0f425f6a9a8f2d11735cf6abf10c64821a50ea2/vlc.sh
      source_party: third-party
    paths:
    - value: /app/bin/vlc.bin
      role: VLC executable path invoked by the Flathub wrapper
      source: https://github.com/flathub/org.videolan.VLC/blob/a0f425f6a9a8f2d11735cf6abf10c64821a50ea2/vlc.sh
      source_party: third-party
recent_research:
- title: DSA-6515-1 vlc security update
  url: https://lists.debian.org/debian-security-announce/2026/msg00428.html
  published_utc: '2026-09-25'
  scope_note: Debian reports VLC flaws CVE-2026-56711 and CVE-2026-73324 that can lead to code execution or denial of service
    when opening malformed media.
---

# VLC media player

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:videolan:vlc_media_player:*:*:*:*:*:*:*:*`, `cpe:2.3:a:videolan:vlc:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=VLC+media+player). The reviewed NVD application family identifies VLC media player; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[VLC media player](https://www.videolan.org/vlc/) is media player that opens local files, discs, and network streams across many codecs. It can retrieve network media and process untrusted multimedia content through installed codecs. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The community package manifest identifies `vlc.exe` on Windows. [Review the source](https://github.com/ScoopInstaller/Extras/blob/master/bucket/vlc.json) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

The [Flathub manifest](https://github.com/flathub/org.videolan.VLC/blob/a0f425f6a9a8f2d11735cf6abf10c64821a50ea2/org.videolan.VLC.yaml) (Third party) builds the `org.videolan.VLC` package and renames the compiled `/app/bin/vlc` to `/app/bin/vlc.bin`. Its [launch script](https://github.com/flathub/org.videolan.VLC/blob/a0f425f6a9a8f2d11735cf6abf10c64821a50ea2/vlc.sh) invokes `vlc.bin`. This path is inside the Flatpak sandbox; confirm the app ID and package version on the endpoint. [macOS application verification research](https://objectivebythesea.org/v2/talks/OBTS_v2_Wardle.pdf) (Third party) separately observes the `VLC` image at `/Applications/VLC.app/Contents/MacOS/VLC`; this is a Mac bundle path, not a Flathub path. Verify the installed app version and signature.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **VideoLAN** brand. The [official product site](https://www.videolan.org/vlc/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** External streams and untrusted media warrant patch and network-use review. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Media files, network stream addresses, playback history, and metadata. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [DSA-6515-1 vlc security update](https://lists.debian.org/debian-security-announce/2026/msg00428.html) — 2026-09-25 UTC. Debian reports VLC flaws CVE-2026-56711 and CVE-2026-73324 that can lead to code execution or denial of service when opening malformed media.
