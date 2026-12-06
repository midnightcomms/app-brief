---
title: Protontricks
slug: protontricks
category: gaming
summary: Linux helper for applying Winetricks components and fixes to Steam Proton prefixes.
vendor: Janne Pulkkinen
website: https://github.com/Matoking/protontricks
updated: '2026-12-06'
updated_utc: '2026-12-06T19:30:42Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.github.Matoking.protontricks
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: protontricks
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.github.Matoking.protontricks/blob/master/com.github.Matoking.protontricks.yml
      source_party: third-party
      command_line_marker: /app/bin/protontricks
    paths:
    - value: /app/bin/protontricks
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.github.Matoking.protontricks/blob/master/com.github.Matoking.protontricks.yml
      source_party: third-party
    - value: ~/.var/app/com.github.Matoking.protontricks/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Protontricks

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Protontricks). No exact current NVD CPE was returned for the reviewed Protontricks product search; similar names and dependencies are excluded.

## Application brief

Protontricks locates a Steam game prefix and launches Winetricks-style installers or configuration changes inside that Proton environment. The reviewed Flatpak installs the Python protontricks entry point and accesses Steam libraries and compatibility prefixes. A Protontricks event can imply downstream installer execution. [Official product](https://github.com/Matoking/protontricks) (First party); [exact Flathub listing](https://flathub.org/apps/com.github.Matoking.protontricks) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.github.Matoking.protontricks) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.github.Matoking.protontricks/blob/master/com.github.Matoking.protontricks.yml) declares `protontricks` as its launch command. The Linux process inventory includes `protontricks`, with executable path `/app/bin/protontricks`. The Flatpak per-app data and configuration root is `~/.var/app/com.github.Matoking.protontricks/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Network destinations are largely determined by selected Winetricks verbs and downloaded components, not a fixed Protontricks service. Correlate the launcher with child processes, target prefix, download URL, and resulting installed files.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Janne Pulkkinen** [on the package listing](https://flathub.org/apps/com.github.Matoking.protontricks) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Protontricks is Janne Pulkkinen’s independent open-source project, with a public repository created in August 2018. It is separate from Valve Proton. No corporate publisher or founding country was established. [History source](https://api.github.com/repos/Matoking/protontricks) (Third Party). [Flathub package and icon](https://flathub.org/apps/com.github.Matoking.protontricks) (Third party).

## Analyst notes

The Python launch entry point can be represented as an interpreter by EDR; generated process and path hunts also match the sourced /app/bin/protontricks command-line marker. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Control who may alter Proton prefixes, approve downloaded Windows components, record game and prefix IDs, and assess installer scripts and licensing. Consider endpoint visibility for Wine child processes.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:30:42Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Protontricks Flathub package and icon](https://flathub.org/apps/com.github.Matoking.protontricks) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.github.Matoking.protontricks/blob/master/com.github.Matoking.protontricks.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.github.Matoking.protontricks/blob/master/com.github.Matoking.protontricks.yml) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://flathub.org/apps/com.github.Matoking.protontricks) (First party)
- [Publisher or project history](https://api.github.com/repos/Matoking/protontricks) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Protontricks) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
