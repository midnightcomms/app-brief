---
title: Bazaar
slug: bazaar
category: utilities
summary: GNOME-oriented Flatpak storefront and installer with app discovery, search, and transaction
  controls.
vendor: The Bazaar Contributors
website: https://usebazaar.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T19:18:02Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/io.github.kolunmi.Bazaar
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: bazaar-daemon
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/io.github.kolunmi.Bazaar/blob/master/io.github.kolunmi.Bazaar.yaml
      source_party: third-party
    paths:
    - value: /app/bin/bazaar-daemon
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/io.github.kolunmi.Bazaar/blob/master/io.github.kolunmi.Bazaar.yaml
      source_party: third-party
    - value: ~/.var/app/io.github.kolunmi.Bazaar/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Bazaar

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Bazaar+Flatpak). No exact current NVD CPE was returned for the reviewed Bazaar product search; similar names and dependencies are excluded.

## Application brief

Bazaar indexes Flatpak applications, presents search and category views, and invokes installation or removal through the Flatpak interfaces. The reviewed package also has a separate search-provider daemon. Its permissions include access to system and user Flatpak installations and the Flatpak system helper, so a compromise or unauthorized change could alter installed software. [Official product](https://usebazaar.org/) (First party); [exact Flathub listing](https://flathub.org/apps/io.github.kolunmi.Bazaar) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/io.github.kolunmi.Bazaar) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/io.github.kolunmi.Bazaar/blob/master/io.github.kolunmi.Bazaar.yaml) declares `bazaar-daemon` as its launch command. The Linux process inventory includes `bazaar-daemon`, with executable path `/app/bin/bazaar-daemon`. The Flatpak per-app data and configuration root is `~/.var/app/io.github.kolunmi.Bazaar/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed package enables network access to fetch catalog data and application metadata. Destinations depend on configured Flatpak remotes; a DNS query to Flathub alone does not establish that Bazaar is installed. Correlate the process with Flatpak transaction records and remote configuration.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The Bazaar Contributors** [on the package listing](https://flathub.org/apps/io.github.kolunmi.Bazaar) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Bazaar is a community GNOME application published by The Bazaar Contributors, not an incorporated vendor identified in the reviewed sources. Its initial public project activity was visible by 2025. The current app icon is displayed on Flathub; compare it with the installed package metadata rather than treating visual resemblance as proof. [History source](https://discourse.flathub.org/t/bazaar-as-a-flathub-store/10276) (Third party). [Flathub package and icon](https://flathub.org/apps/io.github.kolunmi.Bazaar) (Third party).

## Analyst notes

The reviewed manifest declares bazaar-daemon as the default command. The upstream project also runs a bazaar GUI process; a 2026 project issue documents that the daemon launch can leave no window. The generated hunt covers the daemon and should be corroborated with the Flatpak app ID. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Record approved Flatpak remotes, who may install software, whether system-wide transactions are permitted, and how package signatures and updates are controlled. Review the broad Flatpak installation-directory and system-helper permissions.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:18:02Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Bazaar Flathub package and icon](https://flathub.org/apps/io.github.kolunmi.Bazaar) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/io.github.kolunmi.Bazaar/blob/master/io.github.kolunmi.Bazaar.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/io.github.kolunmi.Bazaar/blob/master/io.github.kolunmi.Bazaar.yaml) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://flathub.org/apps/io.github.kolunmi.Bazaar) (First party)
- [Publisher or project history](https://discourse.flathub.org/t/bazaar-as-a-flathub-store/10276) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Bazaar+Flatpak) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
