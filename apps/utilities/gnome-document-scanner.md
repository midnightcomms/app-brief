---
title: Document Scanner
slug: gnome-document-scanner
category: utilities
summary: GNOME desktop scanner frontend for capturing documents and photos through SANE.
vendor: The GNOME Project
website: https://apps.gnome.org/SimpleScan/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:28:18Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.gnome.SimpleScan
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: simple-scan
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.gnome.SimpleScan/blob/master/org.gnome.SimpleScan.json
      source_party: third-party
    paths:
    - value: /app/bin/simple-scan
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.gnome.SimpleScan/blob/master/org.gnome.SimpleScan.json
      source_party: third-party
      detect: true
    - value: ~/.var/app/org.gnome.SimpleScan/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Document Scanner

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Simple+Scan). No exact current NVD CPE was returned for the reviewed Document Scanner product search; similar names and dependencies are excluded.

## Application brief

Document Scanner, also called Simple Scan, is the GNOME graphical frontend for the SANE scanner framework. It captures pages or images from local USB and network scanners, provides crop and rotation, and saves PDFs or image files or sends scans to a printer. The reviewed org.gnome.SimpleScan Flatpak builds simple-scan 50.0 with Meson, sets simple-scan as its command, and installs the native program in the Flatpak bindir as /app/bin/simple-scan. Its manifest bundles SANE backends, sane-airscan and HP hpaio support; those libraries and scanner services are dependencies, not unique Simple Scan process indicators. [Official product](https://apps.gnome.org/SimpleScan/) (First party); [exact Flathub listing](https://flathub.org/apps/org.gnome.SimpleScan) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.gnome.SimpleScan) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.gnome.SimpleScan/blob/master/org.gnome.SimpleScan.json) declares `simple-scan` as its launch command. The Linux process inventory includes `simple-scan`, with executable path `/app/bin/simple-scan`. The Flatpak per-app data and configuration root is `~/.var/app/org.gnome.SimpleScan/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The Flatpak grants network and all-device access and can query the system Avahi service. SANE airscan can discover and communicate with eSCL/AirScan or WSD-compatible scanners on the local network, while HP backends may contact selected HP devices. The exact scanner address, discovery traffic and scan transport depend on the device and local network; no fixed GNOME cloud-upload or telemetry endpoint was established. Correlate scanner discovery and device traffic with /app/bin/simple-scan, the actual scanner IP and a scan session; an Avahi event by itself is not product evidence.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The GNOME Project** [on the package listing](https://flathub.org/apps/org.gnome.SimpleScan) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The GNOME Project began in 1997 with Mexican founders Miguel de Icaza and Federico Mena. GNOME lists Document Scanner among its apps and identifies a current maintainer in Poland; neither fact establishes a separately incorporated scanner-app company. The GNOME Foundation supports the global community. AppStream and source provide the application icon; no cryptographic signer for the reviewed Flatpak was established. [History source](https://www.gnome.org/about/) (First Party). [Flathub package and icon](https://flathub.org/apps/org.gnome.SimpleScan) (Third party).

## Analyst notes

Exact chart identity is org.gnome.SimpleScan, displayed by GNOME as Document Scanner. The Flatpak command simple-scan, its Meson source module, and independent 50.0 package inventory establish the native /app/bin/simple-scan image under Flatpak prefix /app. Only Linux desktop availability was verified for this chart product. The GNOME project was founded in 1997 by Mexican students and is now an international community supported by a separate Foundation; the GNOME app catalog lists a maintainer in Poland, which is not the project’s founding country. GNOME app metadata supplies the Document Scanner icon. No Flatpak-specific signing certificate was verified. Exact GNOME Simple Scan NVD CPE and CVE-name searches returned zero on 2026-12-06; SANE, airscan, printer firmware and unrelated products named Document Scanner are excluded. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review handling of scanned identity, financial, medical or other sensitive documents; access to local and network scanners; storage, print, sharing and retention of scans; and scanner firmware and SANE backend patching. The Flatpak requests all devices, network and system Avahi access. Network scanner discovery can expose device inventory and reach peripheral subnets; use printer/scanner segmentation where applicable. Confirm who supports the installed GNOME/Flathub build and whether local Flatpak overrides add filesystem access. Distinguish the GNOME project and Foundation from individual scanner manufacturers.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:28:18Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Document Scanner Flathub package and icon](https://flathub.org/apps/org.gnome.SimpleScan) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.gnome.SimpleScan/blob/master/org.gnome.SimpleScan.json) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/org.gnome.SimpleScan/blob/master/org.gnome.SimpleScan.json) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://flathub.org/apps/org.gnome.SimpleScan) (Third party)
- [Publisher or project history](https://www.gnome.org/about/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Simple+Scan) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
