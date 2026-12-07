---
title: GNOME Network Displays
slug: gnome-network-displays
category: multimedia
summary: Linux Miracast sender that streams a desktop screen to a local network display.
vendor: GNOME Project
website: https://gitlab.gnome.org/GNOME/gnome-network-displays
updated: '2026-12-07'
updated_utc: '2026-12-07T03:41:49Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub Flatpak package and its declared launch command.
  source: https://flathub.org/apps/org.gnome.NetworkDisplays
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gnome-network-displays
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.gnome.NetworkDisplays/blob/master/org.gnome.NetworkDisplays.json
      source_party: third-party
    paths:
    - value: /app/bin/gnome-network-displays
      role: Reviewed Flathub executable path
      source: https://github.com/flathub/org.gnome.NetworkDisplays/blob/master/org.gnome.NetworkDisplays.json
      source_party: third-party
    - value: ~/.var/app/org.gnome.NetworkDisplays/
      role: Flatpak per-app data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Network+Displays
  scope_note: The exact GNOME Network Displays product has no current NVD CPE in the
    reviewed name search; generic GNOME networking components are not equivalent.
cve_snapshot:
  checked_utc: '2026-12-07T03:41:49Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
---

# GNOME Network Displays

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Network+Displays). The exact GNOME Network Displays product has no current NVD CPE in the reviewed name search; generic GNOME networking components are not equivalent.

## Application brief

GNOME Network Displays is an experimental Wi-Fi Display sender for casting a Linux desktop to a Miracast-compatible display. It captures the selected monitor through the desktop screencast portal, encodes the media with GStreamer, and connects to a nearby receiver through Wi-Fi Display plumbing. The reviewed Flathub manifest builds version 0.99.0 and launches `gnome-network-displays`. This is screen sharing to a display, not remote administration of the host. [GNOME project](https://gitlab.gnome.org/GNOME/gnome-network-displays) (First party); [Flathub package](https://flathub.org/apps/org.gnome.NetworkDisplays) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub Flatpak package and its declared launch command. [Package](https://flathub.org/apps/org.gnome.NetworkDisplays) (Third party).

## Endpoint footprint

The reviewed [Flathub manifest](https://github.com/flathub/org.gnome.NetworkDisplays/blob/master/org.gnome.NetworkDisplays.json) declares `gnome-network-displays` as its command and builds the matching GNOME Meson target. Its Flatpak image path is `/app/bin/gnome-network-displays`. The per-app Flatpak data root `~/.var/app/org.gnome.NetworkDisplays/` is a standard Flatpak convention and is context only; it does not prove an executable image. Other distribution packages can use different paths.

## Network telemetry

Expect local discovery and Wi-Fi Direct or compatible LAN interaction with the selected Miracast receiver. The upstream project uses NetworkManager and Avahi integration and a GStreamer RTSP server; the exact peer address and media ports are negotiated, not a vendor cloud destination. The manifest grants network access and D-Bus access to Avahi and NetworkManager. Correlate traffic with `gnome-network-displays`, the selected receiver, portal consent, and session timing. A generic RTSP flow alone does not identify this app. [Upstream README](https://github.com/GNOME/gnome-network-displays) (First party); [Flathub manifest](https://github.com/flathub/org.gnome.NetworkDisplays/blob/master/org.gnome.NetworkDisplays.json) (Third party).

## Signing certificates

No leaf code-signing certificate or verified signer subject was established for the reviewed Linux Flatpak. The Flathub publisher and project name describe package provenance, not a cryptographic signing identity. Verify the Flatpak remote, package ID, revision, and local image hash before relying on this presence lead.

## Company and iconography

GNOME Network Displays is a GNOME community project. GNOME states that its wider project was founded in 1997 by Miguel de Icaza and Federico Mena; contemporaneous GNOME history places that origin at the National Autonomous University of Mexico. This is a GNOME project origin, not a separate Network Displays company founding date. The repository and Flathub listing supply product iconography; no executable signer follows from the logo. [GNOME about](https://www.gnome.org/about/) (First party); [GNOME history](https://wiki.gnome.org/Engagement/AnnualReport/AnnualReport2012/Birthday) (First party).

## Analyst notes

The chart identity is `org.gnome.NetworkDisplays`. The process and `/app/bin` path identify the reviewed Flatpak build; a generic command or another package can differ. Correlate the image path with the Flatpak package ID and revision. The generated Defender and Sigma searches are presence hunts rather than maliciousness assertions. No fixed vendor service domain or signer was inferred from the product name.

## TPRM intake considerations

Review whether displaying sensitive windows, notifications, or credentials on a nearby receiver is acceptable, how receiver identity is verified, who can initiate a screencast, and whether portal consent and local network policy are enforced. Capture the business owner, permitted rooms and devices, installed Flatpak revision, patch owner, security contact, and offboarding steps. Treat unknown receivers and permissive local discovery as exposure points.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:41:49Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Exact Flathub package](https://flathub.org/apps/org.gnome.NetworkDisplays) (Third party)
- [Flathub build manifest](https://github.com/flathub/org.gnome.NetworkDisplays/blob/master/org.gnome.NetworkDisplays.json) (Third party)
- [Upstream product](https://gitlab.gnome.org/GNOME/gnome-network-displays) (First party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Network+Displays) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
