---
title: Calculator
slug: gnome-calculator
category: utilities
summary: GNOME desktop calculator with basic, scientific, financial, and unit-conversion modes.
vendor: GNOME Foundation
website: https://apps.gnome.org/Calculator/
updated: '2026-12-06'
updated_utc: '2026-12-06T18:55:02Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.gnome.Calculator
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gnome-calculator
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.gnome.Calculator/blob/master/org.gnome.Calculator.json
      source_party: third-party
    paths:
    - value: /app/bin/gnome-calculator
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.gnome.Calculator/blob/master/org.gnome.Calculator.json
      source_party: third-party
    - value: ~/.var/app/org.gnome.Calculator/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Calculator

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Calculator). No exact current NVD CPE was returned for the reviewed Calculator product search; similar names and dependencies are excluded.

## Application brief

GNOME Calculator evaluates arithmetic, scientific, financial, and conversion expressions in a local desktop interface. The reviewed Flathub build is the GNOME Calculator Flatpak, identified by org.gnome.Calculator and its gnome-calculator launch command. [Official product](https://apps.gnome.org/Calculator/) (First party); [exact Flathub listing](https://flathub.org/apps/org.gnome.Calculator) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.gnome.Calculator) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.gnome.Calculator/blob/master/org.gnome.Calculator.json) declares `gnome-calculator` as its launch command. The Linux process inventory includes `gnome-calculator`, with executable path `/app/bin/gnome-calculator`. The Flatpak per-app data and configuration root is `~/.var/app/org.gnome.Calculator/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Calculator operations are local. No product-specific service endpoint or stable runtime domain was verified; do not classify a network connection as Calculator traffic from a DNS name alone.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The GNOME Project** [on the package listing](https://flathub.org/apps/org.gnome.Calculator) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

GNOME Foundation is the entity used for this brief's founding or project history. The sourced organization year is 2001; country of origin is United States. [History source](https://en.wikipedia.org/wiki/GNOME_Foundation) (Third party). The [Flathub package page](https://flathub.org/apps/org.gnome.Calculator) (Third party) displays the current application icon; confirm its version and branding against the installed package before using icon appearance as evidence.

## Analyst notes

The GNOME Foundation is the GNOME project’s US-registered legal organization, distinct from the 1997 start of the broader GNOME software community. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Confirm whether the utility is approved on managed Linux desktops, record the GNOME/Flathub update owner, and review package provenance and sandbox permissions. It normally presents a lower data-flow exposure than tools that import remote content.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T18:55:02Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Calculator Flathub package and icon](https://flathub.org/apps/org.gnome.Calculator) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.gnome.Calculator/blob/master/org.gnome.Calculator.json) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://flathub.org/apps/org.gnome.Calculator) (First party)
- [Publisher or project history](https://en.wikipedia.org/wiki/GNOME_Foundation) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Calculator) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
