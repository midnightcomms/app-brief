---
title: Steam Link
slug: steam-link
category: gaming
summary: Valve's remote game streaming client for viewing and controlling games running on a Steam host.
vendor: Valve Corporation
website: https://store.steampowered.com/remoteplay
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
chart_aliases:
- source_type: linux
  source_id: com.valvesoftware.SteamLink
  name: Steam Link
  identity_source: https://flathub.org/apps/com.valvesoftware.SteamLink
  corroboration_source: https://store.steampowered.com/remoteplay
  scope_note: Valve's Remote Play page links Linux users to the exact Flathub Steam Link package. Its packaging manifest installs bin/steamlink at /app/bin; this is a client, not Steam Link hardware or firmware.
supported_os:
- name: Linux
  scope: Reviewed verified Flathub desktop client com.valvesoftware.SteamLink and its /app/bin/steamlink image.
  source: https://flathub.org/apps/com.valvesoftware.SteamLink
  source_party: third-party
- name: Windows
  scope: Valve supplies a separate Windows Steam Link client; no Windows installation path or process is asserted here.
  source: https://store.steampowered.com/remoteplay
  source_party: first-party
- name: macOS
  scope: Valve links a separate Mac App Store client; its bundle image is outside this Linux review.
  source: https://store.steampowered.com/remoteplay
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: steamlink
      role: Valve-supplied Steam Link client image installed by the exact Flathub manifest; confirm the Flatpak app ID.
      source: https://github.com/flathub/com.valvesoftware.SteamLink/blob/beta/com.valvesoftware.SteamLink.yml
      source_party: third-party
    paths:
    - value: /app/bin/steamlink
      role: In-sandbox executable path explicitly installed by the current Flathub package manifest and desktop launcher.
      source: https://github.com/flathub/com.valvesoftware.SteamLink/blob/beta/com.valvesoftware.SteamLink.yml
      source_party: third-party
    - value: ~/.var/app/com.valvesoftware.SteamLink/
      role: Flatpak per-user data root inferred from Flatpak convention; context only, not execution proof.
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Steam Link

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Steam+Link). The reviewed NVD search returned no exact current CPE for Steam Link scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[Steam Link](https://store.steampowered.com/remoteplay) is a client for streaming video and audio from a computer running Steam and sending controller, keyboard, or mouse input back to that host. A paired remote host performs game execution; the client provides display and input. Valve's page links a [Linux Flathub build](https://flathub.org/apps/com.valvesoftware.SteamLink) under exact ID `com.valvesoftware.SteamLink`. Steam Link hardware, the Steam desktop client, and the Remote Play Together feature are related but different inventory subjects.

## Operating system support

Valve links **Windows, Linux, and macOS** Steam Link clients from its [Remote Play page](https://store.steampowered.com/remoteplay), in addition to mobile and TV devices. Only the Linux Flatpak is researched here. The macOS bundle and Windows installer require their own package-specific path and signer review; their process names are not inferred from `/app/bin/steamlink`.

## Endpoint footprint

The [Flathub listing](https://flathub.org/apps/com.valvesoftware.SteamLink) says Valve's ownership of the app ID was manually verified. The [package manifest](https://github.com/flathub/com.valvesoftware.SteamLink/blob/beta/com.valvesoftware.SteamLink.yml) declares `com.valvesoftware.SteamLink`, command `steamlink`, and explicitly installs the supplied `bin/steamlink` binary into `/app/bin`. The [desktop launcher](https://github.com/flathub/com.valvesoftware.SteamLink/blob/beta/com.valvesoftware.SteamLink.desktop) executes `/app/bin/steamlink`. The generated Linux hunts use the process name and full in-sandbox image path; match the installed Flatpak remote, app ID, revision, and host OSTree image path before attributing a hit. The user-data root is a Flatpak convention and not a standalone presence signal.

The separate macOS Steam Link client is supported by Valve, but its current app-bundle process and path remain a research gap in this Linux package review.

## Network telemetry

Steam Link connects to a Steam host selected by the user. [Valve's Remote Play support](https://help.steampowered.com/en/faqs/view/0689-74B8-92AC-10F2?l=english) documents discovery on UDP 27036 and streaming using UDP 27031/27036 and TCP 27036/27037, subject to network setup. These ports are shared by Steam Remote Play components and do not prove this Linux app is installed. Correlate the guarded client process with its destination host, pairing, session time, and Steam account; no vendor domain is asserted as an exclusive presence detector.

## Signing certificates

No installed Linux executable leaf certificate subject, issuer, serial, or fingerprint was verified. The [Flathub ownership check](https://flathub.org/apps/com.valvesoftware.SteamLink) supports package publisher identity but is not the file's code-signing certificate. Validate the Flatpak remote signature, commit, and binary hash on a managed endpoint.

## Company and iconography

[Valve's press page](https://www.valvesoftware.com/en/press) says the company was **founded in 1996** and is based in **Bellevue, Washington, United States**. Valve's [Remote Play page](https://store.steampowered.com/remoteplay) and verified [Flathub listing](https://flathub.org/apps/com.valvesoftware.SteamLink) provide current Steam Link artwork. The logo and Valve publisher display are analyst orientation, not substitutes for app ID and image verification.

## Analyst notes

Steam Link is a remote-control and streaming **client**, but it is not a fleet support or RMM agent. A local process hit does not prove a completed pairing or active stream. Investigate unusual host destinations, account ownership, off-hours use, input control, and whether the host was approved. Exclude Steam desktop client, other Remote Play tools, and physical Steam Link firmware from this app's CVE and process scope.

## TPRM intake considerations

**Potential risk.** The client can display a remote computer's screen and send input to it. That may expose game-session content, desktop notifications, credentials, or other data visible on the host; network egress and pairing can cross enterprise boundaries. Controller and microphone permissions may vary by device and configuration.

**Questions and evidence to request.** Identify approved hosts and networks, Steam account ownership, pairing and revocation, MFA, host-screen and input permissions, allowed business use, LAN versus internet connectivity, streaming encryption and logging, update ownership, Flathub remote integrity, support and incident process, and offboarding. Confirm whether corporate devices may stream from or to unmanaged computers.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month vulnerability or malware report was verified as specifically affecting the Valve Steam Link **Linux client**. [Atredis Partners' 2026 Steam platform research](https://www.atredis.com/blog/2026/10/28/turning-the-valve/) concerns the Steam client and service architecture, not this Flatpak, and is not counted as a Steam Link finding.

## Sources

- [Valve Remote Play and OS downloads](https://store.steampowered.com/remoteplay) (First party; client function and exact Linux distribution link; GET reviewed 2026-12-26 UTC)
- [Steam Link Flathub listing](https://flathub.org/apps/com.valvesoftware.SteamLink) (Third party; exact desktop app ID, verified ownership, icon; GET reviewed 2026-12-26 UTC)
- [Steam Link Flatpak manifest](https://github.com/flathub/com.valvesoftware.SteamLink/blob/beta/com.valvesoftware.SteamLink.yml) and [desktop launcher](https://github.com/flathub/com.valvesoftware.SteamLink/blob/beta/com.valvesoftware.SteamLink.desktop) (Third party; package command and full executable path; GET reviewed 2026-12-26 UTC)
- [Valve Remote Play network help](https://help.steampowered.com/en/faqs/view/0689-74B8-92AC-10F2?l=english) (First party; discovery and stream ports; GET reviewed 2026-12-26 UTC)
- [Valve press page](https://www.valvesoftware.com/en/press) (First party; company origin; GET reviewed 2026-12-26 UTC)
- [NVD Steam Link CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Steam+Link) (Third party; hardware and firmware exclusion; GET reviewed 2026-12-26 UTC)
