---
title: LocalSend
slug: localsend
category: file-sharing
summary: Local-network file and text transfer application using peer discovery and an HTTPS API.
vendor: LocalSend project
website: https://localsend.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:43Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://localsend.org/download
  source_party: first-party
- name: macOS
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://localsend.org/download
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.localsend.localsend_app
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: LocalSend
      role: Mac App Store client image observed in an upstream user report
      source: https://github.com/localsend/localsend/issues/2387
      source_party: third-party
    paths:
    - value: /Applications/LocalSend.app/Contents/MacOS/LocalSend
      role: Mac App Store client executable path in the same report
      source: https://github.com/localsend/localsend/issues/2387
      source_party: third-party
  Linux:
    processes:
    - value: localsend_app
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.localsend.localsend_app/blob/master/org.localsend.localsend_app.yml
      source_party: third-party
    paths:
    - value: /app/localsend_app
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.localsend.localsend_app/blob/master/org.localsend.localsend_app.yml
      source_party: third-party
    - value: ~/.var/app/org.localsend.localsend_app/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# LocalSend

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:localsend:localsend:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LocalSend). NVD has the product family a:localsend:localsend; match affected versions to the installed Flathub build.

## Application brief

LocalSend discovers nearby peers and transfers files, text, and links without a hosted relay. The reviewed Flathub build installs the Flutter executable at /app/localsend_app and symlinks /app/bin/localsend to it. It can write received files into the user’s Downloads directory and asks the host network interfaces for local device discovery. [Official product](https://localsend.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.localsend.localsend_app) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://localsend.org/download) (first-party).
- **macOS:** Official desktop availability; the Mac App Store process and path below come from a user-submitted report. [Source](https://localsend.org/download) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.localsend.localsend_app) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.localsend.localsend_app/blob/master/org.localsend.localsend_app.yml) declares `localsend` as its launch command. The Linux process inventory includes `localsend_app`, with executable path `/app/localsend_app`. The Flatpak per-app data and configuration root is `~/.var/app/org.localsend.localsend_app/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

A [user-submitted upstream macOS report](https://github.com/localsend/localsend/issues/2387) (Third party) records the Mac App Store `LocalSend` executable at `/Applications/LocalSend.app/Contents/MacOS/LocalSend`. The Mac image differs from the `localsend_app` Linux Flatpak image. Confirm bundle identity, signing, and version before attribution.

## Network telemetry

The upstream protocol defaults to UDP multicast 224.0.0.167:53317 for announcements and TCP 53317 for peer HTTPS requests; ports and discovery mode are configurable. A UDP or TCP 53317 event alone is not product proof. Correlate peer IP, process path, user, and accepted transfer events; data can cross a trust boundary even without an internet relay.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Tien Do Nam** [on the package listing](https://flathub.org/apps/org.localsend.localsend_app) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

LocalSend is an open-source project whose public repository began in December 2022. Flathub lists Tien Do Nam as developer; a developer biography does not by itself establish the project’s incorporation or country of origin. The official site and package metadata show the paper-plane style icon. [History source](https://api.github.com/repos/localsend/localsend) (Third party). [Flathub package and icon](https://flathub.org/apps/org.localsend.localsend_app) (Third party).

## Analyst notes

The Flatpak manifest names localsend as the command but installs the actual image as localsend_app; generated process and path hunts target localsend_app. The default port can be changed and should not be treated as a sole indicator. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Classify data that users may exchange with unmanaged local devices, define allowed networks and peers, monitor inbound and outbound transfers, and verify TLS/fingerprint handling. Review firewall policy for UDP/TCP 53317 and user approval prompts.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-06 through 2026-12-06 UTC and associated with the mapped CPE family; checked 2026-12-06T19:18:02Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [LocalSend Flathub package and icon](https://flathub.org/apps/org.localsend.localsend_app) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.localsend.localsend_app/blob/master/org.localsend.localsend_app.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/org.localsend.localsend_app/blob/master/org.localsend.localsend_app.yml) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://localsend.org/download) (First party)
- [Publisher or project history](https://api.github.com/repos/localsend/localsend) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LocalSend) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
