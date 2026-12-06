---
title: ProtonUp-Qt
slug: protonup-qt
category: gaming
summary: GUI for downloading and managing Proton, Wine, and other game-compatibility tool builds.
vendor: DavidoTek
website: https://davidotek.github.io/protonup-qt/
updated: '2026-12-06'
updated_utc: '2026-12-06T19:18:02Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/net.davidotek.pupgui2
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: net.davidotek.pupgui2
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/net.davidotek.pupgui2/blob/master/net.davidotek.pupgui2.json
      source_party: third-party
      command_line_marker: /app/bin/net.davidotek.pupgui2
    paths:
    - value: /app/bin/net.davidotek.pupgui2
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/net.davidotek.pupgui2/blob/master/net.davidotek.pupgui2.json
      source_party: third-party
    - value: ~/.var/app/net.davidotek.pupgui2/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# ProtonUp-Qt

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ProtonUp-Qt). No exact current NVD CPE was returned for the reviewed ProtonUp-Qt product search; similar names and dependencies are excluded.

## Application brief

ProtonUp-Qt installs compatibility tools such as GE-Proton, Wine-GE, and Luxtorpeda into game-launcher directories. The reviewed Flatpak has network access and explicit write access to Steam, Lutris, Bottles, and Heroic compatibility-tool trees. Its /app/bin/net.davidotek.pupgui2 launch file is a shell wrapper for a Python/Qt application. [Official product](https://davidotek.github.io/protonup-qt/) (First party); [exact Flathub listing](https://flathub.org/apps/net.davidotek.pupgui2) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/net.davidotek.pupgui2) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/net.davidotek.pupgui2/blob/master/net.davidotek.pupgui2.json) declares `net.davidotek.pupgui2` as its launch command. The Linux process inventory includes `net.davidotek.pupgui2`, with executable path `/app/bin/net.davidotek.pupgui2`. The Flatpak per-app data and configuration root is `~/.var/app/net.davidotek.pupgui2/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Download endpoints vary by the selected compatibility tool and release host. The ProtonUp-Qt process alone does not identify which tool was installed; correlate network downloads with the target launcher directory and package version.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **DavidoTek** [on the package listing](https://flathub.org/apps/net.davidotek.pupgui2) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

DavidoTek is the independent project identity for ProtonUp-Qt, not Valve or the Proton developers. The public source repository dates to August 2021. A company formation and country of origin were not established; the project and Flathub listing provide the current icon. [History source](https://api.github.com/repos/DavidoTek/ProtonUp-Qt) (Third party). [Flathub package and icon](https://flathub.org/apps/net.davidotek.pupgui2) (Third party).

## Analyst notes

The declared Flatpak command is a wrapper script. EDR may record the shell or Python interpreter rather than net.davidotek.pupgui2 as FileName; treat a name-only hit as a lead and use command line plus the exact Flatpak ID. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Approve compatibility-tool sources and hashes, review access to Steam and other launcher directories, and document which users may place executable runtimes that later launch games. Distinguish this tool from the independent Proton project.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:18:02Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [ProtonUp-Qt Flathub package and icon](https://flathub.org/apps/net.davidotek.pupgui2) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/net.davidotek.pupgui2/blob/master/net.davidotek.pupgui2.json) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/net.davidotek.pupgui2/blob/master/net.davidotek.pupgui2.json) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://flathub.org/apps/net.davidotek.pupgui2) (First party)
- [Publisher or project history](https://api.github.com/repos/DavidoTek/ProtonUp-Qt) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ProtonUp-Qt) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
