---
title: NAPS2
slug: naps2
category: utilities
summary: Open-source document scanning client with OCR, PDF and image export, scanner drivers, and optional network scanner sharing.
vendor: Ben Olden-Cooligan
website: https://www.naps2.com/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:36:46Z'
supported_os:
- name: Windows
  scope: Publisher-supported desktop installer; its Windows process and install path are outside this Linux Flatpak chart review.
  source: https://github.com/cyanfish/naps2/blob/master/README.md
  source_party: first-party
- name: macOS
  scope: Publisher-supported desktop package; no macOS executable path was reviewed for this card.
  source: https://github.com/cyanfish/naps2/blob/master/README.md
  source_party: first-party
- name: Linux
  scope: Flathub desktop Flatpak com.naps2.Naps2; the manifest launches naps2 from files copied into /app/bin.
  source: https://flathub.org/apps/com.naps2.Naps2
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: naps2
      role: Flatpak launcher command and Linux application executable
      source: https://github.com/flathub/com.naps2.Naps2/blob/master/com.naps2.Naps2.yml
      source_party: third-party
    paths:
    - value: /app/bin/naps2
      role: Flatpak sandbox image path from the manifest's /app/bin copy and launcher command
      source: https://github.com/flathub/com.naps2.Naps2/blob/master/com.naps2.Naps2.yml
      source_party: third-party
recent_research: []
---

# NAPS2

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NAPS2). No exact NAPS2 product CPE was returned; bundled OCR, driver, and PDF components have separate applicability.

## Application brief

[NAPS2, Not Another PDF Scanner](https://www.naps2.com/), scans from local or network devices through WIA, TWAIN, SANE, and ESCL drivers. Users can reorder, crop, and OCR pages and save PDF, TIFF, JPEG, or PNG. The [publisher's source repository](https://github.com/cyanfish/naps2) documents Windows, macOS, and Linux desktop support. This chart link concerns the exact Linux [Flathub app `com.naps2.Naps2`](https://flathub.org/apps/com.naps2.Naps2); a desktop scan or OCR process does not imply that a network sharing feature is enabled.

## Operating system support

The upstream [README](https://github.com/cyanfish/naps2/blob/master/README.md) lists Windows, macOS, and Linux system requirements. The reviewed Linux package is a Flatpak with its own sandbox and runtime. Windows MSI, portable, and macOS packages have different executable and data paths and do not inherit this Linux detection.

## Endpoint footprint

The exact Flathub [build manifest](https://github.com/flathub/com.naps2.Naps2/blob/master/com.naps2.Naps2.yml) declares `app-id: com.naps2.Naps2`, `command: naps2`, and copies the published application into `/app/bin/`. The Linux presence lead is the `naps2` process at `/app/bin/naps2`, corroborated by Flatpak inventory for the app ID and installed revision. A generic `naps2` process without the package context could represent a direct Linux package or renamed copy.

The macOS edition has a separate installation channel. A current Mac executable image and path were not established in this review, so the generated endpoint detections do not assert macOS presence.

## Network telemetry

NAPS2 can scan locally or use [ESCL network scanning and scanner sharing](https://www.naps2.com/). Network hosts are the organization's configured scanners or sharing computers, not stable NAPS2 vendor endpoints. Do not attribute a scanner connection or traffic to `naps2.com` to this Flatpak without process and package context. OCR language data and optional support links may create other contextual traffic.

## Signing certificates

No product-specific Linux executable signing certificate or publisher signer name was established for the reviewed Flatpak. The Flathub app ID and repository provenance are package clues, not an Authenticode or Apple Developer ID certificate. Verify the Flatpak remote, commit, and binary provenance for the installed revision.

## Company and iconography

The [publisher site](https://www.naps2.com/) credits **Ben Olden-Cooligan**. [Versio's release chronology](https://www.versio.io/en/product-release-end-of-life-eol-ben-olden-cooligan-naps2.html) dates the first NAPS2 release to **2013**. No corporate incorporation or country of origin was established from the reviewed sources; the year denotes the **software project**, not a company. The scanner/PDF artwork on the official site and Flathub listing is visual context only.

## Analyst notes

Scanning can bring regulated paper records into local files and OCR text. A package hit is a presence lead, not evidence that a particular scanner, profile, or sharing mode was used. Investigate Flatpak ID and revision, user profile, connected scanner, output directory, and whether document export or network sharing was authorized.

## TPRM intake considerations

**Potential risk.** Scanned pages may contain personal data, credentials, or confidential records. OCR and export create searchable copies; network scanner sharing may move content across devices. Driver backends and document parsers enlarge the attack surface.

**Questions and evidence to request.** Confirm approved scan sources and destinations, output retention, OCR language downloads, scanner sharing and network exposure, update and patch ownership for the Flathub build, dependency SBOM, device access, document encryption, and deletion of temporary images on offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:35:50Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No NAPS2-specific malware or vulnerability research story published in the six-month review window was verified. Scanner and PDF dependency advisories require their own version review.

## Sources

- [NAPS2 official site](https://www.naps2.com/) (First party; capabilities and publisher)
- [NAPS2 source README](https://github.com/cyanfish/naps2/blob/master/README.md) (First party; platform support)
- [Flathub listing](https://flathub.org/apps/com.naps2.Naps2) (Third party; exact Linux package identity)
- [Flathub build manifest](https://github.com/flathub/com.naps2.Naps2/blob/master/com.naps2.Naps2.yml) (Third party; launcher and install path)
- [Versio release chronology](https://www.versio.io/en/product-release-end-of-life-eol-ben-olden-cooligan-naps2.html) (Third party; project start year)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NAPS2) (Third party; searched 2026-12-29 UTC)
