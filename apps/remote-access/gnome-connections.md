---
title: Connections
slug: gnome-connections
category: remote-access
summary: GNOME remote desktop client for connecting to other computers over RDP and VNC.
vendor: The GNOME Project
website: https://apps.gnome.org/Connections/
updated: '2026-12-25'
updated_utc: '2026-12-25T16:43:13Z'
chart_aliases:
- source_type: linux
  source_id: org.gnome.Connections
  name: Connections
  identity_source: https://flathub.org/apps/org.gnome.Connections
  corroboration_source: https://apps.gnome.org/Connections/
  scope_note: GNOME's own application page links the exact Flathub desktop package. The source build and manifest identify gnome-connections under /app/bin; distro packages have other image paths.
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop app org.gnome.Connections; RDP/VNC client, not the GNOME Remote Desktop server.
  source: https://flathub.org/apps/org.gnome.Connections
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gnome-connections
      role: Native client process named by the upstream Meson target and exact Flathub launch command.
      source: https://github.com/GNOME/gnome-connections/blob/master/src/meson.build
      source_party: first-party
    paths:
    - value: /app/bin/gnome-connections
      role: Flatpak executable image derived from upstream installed Meson target and the package's /app prefix.
      source: https://github.com/flathub/org.gnome.Connections/blob/master/org.gnome.Connections.json
      source_party: third-party
    - value: ~/.var/app/org.gnome.Connections/
      role: Flatpak per-user data and configuration root; context only.
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Connections

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Connections). The reviewed NVD keyword search for GNOME Connections returned no exact current application CPE. Similar names, distribution wrappers, and dependencies are excluded.

## Application brief

[GNOME Connections](https://apps.gnome.org/Connections/) is a desktop **client** for viewing and controlling remote systems. It can connect to Linux or Windows desktops that expose RDP or VNC and provides a graphical workflow for saving and opening remote connections. GNOME's [help page](https://help.gnome.org/connections/connect.html) describes `rdp://` and `vnc://` connection URLs. This brief covers the [Flathub package](https://flathub.org/apps/org.gnome.Connections) `org.gnome.Connections`; it does not describe the separate GNOME Remote Desktop **server** or prove that any remote host was contacted.

## Operating system support

The reviewed client runs on **Linux** through Flathub and GNOME distributions. The remote desktop it accesses can run another OS, including Windows, but that does not make Connections itself a Windows or macOS client. The [GNOME application page](https://apps.gnome.org/Connections/) links the Flathub release and describes the protocol role.

## Endpoint footprint

The [Flathub manifest](https://github.com/flathub/org.gnome.Connections/blob/master/org.gnome.Connections.json) pins app ID `org.gnome.Connections` and launch command `gnome-connections`. The [upstream Meson target](https://github.com/GNOME/gnome-connections/blob/master/src/meson.build) builds and installs an executable of that name. Under Flatpak's `/app` installation prefix, the image is `/app/bin/gnome-connections`. Corroborate a process or path hit with the installed Flatpak app ID and revision; a distro package can use `/usr/bin/gnome-connections`. The `~/.var/app/org.gnome.Connections/` data root is context only.

## Network telemetry

Connections is a client for RDP and VNC, as [GNOME documents](https://apps.gnome.org/Connections/). Default RDP and VNC ports are often TCP 3389 and TCP 5900, but a saved target can use another host or port. These protocols are shared by many tools and operating-system components; a port hit cannot identify this app. No fixed vendor hostname is asserted. Correlate destination IP, port, process image, user, session time, and approved remote-access inventory. The [Flathub manifest](https://github.com/flathub/org.gnome.Connections/blob/master/org.gnome.Connections.json) grants network access to the sandbox.

## Signing certificates

No product-specific executable signing certificate subject, serial, or fingerprint was verified for this Linux build. GNOME and Flathub publisher names are not code-signing observations. Check the Flatpak remote, app ID, installed commit, package signature and binary hash on the actual endpoint.

## Company and iconography

The [GNOME Project](https://www.gnome.org/about/) dates its start to **1997**. The GNOME Foundation was announced in **2000** and is a [California-registered US nonprofit](https://foundation.gnome.org/legal-and-trademarks/) supporting the international project; these dates refer to the umbrella project and foundation, not to the individual Connections app. A [GNOME developer announcement](https://blogs.gnome.org/feborges/announcing-gnome-connections/) introduced Connections in 2020. Its current linked icon and product screenshots appear on the [official app page](https://apps.gnome.org/Connections/).

## Analyst notes

`gnome-connections` indicates a remote desktop client, not a fleet RMM agent or a server listening for inbound access. An approved support session can be benign. Investigate unusual remote destinations, external addresses, off-hours sessions, credential prompts, clipboard or file access, and whether the remote system was authorized. A name-only match should be checked against the Flatpak image and package ID.

## TPRM intake considerations

**Potential risk.** An operator can view and control a remote desktop, potentially exposing sensitive content and credentials. Saved connection details may reveal internal hosts. VNC and RDP security depends on the remote endpoint configuration, authentication method, transport protection, and network boundary; the client package alone does not establish those controls.

**Questions and evidence to request.** Record the business owner and approved support use cases; who may connect, to which hosts and networks; whether MFA, gateways, certificate validation, logging, session recording, clipboard restrictions, and least privilege are required; how saved credentials are stored; update ownership for the GNOME and Flatpak components; incident notification; and how access and saved profiles are removed during offboarding. Confirm the actual connection protocol and port from network telemetry.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-25 through 2026-12-25 UTC; checked 2026-12-25T16:29:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security, malware, or threat-intelligence story in the reviewed six-month window was verified. General RDP or VNC abuse stories do not automatically identify this client.

## Sources

- [GNOME Connections product page](https://apps.gnome.org/Connections/) (First party; capabilities, icon, and Flathub link; reviewed 2026-12-25 UTC)
- [GNOME connection help](https://help.gnome.org/connections/connect.html) (First party; RDP/VNC URL behavior)
- [GNOME upstream Meson executable](https://github.com/GNOME/gnome-connections/blob/master/src/meson.build) (First party repository mirror; executable name and install target)
- [Flathub exact package manifest](https://github.com/flathub/org.gnome.Connections/blob/master/org.gnome.Connections.json) (Third party; package ID, command, network permission)
- [Flathub exact package listing](https://flathub.org/apps/org.gnome.Connections) (Third party; Linux desktop identity)
- [GNOME project history](https://www.gnome.org/about/) (First party)
- [GNOME Foundation legal identity](https://foundation.gnome.org/legal-and-trademarks/) (First party)
- [Connections introduction](https://blogs.gnome.org/feborges/announcing-gnome-connections/) (First party)
- [Flatpak per-user directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party; context only)
