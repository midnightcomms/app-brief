---
title: Boxes
slug: gnome-boxes
category: utilities
summary: GNOME graphical frontend for creating and managing local virtual machines.
vendor: The GNOME Project
website: https://apps.gnome.org/Boxes/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:20:13Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.gnome.Boxes
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gnome-boxes
      role: Reviewed Flathub launch process
      source: https://github.com/GNOME/gnome-boxes/blob/50.0/src/meson.build
      source_party: first-party
    paths:
    - value: /app/bin/gnome-boxes
      role: Reviewed Flathub launch executable image
      source: https://github.com/GNOME/gnome-boxes/blob/50.0/src/meson.build
      source_party: first-party
    - value: ~/.var/app/org.gnome.Boxes/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Boxes

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Boxes). No exact current NVD CPE was returned for the reviewed Boxes product search; similar names and dependencies are excluded.

## Application brief

Boxes is the GNOME desktop frontend for local operating-system virtual machines. It selects or downloads OS installation images, creates and snapshots virtual machines, sets guest memory and storage limits, presents the guest display, and supports clipboard, file, shared-folder, and USB-device exchange. The reviewed org.gnome.Boxes Flatpak command and upstream Meson target are gnome-boxes, installed as /app/bin/gnome-boxes. Its manifest builds libvirt, QEMU, SPICE and libosinfo components; QEMU/guest processes are subordinate virtualization components and should not be treated as unique Boxes indicators. [Official product](https://apps.gnome.org/Boxes/) (First party); [exact Flathub listing](https://flathub.org/apps/org.gnome.Boxes) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.gnome.Boxes) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.gnome.Boxes/blob/master/org.gnome.Boxes.json) declares `gnome-boxes` as its launch command. The Linux process inventory includes `gnome-boxes`, with executable path `/app/bin/gnome-boxes`. The Flatpak per-app data and configuration root is `~/.var/app/org.gnome.Boxes/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The Flatpak grants network access. Boxes can download operating-system images from distribution or vendor mirrors, and guest virtual machines can generate traffic through their configured virtual networks. Flathub also declares an automatically downloaded OsinfoDb extension for OS metadata. Image-download destinations, guest traffic and optional shared-folder services vary; a network destination alone does not establish Boxes installation. Correlate egress with the gnome-boxes process, VM creation, libvirt/QEMU ancestry, and guest context.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The GNOME Project** [on the package listing](https://flathub.org/apps/org.gnome.Boxes) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

GNOME is a global open-source project founded in 1997 by Miguel de Icaza and Federico Mena; the GNOME Foundation is a separate supporting nonprofit. GNOME publishes Boxes in its app catalog and credits Felipe Borges as maintainer. The source and Flatpak ship the Boxes icon. The GNOME project founding location should not be read as a current corporate headquarters or code-signing identity. [History source](https://www.gnome.org/about/) (First Party). [Flathub package and icon](https://flathub.org/apps/org.gnome.Boxes) (Third party).

## Analyst notes

Exact chart identity is org.gnome.Boxes, a Linux desktop Flatpak, not every GNOME component or a guest OS. Manifest command gnome-boxes and upstream 50.0 Meson executable target establish /app/bin/gnome-boxes. A search-provider helper, QEMU, libvirt and guest programs are context, not product-specific standalone detections. The GNOME project began in 1997 with Mexican founders; this is project origin, not the incorporation date or location of the separate GNOME Foundation. The app uses the GNOME Boxes icon in its upstream/Flathub metadata. No Flatpak-specific code-signing certificate or subject was established. NVD exact GNOME Boxes CPE and CVE-name queries returned zero on 2026-12-06; dependency or guest vulnerabilities are excluded from this product count. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review trust and provenance of downloaded guest images; whether guests can reach internal networks; guest isolation, patching and snapshot retention; USB passthrough; clipboard and shared-folder data exchange; and host CPU, memory and storage use. This Flatpak grants network, all devices and host filesystem access, materially reducing its sandbox boundary. Review the bundled libvirt/QEMU/SPICE versions and distro or Flathub update cadence against dependency advisories. Define who owns and supports guest operating systems separately from GNOME.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:20:13Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Boxes Flathub package and icon](https://flathub.org/apps/org.gnome.Boxes) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.gnome.Boxes/blob/master/org.gnome.Boxes.json) (Third party)
- [Product-specific executable mapping](https://github.com/GNOME/gnome-boxes/blob/50.0/src/meson.build) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://flathub.org/apps/org.gnome.Boxes) (Third party)
- [Publisher or project history](https://www.gnome.org/about/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Boxes) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
