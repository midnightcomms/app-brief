---
title: PDF Arranger
slug: pdf-arranger
category: productivity
summary: Local PDF page organizer for merging, splitting, cropping and rearranging documents.
vendor: The PDF Arranger team
website: https://github.com/pdfarranger/pdfarranger
updated: '2026-12-06'
updated_utc: '2026-12-06T21:25:10Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://github.com/pdfarranger/pdfarranger/blob/main/README.md
  source_party: first-party
- name: macOS
  scope: Upstream documents macOS use through Nix or a Python module after manual dependencies; no reviewed native app bundle.
  source: https://github.com/pdfarranger/pdfarranger/blob/main/macOS.md
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.github.jeromerobert.pdfarranger
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: pdfarranger
      role: Reviewed Flathub launch process
      source: https://github.com/pdfarranger/pdfarranger/blob/main/setup.py
      source_party: first-party
      command_line_marker: /app/bin/pdfarranger
    paths:
    - value: /app/bin/pdfarranger
      role: Reviewed Flathub launch executable image
      source: https://github.com/pdfarranger/pdfarranger/blob/main/setup.py
      source_party: first-party
    - value: ~/.var/app/com.github.jeromerobert.pdfarranger/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# PDF Arranger

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PDF+Arranger). No exact current NVD CPE was returned for the reviewed PDF Arranger product search; similar names and dependencies are excluded.

## Application brief

PDF Arranger is a Python/GTK front end for pikepdf. It imports PDF files into a page-thumbnail workspace, then merges, splits, duplicates, rotates, crops and reorders pages before writing a new PDF. The reviewed com.github.jeromerobert.pdfarranger Flatpak pins upstream tag 1.14.0 and installs it with pip into /app. The first-party setup.py declares the pdfarranger console entry point, so /app/bin/pdfarranger is a Python launcher rather than a native ELF image; endpoint sensors may record the Python interpreter as the process image. The package exposes the whole host filesystem and display sockets but does not grant direct Flatpak network sharing. [Official product](https://github.com/pdfarranger/pdfarranger) (First party); [exact Flathub listing](https://flathub.org/apps/com.github.jeromerobert.pdfarranger) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://github.com/pdfarranger/pdfarranger/blob/main/README.md) (first-party).
- **macOS:** Upstream documents macOS use through Nix or a Python module after manual dependencies; no reviewed native app bundle. [Source](https://github.com/pdfarranger/pdfarranger/blob/main/macOS.md) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.github.jeromerobert.pdfarranger) (third-party).

## Endpoint footprint

The [upstream macOS instructions](https://github.com/pdfarranger/pdfarranger/blob/main/macOS.md) launch PDF Arranger through a Nix-installed command or `python3 -m pdfarranger` after manual dependency setup. Those are wrappers or interpreter invocation, with install-specific paths, so no unique macOS process image or `/Applications` bundle is asserted here. (First party).

The reviewed [Flatpak manifest](https://github.com/flathub/com.github.jeromerobert.pdfarranger/blob/master/com.github.jeromerobert.pdfarranger.yaml) declares `pdfarranger` as its launch command. The Linux process inventory includes `pdfarranger`, with executable path `/app/bin/pdfarranger`. The Flatpak per-app data and configuration root is `~/.var/app/com.github.jeromerobert.pdfarranger/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed Flatpak manifest omits --share=network and PDF Arranger has no documented vendor service required for local PDF editing. A PDF-related network event alone cannot establish this app; package update traffic can originate in Flatpak services instead. Correlate the exact Flatpak ID and /app/bin/pdfarranger command line with local PDF reads and writes. Windows or macOS builds use different installation paths and must not be inferred from this Linux indicator.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The PDF Arranger team** [on the package listing](https://flathub.org/apps/com.github.jeromerobert.pdfarranger) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

PDF Arranger is a community-maintained fork of PDF-Shuffler that began under Jérôme Robert in 2018. Its upstream AppStream metadata lists The PDF Arranger team as developer, and the repository supplies project icon and screenshots. An incorporated publisher, founding country and specific Flatpak binary signer were not established; author name and iconography are not certificate proof. [History source](https://en.wikipedia.org/wiki/PDF_Arranger) (Third Party). [Flathub package and icon](https://flathub.org/apps/com.github.jeromerobert.pdfarranger) (Third party).

## Analyst notes

Exact Flathub manifest command is pdfarranger, installs tag 1.14.0 via pip, grants --filesystem=host and omits --share=network. First-party setup.py maps pdfarranger to pdfarranger.pdfarranger:main. Use a command-line path marker because a Python interpreter may be the recorded image. No Linux package-specific code-signing certificate subject, official product CPE, or product CVE published in the preceding six months was established. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review whether regulated or confidential PDFs can be opened from the broadly exposed host filesystem, where edited copies and temporary files are stored, and whether document export or user file permissions meet policy. Treat untrusted PDF input as a parser risk across pikepdf, qpdf and Poppler dependencies, and maintain those libraries alongside the app. Check Windows/macOS distribution channels separately; the Flathub package does not prove the code signer of another build.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:12:59Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [PDF Arranger Flathub package and icon](https://flathub.org/apps/com.github.jeromerobert.pdfarranger) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.github.jeromerobert.pdfarranger/blob/master/com.github.jeromerobert.pdfarranger.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/pdfarranger/pdfarranger/blob/main/setup.py) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/pdfarranger/pdfarranger/blob/main/README.md) (First party)
- [Publisher or project history](https://en.wikipedia.org/wiki/PDF_Arranger) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PDF+Arranger) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
