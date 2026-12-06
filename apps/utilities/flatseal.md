---
title: Flatseal
slug: flatseal
category: utilities
summary: Graphical review and override tool for installed Flatpak sandbox permissions.
vendor: Martin Abente Lahaye
website: https://github.com/tchx84/Flatseal
updated: '2026-12-06'
updated_utc: '2026-12-06T19:18:02Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.github.tchx84.Flatseal
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: com.github.tchx84.Flatseal
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.github.tchx84.Flatseal/blob/master/com.github.tchx84.Flatseal.json
      source_party: third-party
    paths:
    - value: /app/bin/com.github.tchx84.Flatseal
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.github.tchx84.Flatseal/blob/master/com.github.tchx84.Flatseal.json
      source_party: third-party
    - value: ~/.var/app/com.github.tchx84.Flatseal/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Flatseal

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Flatseal). No exact current NVD CPE was returned for the reviewed Flatseal product search; similar names and dependencies are excluded.

## Application brief

Flatseal reads installed Flatpak permissions and lets a user create overrides for filesystem, device, network, session bus, and other sandbox access. The reviewed package can read system and user Flatpak app directories and create per-user override files. The ability to widen another app’s sandbox is the key security-relevant action. [Official product](https://github.com/tchx84/Flatseal) (First party); [exact Flathub listing](https://flathub.org/apps/com.github.tchx84.Flatseal) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.github.tchx84.Flatseal) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.github.tchx84.Flatseal/blob/master/com.github.tchx84.Flatseal.json) declares `com.github.tchx84.Flatseal` as its launch command. The Linux process inventory includes `com.github.tchx84.Flatseal`, with executable path `/app/bin/com.github.tchx84.Flatseal`. The Flatpak per-app data and configuration root is `~/.var/app/com.github.tchx84.Flatseal/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed manifest does not request general network sharing. A Flatseal process is primarily a local configuration event; network traffic should be investigated as a separate process or host event instead of attributed to Flatseal by domain alone.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Martin Abente Lahaye** [on the package listing](https://flathub.org/apps/com.github.tchx84.Flatseal) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Flatseal is an open-source project maintained by Martin Abente Lahaye. Its public source repository was created in January 2020; the reviewed material did not establish a corporate publisher or country of project origin. Flathub supplies the current seal-shaped product icon. [History source](https://api.github.com/repos/tchx84/Flatseal) (Third party). [Flathub package and icon](https://flathub.org/apps/com.github.tchx84.Flatseal) (Third party).

## Analyst notes

The GNOME/Flatpak permission store and override files matter more than simply observing the GUI. Check flatpak override --user --show for the affected app after a Flatseal hit. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Decide who may change Flatpak permissions, collect current per-user overrides, and monitor for newly granted host-filesystem, device, bus, or network access on sensitive applications. Confirm that configuration changes are documented and reversible.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:18:02Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Flatseal Flathub package and icon](https://flathub.org/apps/com.github.tchx84.Flatseal) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.github.tchx84.Flatseal/blob/master/com.github.tchx84.Flatseal.json) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.github.tchx84.Flatseal/blob/master/com.github.tchx84.Flatseal.json) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://flathub.org/apps/com.github.tchx84.Flatseal) (First party)
- [Publisher or project history](https://api.github.com/repos/tchx84/Flatseal) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Flatseal) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
