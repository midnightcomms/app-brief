---
title: PrusaSlicer
slug: prusaslicer
category: engineering
summary: Desktop slicer that prepares 3D models and sends print jobs to compatible printers.
vendor: Prusa Research a.s.
website: https://www.prusa3d.com/p/prusaslicer/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:37:50Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://www.prusa3d.com/p/prusaslicer/
  source_party: first-party
- name: macOS
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://www.prusa3d.com/p/prusaslicer/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.prusa3d.PrusaSlicer
  source_party: third-party
indicators:
  binaries:
  - value: prusa-slicer.exe
    role: Upstream Windows GUI shim name; separate native installer channel
    source: https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.7/src/CMakeLists.txt
    source_party: first-party
    detect: false
  - value: prusa-gcodeviewer.exe
    role: Upstream Windows G-code viewer shim name; separate native installer channel
    source: https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.7/src/CMakeLists.txt
    source_party: first-party
    detect: false
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: prusa-slicer
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.prusa3d.PrusaSlicer/blob/master/entrypoint
      source_party: third-party
    - source_party: first-party
      value: prusa-gcodeviewer
      role: Tagged upstream G-code viewer symlink to prusa-slicer; alternate launch name, context
        only
      source: https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.7/src/CMakeLists.txt
      detect: false
    paths:
    - value: /app/bin/prusa-slicer
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.prusa3d.PrusaSlicer/blob/master/entrypoint
      source_party: third-party
      detect: true
    - source_party: first-party
      value: /app/bin/prusa-gcodeviewer
      role: Tagged upstream G-code viewer symlink, installed by this Flatpak; context only
      source: https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.7/src/CMakeLists.txt
      detect: false
    - source_party: third-party
      value: /app/bin/entrypoint
      role: Flathub shell launch wrapper, not native process image
      source: https://github.com/flathub/com.prusa3d.PrusaSlicer/blob/master/com.prusa3d.PrusaSlicer.yml
      detect: false
    - value: ~/.var/app/com.prusa3d.PrusaSlicer/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: PrusaSlicer
      role: Tagged macOS native target name; separate vendor installer channel
      source: https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.7/src/CMakeLists.txt
      source_party: first-party
      detect: false
    paths: []
recent_research:
- title: PrusaSlicer 2.9.7
  url: https://github.com/prusa3d/PrusaSlicer/releases/tag/version_2.9.7
  published_utc: '2026-11-02'
  scope_note: First-party maintenance release fixes 3MF out-of-bounds write, placeholder stack
    overflow, Printables downloader issues, and malformed binary G-code parsing. The reviewed
    Flatpak pins this release; no CVE IDs or severity scores are asserted by the release note.
---

# PrusaSlicer

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:prusa3d:prusaslicer:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PrusaSlicer). NVD has the product family a:prusa3d:prusaslicer; match affected versions to the installed Flathub build. The product family exists in NVD, but the reviewed 2.9.7 is absent from its versioned dictionary records as of 2026-12-06; family membership alone does not establish a vulnerable build.

## Application brief

PrusaSlicer imports 3D models and projects, arranges parts on a build plate, applies printer/material profiles, and generates G-code or binary G-code for additive manufacturing. It provides 3D preview and a G-code viewer, plus optional Printables model browsing and network submission to Prusa Connect, PrusaLink, or OctoPrint. The reviewed com.prusa3d.PrusaSlicer Flatpak builds upstream version_2.9.7 from source. Flathub command entrypoint is a shell launcher; it starts the native /app/bin/prusa-slicer image. Tagged upstream CMake installs /app/bin/prusa-gcodeviewer as a symlink to the same image. The package grants network, all devices, home and removable-media filesystems, X11, and UDisks2 and session D-Bus access. Official downloads support Windows, macOS, and Linux; these /app paths identify only the reviewed Linux Flatpak. [Official product](https://www.prusa3d.com/p/prusaslicer/) (First party); [exact Flathub listing](https://flathub.org/apps/com.prusa3d.PrusaSlicer) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://www.prusa3d.com/p/prusaslicer/) (first-party).
- **macOS:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://www.prusa3d.com/p/prusaslicer/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.prusa3d.PrusaSlicer) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.prusa3d.PrusaSlicer/blob/master/com.prusa3d.PrusaSlicer.yml) declares `entrypoint` as its launch command. The Linux process inventory includes `prusa-slicer`, with executable path `/app/bin/prusa-slicer`. The Flatpak per-app data and configuration root is `~/.var/app/com.prusa3d.PrusaSlicer/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

Additional sourced paths (context only; excluded from detections):

- **Windows context path:** `C:/Users/<user>/AppData/Roaming/PrusaSlicer` — Vendor-documented native Windows configuration root [Source](https://help.prusa3d.com/article/faq-prusaslicer_1789) (First party).
- **macOS context path:** `~/Library/Application Support/PrusaSlicer` — Vendor-documented native macOS configuration root [Source](https://help.prusa3d.com/article/faq-prusaslicer_1789) (First party).
- **Linux context path:** `~/.config/PrusaSlicer` — Vendor-documented native Linux configuration; Flatpak XDG path can differ [Source](https://help.prusa3d.com/article/faq-prusaslicer_1789) (First party).

## Network telemetry

Slicing a local model can be offline. The [optional embedded Printables tab](https://help.prusa3d.com/article/printables-in-prusaslicer_822448) reaches Printables.com for model search and downloads; the Prusa Connect tab can authenticate and upload job data to connect.prusa3d.com. A [Physical Printer profile](https://help.prusa3d.com/article/sending-g-codes-to-printer-via-network-prusa-connect-prusalink-octoprint_196761?product=prusa-connect) can send generated G-code to a configured Prusa Connect, PrusaLink, or OctoPrint host; local printer IPs and URLs are user-selected. A prusaslicer:// protocol handler can hand downloaded models to the application. Network destination alone is not a reliable install signal because browsers, printers, and other Prusa tools use the same services; correlate the com.prusa3d.PrusaSlicer Flatpak ID, /app/bin/prusa-slicer, loaded model or upload action, and configured printer profile.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Prusa Research a.s** [on the package listing](https://flathub.org/apps/com.prusa3d.PrusaSlicer) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Prusa Research a.s. began in Prague in 2012 when Josef Prusa established the company. The vendor now describes Czech and US headquarters and open-source development of PrusaSlicer, firmware, and printers. The reviewed product is the desktop PrusaSlicer package, distinct from Prusa printer firmware and the newer mobile/web PRUSA.app. Its orange Prusa/PrusaSlicer branding and Flathub icon identify the product but do not identify a code-signing certificate. [History source](https://www.prusa3d.com/p/company/) (First Party). [Flathub package and icon](https://flathub.org/apps/com.prusa3d.PrusaSlicer) (Third party).

## Analyst notes

The exact Flathub manifest pins upstream version_2.9.7, sets CMAKE_INSTALL_PREFIX=/app, and installs the entrypoint script. That wrapper runs /app/bin/prusa-slicer; tagged CMake sets the Linux output name prusa-slicer and installs prusa-gcodeviewer as a symlink. Native Windows process names prusa-slicer.exe and prusa-gcodeviewer.exe follow the tagged upstream CMake targets; the macOS native image is PrusaSlicer, but those are separate installer channels. Vendor FAQ gives native config roots, which can differ inside Flatpak; the Flatpak data root is ~/.var/app/com.prusa3d.PrusaSlicer/. NVD returned cpe:2.3:a:prusa3d:prusaslicer family records but no exact 2.9.7 record as of review. NVD PrusaSlicer keyword CVEs were historical, including CVE-2023-47268 published 2026-05-08, before this six-month window. No Linux Flatpak binary signer subject was established; the company name and icon do not prove a cryptographic signature. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review whether users load externally obtained STL/3MF/G-code, since the November 2026 2.9.7 release fixed out-of-bounds and stack-overflow flaws in project and binary G-code parsing and downloader issues. Verify that deployed revisions are at least the reviewed fix release. Assess proprietary design-file exposure, Printables model trust and licensing, embedded web content, Prusa Connect account/API keys and cloud G-code storage, LAN printer and OctoPrint credentials, network segmentation, and printer-command integrity. The Flatpak has broad home, removable-media, and all-device grants; review effective overrides and access to USB storage. No product-specific CVE published in the six-month window was found by NVD keyword search, so the first-party security-fix release is carried as research without inventing CVE IDs or scores.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-06 through 2026-12-06 UTC and associated with the mapped CPE family; checked 2026-12-06T20:37:50Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

- [PrusaSlicer 2.9.7](https://github.com/prusa3d/PrusaSlicer/releases/tag/version_2.9.7) (2026-11-02 UTC): First-party maintenance release fixes 3MF out-of-bounds write, placeholder stack overflow, Printables downloader issues, and malformed binary G-code parsing. The reviewed Flatpak pins this release; no CVE IDs or severity scores are asserted by the release note.

## Sources

- [PrusaSlicer Flathub package and icon](https://flathub.org/apps/com.prusa3d.PrusaSlicer) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.prusa3d.PrusaSlicer/blob/master/com.prusa3d.PrusaSlicer.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.prusa3d.PrusaSlicer/blob/master/entrypoint) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://www.prusa3d.com/p/prusaslicer/) (First party)
- [Publisher or project history](https://www.prusa3d.com/p/company/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PrusaSlicer) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
