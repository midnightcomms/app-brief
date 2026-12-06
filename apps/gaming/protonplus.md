---
title: ProtonPlus
slug: protonplus
category: gaming
summary: Linux manager for Proton, Wine, DXVK, VKD3D, and game-launcher compatibility tools.
vendor: Vysp3r
website: https://protonplus.vysp3r.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T19:30:42Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.vysp3r.ProtonPlus
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: protonplus
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.vysp3r.ProtonPlus/blob/master/com.vysp3r.ProtonPlus.yml
      source_party: third-party
    paths:
    - value: /app/bin/protonplus
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.vysp3r.ProtonPlus/blob/master/com.vysp3r.ProtonPlus.yml
      source_party: third-party
    - value: ~/.var/app/com.vysp3r.ProtonPlus/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# ProtonPlus

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ProtonPlus). No exact current NVD CPE was returned for the reviewed ProtonPlus product search; similar names and dependencies are excluded.

## Application brief

ProtonPlus downloads and installs compatibility-tool builds into supported Steam, Lutris, Heroic, Bottles, and related launcher directories. It can change per-game tool selection and launch options. The reviewed Flatpak builds a native protonplus executable and has access to the target launcher trees. [Official product](https://protonplus.vysp3r.com/) (First party); [exact Flathub listing](https://flathub.org/apps/com.vysp3r.ProtonPlus) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.vysp3r.ProtonPlus) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.vysp3r.ProtonPlus/blob/master/com.vysp3r.ProtonPlus.yml) declares `protonplus` as its launch command. The Linux process inventory includes `protonplus`, with executable path `/app/bin/protonplus`. The Flatpak per-app data and configuration root is `~/.var/app/com.vysp3r.ProtonPlus/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Release downloads vary by selected tool and repository. A protonplus network event indicates the manager, not which runner was installed. Pair it with writes to compatibilitytools.d or the selected launcher tool directory and inspect release signatures or hashes.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Vysp3r** [on the package listing](https://flathub.org/apps/com.vysp3r.ProtonPlus) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Vysp3r publishes ProtonPlus as an independent open-source project; its public repository was created in September 2022. A legal company and country of origin were not established. The project site and Flathub package show the current plus-mark branding. [History source](https://api.github.com/repos/Vysp3r/ProtonPlus) (Third Party). [Flathub package and icon](https://flathub.org/apps/com.vysp3r.ProtonPlus) (Third party).

## Analyst notes

ProtonPlus is independent of Proton AG and Valve Proton. The generated process and path queries target the reviewed Linux Flatpak native executable. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Approve sources for executable compatibility tools, track the build and hash installed for each launcher, and evaluate who may alter game launch commands. Review the Flatpak permissions for writes to launcher directories and whether preview or niche builds are allowed.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:30:42Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [ProtonPlus Flathub package and icon](https://flathub.org/apps/com.vysp3r.ProtonPlus) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.vysp3r.ProtonPlus/blob/master/com.vysp3r.ProtonPlus.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.vysp3r.ProtonPlus/blob/master/com.vysp3r.ProtonPlus.yml) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://protonplus.vysp3r.com/) (First party)
- [Publisher or project history](https://api.github.com/repos/Vysp3r/ProtonPlus) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ProtonPlus) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
