---
title: Camera
slug: gnome-snapshot
category: multimedia
summary: GNOME Camera app for capturing still photos and videos from local camera devices.
vendor: The GNOME Project
website: https://apps.gnome.org/Snapshot/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:05:38Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.gnome.Snapshot
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: snapshot
      role: Reviewed Flathub launch process
      source: https://github.com/GNOME/snapshot/blob/51.0/src/meson.build
      source_party: first-party
    paths:
    - value: /app/bin/snapshot
      role: Reviewed Flathub launch executable image
      source: https://github.com/GNOME/snapshot/blob/51.0/src/meson.build
      source_party: first-party
    - value: ~/.var/app/org.gnome.Snapshot/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Camera

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Snapshot). No exact current NVD CPE was returned for the reviewed Camera product search; similar names and dependencies are excluded.

## Application brief

Snapshot, presented as Camera, is a Rust/GTK GNOME application for taking still images and recording video from local cameras. Its README requires PipeWire, WirePlumber, and GStreamer camera components, with optional libcamera support. The reviewed org.gnome.Snapshot Flatpak builds GNOME source 51.0 with Meson; the source build installs a native executable named snapshot in the bindir, yielding /app/bin/snapshot. The Flatpak permits creation in the Camera subdirectories of XDG Pictures and Videos. It is not a network conferencing or cloud upload client. [Official product](https://apps.gnome.org/Snapshot/) (First party); [exact Flathub listing](https://flathub.org/apps/org.gnome.Snapshot) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.gnome.Snapshot) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.gnome.Snapshot/blob/master/org.gnome.Snapshot.json) declares `snapshot` as its launch command. The Linux process inventory includes `snapshot`, with executable path `/app/bin/snapshot`. The Flatpak per-app data and configuration root is `~/.var/app/org.gnome.Snapshot/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed Flatpak has no --share=network grant, and no fixed application-operated telemetry or cloud-upload endpoint was established. Camera frames flow through local PipeWire/GStreamer plumbing. Network traffic by a PipeWire service, a network-mounted Pictures or Videos directory, or another process does not prove Snapshot itself initiated it. Local overrides can change effective Flatpak permissions, so check installed grants before asserting egress is impossible.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The GNOME Project** [on the package listing](https://flathub.org/apps/org.gnome.Snapshot) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

GNOME began in 1997 with Mexican founders Miguel de Icaza and Federico Mena and is now a global open-source community. The GNOME Foundation is a separate nonprofit supporting the community. GNOME lists Camera in its application catalog; the app source and Flatpak supply its current camera icon and exact desktop identity. No corporate signer for the Flatpak was verified. [History source](https://www.gnome.org/about/) (First Party). [Flathub package and icon](https://flathub.org/apps/org.gnome.Snapshot) (Third party).

## Analyst notes

Exact chart identity is org.gnome.Snapshot, displayed as Camera. Flathub command snapshot and GNOME source tag 51.0 src/meson.build establish /app/bin/snapshot. The public manifest grants DRI and camera output directories but does not grant network. The project branding includes an org.gnome.Snapshot SVG icon; a Flatpak-specific signing certificate was not established. GNOME was founded in 1997 by Mexican students and now operates as an international community supported by a separate US nonprofit foundation. NVD exact GNOME Snapshot CPE and recent product-name CVE searches returned no product-specific matches on 2026-12-06; this does not prove the camera stack is defect-free. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review user consent and device access through camera services, saved photo/video retention and sharing from the host, exposure of people or sensitive surroundings, and controls on media stored under XDG Pictures/Camera or Videos/Camera. Assess camera driver, PipeWire, GStreamer and libcamera update paths as dependencies. Verify any Flatpak override granting extra filesystem or network access. The GNOME project and GNOME Foundation have different legal roles; capture the actual distribution and support channel for vendor intake.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:05:38Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Camera Flathub package and icon](https://flathub.org/apps/org.gnome.Snapshot) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.gnome.Snapshot/blob/master/org.gnome.Snapshot.json) (Third party)
- [Product-specific executable mapping](https://github.com/GNOME/snapshot/blob/51.0/src/meson.build) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://flathub.org/en/apps/org.gnome.Snapshot) (Third party)
- [Publisher or project history](https://www.gnome.org/about/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Snapshot) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
