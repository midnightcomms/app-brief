---
title: Extension Manager
slug: extension-manager
category: utilities
summary: GNOME Shell extension browser, installer, updater, and enablement manager.
vendor: Matthew Jakeman
website: https://mattjakeman.com/apps/extension-manager
updated: '2026-12-06'
updated_utc: '2026-12-06T19:18:02Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.mattjakeman.ExtensionManager
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: extension-manager
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.mattjakeman.ExtensionManager/blob/master/com.mattjakeman.ExtensionManager.json
      source_party: third-party
    paths:
    - value: /app/bin/extension-manager
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.mattjakeman.ExtensionManager/blob/master/com.mattjakeman.ExtensionManager.json
      source_party: third-party
    - value: ~/.var/app/com.mattjakeman.ExtensionManager/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Extension Manager

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Extension+Manager+GNOME). No exact current NVD CPE was returned for the reviewed Extension Manager product search; similar names and dependencies are excluded.

## Application brief

Extension Manager searches extensions.gnome.org and installs, updates, enables, or disables GNOME Shell extensions through desktop interfaces. The reviewed Flatpak can write ~/.local/share/gnome-shell/extensions and talks to the Shell Extensions bus service. Extensions execute in the desktop shell context, so extension provenance is important. [Official product](https://mattjakeman.com/apps/extension-manager) (First party); [exact Flathub listing](https://flathub.org/apps/com.mattjakeman.ExtensionManager) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.mattjakeman.ExtensionManager) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.mattjakeman.ExtensionManager/blob/master/com.mattjakeman.ExtensionManager.json) declares `extension-manager` as its launch command. The Linux process inventory includes `extension-manager`, with executable path `/app/bin/extension-manager`. The Flatpak per-app data and configuration root is `~/.var/app/com.mattjakeman.ExtensionManager/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The package enables network access for extension listings, screenshots, and downloads. Domain-only events to extensions.gnome.org can also come from a browser; use the extension-manager process and installed extension directory to attribute activity.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Matthew Jakeman** [on the package listing](https://flathub.org/apps/com.mattjakeman.ExtensionManager) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Extension Manager is maintained by Matthew Jakeman and contributors. Its public project repository dates to January 2022; no corporate publisher or country of origin was verified. The project’s official page and Flathub listing show its current icon. [History source](https://api.github.com/repos/mjakeman/extension-manager) (Third party). [Flathub package and icon](https://flathub.org/apps/com.mattjakeman.ExtensionManager) (Third party).

## Analyst notes

The Flathub command extension-manager is a native GTK application. The presence query is scoped to the reviewed Flatpak image; the downstream extensions are distinct software and need their own review. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Inventory installed GNOME Shell extensions, approve sources and update ownership, and decide who can alter desktop-shell code. Review installed extension IDs and version compatibility after an Extension Manager process event.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:18:02Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Extension Manager Flathub package and icon](https://flathub.org/apps/com.mattjakeman.ExtensionManager) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.mattjakeman.ExtensionManager/blob/master/com.mattjakeman.ExtensionManager.json) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.mattjakeman.ExtensionManager/blob/master/com.mattjakeman.ExtensionManager.json) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://flathub.org/apps/com.mattjakeman.ExtensionManager) (First party)
- [Publisher or project history](https://api.github.com/repos/mjakeman/extension-manager) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Extension+Manager+GNOME) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
