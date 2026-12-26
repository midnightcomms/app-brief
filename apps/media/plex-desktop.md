---
title: Plex Desktop
slug: plex-desktop
category: media
summary: Plex's desktop media client for streaming and downloading content from Plex servers and services.
vendor: Plex, Inc.
website: https://www.plex.tv/
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
chart_aliases:
- source_type: linux
  source_id: tv.plex.PlexDesktop
  name: Plex
  identity_source: https://flathub.org/apps/tv.plex.PlexDesktop
  corroboration_source: https://github.com/flathub/tv.plex.PlexDesktop/blob/master/tv.plex.PlexDesktop.yml
  scope_note: Plex support identifies a Linux Flathub desktop client, while the exact Flathub manifest installs and launches the Plex client image. Plex Media Server and Plex HTPC are distinct products.
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop client tv.plex.PlexDesktop; process and path indicators are for this Flatpak, not Plex Media Server.
  source: https://flathub.org/apps/tv.plex.PlexDesktop
  source_party: third-party
- name: Windows
  scope: Plex supplies a separate Windows desktop client; no Windows package path or process is established in this brief.
  source: https://support.plex.tv/articles/downloads-on-desktop/
  source_party: first-party
- name: macOS
  scope: Plex supplies a separate Mac desktop client; its application bundle and process path are not reviewed here.
  source: https://support.plex.tv/articles/downloads-on-desktop/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: plex-bin
      role: Desktop media-client binary renamed by the exact Flathub manifest; require the full in-sandbox image path.
      command_line_marker: /app/bin/plex-bin
      require_marker: true
      source: https://github.com/flathub/tv.plex.PlexDesktop/blob/master/tv.plex.PlexDesktop.yml
      source_party: third-party
    paths:
    - value: /app/bin/plex-bin
      role: Actual Plex desktop client binary path after the Flatpak package's explicit rename.
      source: https://github.com/flathub/tv.plex.PlexDesktop/blob/master/tv.plex.PlexDesktop.yml
      source_party: third-party
      detect: false
    - value: /app/bin/Plex
      role: Launch wrapper selected by the manifest and desktop entry; context only because it invokes plex-bin.
      source: https://github.com/flathub/tv.plex.PlexDesktop/blob/master/tv.plex.PlexDesktop.yml
      source_party: third-party
      detect: false
recent_research: []
---

# Plex Desktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Plex+Desktop). The reviewed NVD search returned no exact current CPE for Plex Desktop scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[Plex Desktop](https://support.plex.tv/articles/downloads-on-desktop/) is a locally installed client for browsing and playing media from a Plex Media Server and Plex's content services. Plex documents [offline media downloads](https://support.plex.tv/articles/downloads-on-desktop/) for supported subscriptions and server versions. The ranked item is [Flathub `tv.plex.PlexDesktop`](https://flathub.org/apps/tv.plex.PlexDesktop), not the Plex Media Server daemon, Plex HTPC, or the browser-only web app. A running client does not prove local server installation or a particular library was accessed.

## Operating system support

Plex lists desktop applications for **Windows, macOS, and Linux** in its [download guidance](https://support.plex.tv/articles/windows-and-macos-intro-installation/) and [desktop support page](https://support.plex.tv/articles/downloads-on-desktop/). This brief covers the Linux Flatpak image. The Windows and macOS installers have no endpoint selectors here; obtain their process, path, and signer evidence separately before extending the hunt to those OSes.

## Endpoint footprint

The [Flathub listing](https://flathub.org/apps/tv.plex.PlexDesktop) says its app-ID ownership was verified using `plex.tv`. The [manifest](https://github.com/flathub/tv.plex.PlexDesktop/blob/master/tv.plex.PlexDesktop.yml) declares that exact app ID and `command: Plex`, copies Plex's Linux client distribution under `/app`, renames `/app/bin/Plex` to `/app/bin/plex-bin`, and places a launch wrapper at `/app/bin/Plex`. The [desktop entry](https://github.com/flathub/tv.plex.PlexDesktop/blob/master/tv.plex.PlexDesktop.desktop) executes `Plex`. The guarded detection targets the `plex-bin` image at `/app/bin/plex-bin`; confirm the installed Flatpak ID, remote, revision, and host OSTree path because the in-sandbox path may not be the host-visible filename.

The macOS client is a separate Plex distribution. Its current application bundle executable and installation path remain a research gap for this Linux Flatpak review.

## Network telemetry

The client can reach a local or remote Plex Media Server, and may contact Plex account and content services. [Plex support](https://support.plex.tv/articles/201543147-what-network-ports-do-i-need-to-allow-through-my-firewall-/) identifies TCP **32400** as the server's principal port and lists additional local discovery ports; those are server/protocol indicators shared by other clients, not proof this Flatpak is present. Pair process-owned connections with package evidence, the selected server, account session, and library actions. No fixed client-only hostname is emitted as a detector.

## Signing certificates

No sampled leaf executable signing certificate subject, issuer, serial, or fingerprint was established for the Linux Flatpak. [Flathub verified](https://flathub.org/apps/tv.plex.PlexDesktop) app-ID ownership against the Plex domain, which supports the package-publisher relationship but is not a file code signature. Verify the Flatpak remote signature, commit, and image hash on the installed endpoint.

## Company and iconography

Plex is operated by **Plex, Inc.**, a Delaware corporation, alongside Plex GmbH according to its [privacy policy](https://www.plex.tv/about/privacy-legal-apple/). [Third-party company history](https://en.wikipedia.org/wiki/Plex) dates Plex, Inc.'s incorporation to **2009** in the **United States**; the earlier Plex software project began separately. The [Plex company page](https://www.plex.tv/about/) and verified [Flathub listing](https://flathub.org/apps/tv.plex.PlexDesktop) show current branding and the client icon. Branding is not an endpoint identity control.

## Analyst notes

The `plex-bin` image is a media **client**. Do not infer an inbound Plex server, exposed TCP 32400 listener, or relevance of Plex Media Server vulnerabilities from its presence. Check the Flatpak app ID, process image, server destinations, user account, subscription, and whether downloaded media is stored on managed disks. A browser visit to Plex or a network connection to a Plex server can occur without this client.

## TPRM intake considerations

**Potential risk.** Users may stream or download personal or company media and expose library metadata, account details, and local cache to endpoint users or connected services. Connections to unmanaged media servers can cross organizational boundaries. The desktop client's media decoders and bundled web engine need timely patches, while Plex Media Server has separate higher-risk inbound exposure.

**Questions and evidence to request.** Identify approved servers and content types, Plex account ownership and MFA, offline-download permissions, cache retention and encryption, server discovery and remote-access policy, content licensing, telemetry and subprocessors, update ownership for the Flatpak and bundled libraries, signature validation, incident support, and offboarding of downloaded media and account tokens.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware or vulnerability report was verified as specifically affecting the **Plex Desktop client**. [Recent Plex2Shell coverage](https://www.bleepingcomputer.com/news/security/cisa-hackers-chain-plex-flaws-in-plex2shell-attacks-to-breach-servers/) is server-scoped and is linked only to explain the exclusion.

## Sources

- [Plex desktop downloads](https://support.plex.tv/articles/downloads-on-desktop/) and [desktop installation guidance](https://support.plex.tv/articles/windows-and-macos-intro-installation/) (First party; client function and OS scope; GET reviewed 2026-12-26 UTC)
- [Flathub Plex listing](https://flathub.org/apps/tv.plex.PlexDesktop) (Third party; exact Linux app ID, verified ownership, icon; GET reviewed 2026-12-26 UTC)
- [Flathub manifest](https://github.com/flathub/tv.plex.PlexDesktop/blob/master/tv.plex.PlexDesktop.yml) and [desktop entry](https://github.com/flathub/tv.plex.PlexDesktop/blob/master/tv.plex.PlexDesktop.desktop) (Third party; launch command, binary rename, and paths; GET reviewed 2026-12-26 UTC)
- [Plex network-port guidance](https://support.plex.tv/articles/201543147-what-network-ports-do-i-need-to-allow-through-my-firewall-/) (First party; server-side port scope; GET reviewed 2026-12-26 UTC)
- [Plex privacy policy](https://www.plex.tv/about/privacy-legal-apple/) (First party; legal entities; GET reviewed 2026-12-26 UTC)
- [Plex company history](https://en.wikipedia.org/wiki/Plex) (Third party; incorporation year; GET reviewed 2026-12-26 UTC)
