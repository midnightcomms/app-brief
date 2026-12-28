---
title: Jellyfin Server
slug: jellyfin-server
category: media
summary: Self-hosted media server with local web interface, streaming, and transcoding.
vendor: Jellyfin Project
website: https://jellyfin.org/
chart_aliases:
- source_type: linux
  source_id: org.jellyfin.JellyfinServer
  name: Jellyfin Server
  identity_source: https://flathub.org/apps/org.jellyfin.JellyfinServer
  corroboration_source: https://github.com/flathub/org.jellyfin.JellyfinServer/blob/master/org.jellyfin.JellyfinServer.yml
  scope_note: Exact Flathub org.jellyfin.JellyfinServer desktop Flatpak. Other channels require a separate endpoint
    review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact Flathub org.jellyfin.JellyfinServer desktop Flatpak; other Linux packaging may use different paths.
  source: https://flathub.org/apps/org.jellyfin.JellyfinServer
  source_party: third-party
- name: Windows
  scope: Official Windows server download; no Windows endpoint selector reviewed here.
  source: https://jellyfin.org/downloads/server/
  source_party: first-party
- name: macOS
  scope: Official macOS server download; no Mac endpoint selector reviewed here.
  source: https://jellyfin.org/downloads/server/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: jellyfin
      role: Self-contained .NET server image started by exact Flatpak launcher
      source: https://github.com/flathub/org.jellyfin.JellyfinServer/blob/master/org.jellyfin.JellyfinServer.yml
      source_party: third-party
    - value: jellyfin.sh
      role: Flatpak health-check launcher; contextual script
      source: https://github.com/flathub/org.jellyfin.JellyfinServer/blob/master/org.jellyfin.JellyfinServer.yml
      source_party: third-party
      detect: false
    paths:
    - value: /app/bin/jellyfin
      role: Manifest publishes Jellyfin.Server as a self-contained binary to /app/bin
      source: https://github.com/flathub/org.jellyfin.JellyfinServer/blob/master/org.jellyfin.JellyfinServer.yml
      source_party: third-party
    - value: /app/bin/jellyfin.sh
      role: Manifest installs health-check launcher here; context only
      source: https://github.com/flathub/org.jellyfin.JellyfinServer/blob/master/org.jellyfin.JellyfinServer.yml
      source_party: third-party
      detect: false
    - value: ~/.var/app/org.jellyfin.JellyfinServer/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: Memory exhaustion and SSRF via external references in user-supplied SVG images
  url: https://github.com/jellyfin/jellyfin/security/advisories/GHSA-cf3c-8m59-2vhx
  published_utc: '2026-09-22'
  scope_note: Upstream advisory affects server versions below 12.0; the reviewed Flatpak manifest targets 12.4,
    so assess actual installed version.
  third_party: false
- title: Path traversal in the virtual-folder management endpoints allows deletion and relocation of arbitrary directories
  url: https://github.com/jellyfin/jellyfin/security/advisories/GHSA-6828-c7cx-hvqm
  published_utc: '2026-09-22'
  scope_note: Upstream server advisory affects versions below 12.0; verify version and administrator exposure.
  third_party: false
- title: Broken access control in session remote-control API
  url: https://github.com/jellyfin/jellyfin/security/advisories/GHSA-4vx8-xhc9-qg6x
  published_utc: '2026-09-22'
  scope_note: Upstream server advisory; verify the affected version and remote-control feature before applying to
    this Flatpak.
  third_party: false
---

# Jellyfin Server

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:jellyfin:jellyfin:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Jellyfin). NVD names the Jellyfin server family. The Flathub build is a separate distribution; verify its server version and reachable features for each CVE.

## Application brief

[Jellyfin](https://jellyfin.org/) organizes a self-hosted media library and streams content to clients through a web interface and API. The [exact Flathub package](https://flathub.org/apps/org.jellyfin.JellyfinServer) bundles the server, web UI, transcoding components, and optional plugin extension points. Its [manifest](https://github.com/flathub/org.jellyfin.JellyfinServer/blob/master/org.jellyfin.JellyfinServer.yml) builds a self-contained .NET server rather than merely opening the web dashboard.

## Operating system support

This card covers the **Linux** Flathub package `org.jellyfin.JellyfinServer`. [The listing](https://flathub.org/apps/org.jellyfin.JellyfinServer) and [manifest](https://github.com/flathub/org.jellyfin.JellyfinServer/blob/master/org.jellyfin.JellyfinServer.yml) establish the package and delivery channel.  [Windows](https://jellyfin.org/downloads/server/) is also an upstream-supported desktop/server distribution, but its executable and path are not an active detector here. [macOS](https://jellyfin.org/downloads/server/) is also an upstream-supported desktop/server distribution, but its executable and path are not an active detector here.

## Endpoint footprint

The manifest publishes `Jellyfin.Server.csproj` as a self-contained binary into `/app/bin` and installs `/app/bin/jellyfin.sh`. The [launcher](https://github.com/flathub/org.jellyfin.JellyfinServer/blob/master/data/jellyfin.sh) executes `jellyfin` and probes local health; the long-lived image is `/app/bin/jellyfin`. Separate it from Jellyfin Desktop and remote clients. The per-user Flatpak data directory is context only; confirm the installed ref, remote, commit, and executable path before attributing a process hit.

The upstream macOS build is separate from this Linux Flatpak; its executable path remains a research gap in this review.

## Network telemetry

The launcher defaults to local HTTP port `8096`, HTTPS port `8920`, and `/health`. The package shares network access and can reach media metadata services or clients according to configuration. Those ports are configuration defaults, not exclusive product signatures; inspect listen address, reverse proxy, TLS, user accounts, and plugin traffic.

## Signing certificates

No Linux executable leaf certificate or product-specific signer subject was verified for this Flatpak. The [manifest](https://github.com/flathub/org.jellyfin.JellyfinServer/blob/master/org.jellyfin.JellyfinServer.yml) establishes a package source and build rule, not a code-signing leaf. Confirm the configured Flatpak remote and installed commit for package provenance.

## Company and iconography

Jellyfin is a volunteer-built open-source project rather than a verified incorporated vendor in this review. The purple Jellyfin triangular media mark is shown on its official and Flathub pages. The [official project history](https://jellyfin.org/docs/general/about/) dates the volunteer project to **December 2018**; no country for a legal entity was established.

## Analyst notes

An installed server may run without an interactive desktop. Verify whether it is exposed beyond localhost, which users can administer it, the installed version, plugin list, and media directory permissions.

## TPRM intake considerations

**Potential risk.** A media server can expose libraries, account data, and host files to network users; media parsers, plugins, reverse proxies, and transcoding expand attack surface.

**Questions and evidence to request.** Request network exposure diagram, authentication and admin roles, TLS/reverse-proxy configuration, library ACLs, plugin approval, backup and recovery, update ownership, log retention, and vulnerability response.

## CVEs published in the past six months

**Verified NVD product mentions: at least 5.** These CVEs were published from 2026-06-28 through 2026-12-28 UTC and mention this product explicitly; checked 2026-12-28T14:02:43Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-152860](https://nvd.nist.gov/vuln/detail/CVE-2026-152860) | 2026-12-15 | Jellyfin through 12.4 contains a missing authorization vulnerability that allows authenticated Live TV users to bypass parental controls by supplying arbitrary UserId values to POST /LiveTv/Programs. Attackers can send another user's id or omit UserId so rating, unrated item and tag restrictions are skipped, exposing hidden guide entries. | 5.3 (v4.0, MEDIUM) |
| [CVE-2026-126499](https://nvd.nist.gov/vuln/detail/CVE-2026-126499) | 2026-11-11 | Jellyfin before 12.0 contains a path traversal vulnerability in the DELETE /Library/VirtualFolders and POST /Library/VirtualFolders/Name endpoints that allows attackers to delete or move directories via unvalidated library names. Unauthenticated attackers can supply names like .. or absolute paths before setup completes to recursively delete the data… | 8.3 (v4.0, HIGH) |
| [CVE-2026-119551](https://nvd.nist.gov/vuln/detail/CVE-2026-119551) | 2026-10-30 | Jellyfin through 12.4 contains an authorization bypass vulnerability in SuggestionsController.GetSuggestions that allows authenticated non-administrator users to bypass library and parental restrictions by omitting the userId parameter. Attackers can repeatedly call GET /Items/Suggestions without userId to enumerate restricted items, including IDs and… | 7.1 (v4.0, HIGH) |
| [CVE-2026-119550](https://nvd.nist.gov/vuln/detail/CVE-2026-119550) | 2026-10-30 | Jellyfin through 12.4 contains an information disclosure vulnerability in PlaylistsController.GetPlaylist that allows authenticated users to read hidden item IDs by requesting public or shared playlists. Restricted or parental-controlled users can obtain GUIDs of inaccessible library items from unfiltered playlist ItemIds and then stream that hidden media. | 5.1 (v4.0, MEDIUM) |
| [CVE-2026-119549](https://nvd.nist.gov/vuln/detail/CVE-2026-119549) | 2026-10-30 | Jellyfin through 12.4 contains a server-side request forgery vulnerability that lets authenticated users bypass SvgSecurityValidator by embedding gzip-compressed SVG in non-SVG image data URIs. Attackers can upload such profile images via POST /UserImage, then trigger unauthenticated rendering via GET /UserImage to fetch internal URLs, read local image… | 7.1 (v4.0, HIGH) |

## Threat intelligence and security research

- [Memory exhaustion and SSRF via external references in user-supplied SVG images](https://github.com/jellyfin/jellyfin/security/advisories/GHSA-cf3c-8m59-2vhx) — 2026-09-22 UTC. Upstream advisory affects server versions below 12.0; the reviewed Flatpak manifest targets 12.4, so assess actual installed version.
- [Path traversal in the virtual-folder management endpoints allows deletion and relocation of arbitrary directories](https://github.com/jellyfin/jellyfin/security/advisories/GHSA-6828-c7cx-hvqm) — 2026-09-22 UTC. Upstream server advisory affects versions below 12.0; verify version and administrator exposure.
- [Broken access control in session remote-control API](https://github.com/jellyfin/jellyfin/security/advisories/GHSA-4vx8-xhc9-qg6x) — 2026-09-22 UTC. Upstream server advisory; verify the affected version and remote-control feature before applying to this Flatpak.

## Sources

- [Publisher or project page](https://jellyfin.org/) (First party; function and publisher identity; reviewed 2026-12-28 UTC)
- [Exact Flathub listing](https://flathub.org/apps/org.jellyfin.JellyfinServer) (Third party; package identity, icon, summary, and delivery channel; reviewed 2026-12-28 UTC)
- [Exact Flathub manifest](https://github.com/flathub/org.jellyfin.JellyfinServer/blob/master/org.jellyfin.JellyfinServer.yml) (Third party; launch command, install rules, permissions, and source version; reviewed 2026-12-28 UTC)
- [Upstream source or project documentation](https://jellyfin.org/docs/) (First party; implementation and product scope; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; /app prefix and per-app data directory; reviewed 2026-12-28 UTC)
- [Flatpak server launcher](https://github.com/flathub/org.jellyfin.JellyfinServer/blob/master/data/jellyfin.sh) (Third party; local HTTP ports and self-contained server launch; reviewed 2026-12-28 UTC)
- [Memory exhaustion and SSRF via external references in user-supplied SVG images](https://github.com/jellyfin/jellyfin/security/advisories/GHSA-cf3c-8m59-2vhx) (First party; product-scoped security research; reviewed 2026-12-28 UTC)
- [Path traversal in the virtual-folder management endpoints allows deletion and relocation of arbitrary directories](https://github.com/jellyfin/jellyfin/security/advisories/GHSA-6828-c7cx-hvqm) (First party; product-scoped security research; reviewed 2026-12-28 UTC)
- [Broken access control in session remote-control API](https://github.com/jellyfin/jellyfin/security/advisories/GHSA-4vx8-xhc9-qg6x) (First party; product-scoped security research; reviewed 2026-12-28 UTC)
- [Official server downloads](https://jellyfin.org/downloads/server/) (First party; Linux, Windows, and macOS server availability; reviewed 2026-12-28 UTC)
- [Jellyfin project history](https://jellyfin.org/docs/general/about/) (First party; project start in December 2018; reviewed 2026-12-28 UTC)
