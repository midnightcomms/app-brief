---
title: Fcitx 5
slug: fcitx-5
category: input-methods
summary: Linux input-method framework and daemon with language engines and add-ons.
vendor: The Fcitx Team
website: https://fcitx-im.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T19:30:42Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.fcitx.Fcitx5
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: fcitx5-bin
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.fcitx.Fcitx5/blob/master/fcitx5.sh
      source_party: third-party
    paths:
    - value: /app/bin/fcitx5-bin
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.fcitx.Fcitx5/blob/master/fcitx5.sh
      source_party: third-party
    - value: ~/.var/app/org.fcitx.Fcitx5/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Fcitx 5

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:fcitx_5_project:fcitx_5:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Fcitx+5). NVD has the product family a:fcitx_5_project:fcitx_5; match affected versions to the installed Flathub build.

## Application brief

Fcitx 5 mediates keyboard input for many languages and loads optional engines and add-ons. The reviewed Flatpak replaces /app/bin/fcitx5 with a shell wrapper and moves the native daemon to /app/bin/fcitx5-bin; the wrapper expands add-on paths before exec. Because input methods handle typed text, add-on provenance matters. [Official product](https://fcitx-im.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.fcitx.Fcitx5) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.fcitx.Fcitx5) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.fcitx.Fcitx5/blob/master/org.fcitx.Fcitx5.yaml) declares `fcitx5` as its launch command. The Linux process inventory includes `fcitx5-bin`, with executable path `/app/bin/fcitx5-bin`. The Flatpak per-app data and configuration root is `~/.var/app/org.fcitx.Fcitx5/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The core input method is local; optional engines, dictionaries, or update mechanisms may create separate traffic. Network events from other apps using Fcitx should not be attributed to the daemon. Correlate the native fcitx5-bin image and package ID.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The Fcitx Team** [on the package listing](https://flathub.org/apps/org.fcitx.Fcitx5) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Fcitx 5 is maintained by the Fcitx Team; its public source repository was created in August 2015. It is a community project with no verified incorporated publisher or country of origin. Its official site and Flathub listing provide iconography. [History source](https://api.github.com/repos/fcitx/fcitx5) (Third Party). [Flathub package and icon](https://flathub.org/apps/org.fcitx.Fcitx5) (Third party).

## Analyst notes

The generated hunt uses fcitx5-bin rather than the wrapper fcitx5. The mapped CPE family covers the Fcitx 5 product family and needs version matching. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review add-on sources and permissions, keyboard-input exposure, desktop session integration, language data retention, and how input engines receive updates. Restrict unapproved add-on installation where typed data is sensitive.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-06 through 2026-12-06 UTC and associated with the mapped CPE family; checked 2026-12-06T19:30:42Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Fcitx 5 Flathub package and icon](https://flathub.org/apps/org.fcitx.Fcitx5) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.fcitx.Fcitx5/blob/master/org.fcitx.Fcitx5.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/org.fcitx.Fcitx5/blob/master/fcitx5.sh) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://www.fcitx-im.org/wiki/Fcitx_5/en) (First party)
- [Publisher or project history](https://api.github.com/repos/fcitx/fcitx5) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Fcitx+5) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
