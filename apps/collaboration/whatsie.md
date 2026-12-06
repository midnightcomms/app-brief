---
title: Whatsie
slug: whatsie
category: collaboration
summary: Independent Qt WebEngine client that runs WhatsApp Web in a desktop window.
vendor: Keshav Bhatt
website: https://github.com/keshavbhatt/whatsie
updated: '2026-12-06'
updated_utc: '2026-12-06T19:54:41Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://github.com/keshavbhatt/whatsie/blob/main/README.md
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.ktechpit.whatsie
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: whatsie
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.ktechpit.whatsie/blob/master/com.ktechpit.whatsie.yaml
      source_party: third-party
    paths:
    - value: /app/bin/whatsie
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.ktechpit.whatsie/blob/master/com.ktechpit.whatsie.yaml
      source_party: third-party
    - value: ~/.var/app/com.ktechpit.whatsie/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Whatsie

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Whatsie). No exact current NVD CPE was returned for the reviewed Whatsie product search; similar names and dependencies are excluded.

## Application brief

Whatsie wraps WhatsApp Web with Qt WebEngine, local notifications, spell checking, and desktop integration. The reviewed Flatpak builds a native whatsie executable with CMake and declares it as the launch command. Whatsie is independent of Meta and WhatsApp; its process can show a desktop client, while account activity and messaging content still depend on WhatsApp Web. [Official product](https://github.com/keshavbhatt/whatsie) (First party); [exact Flathub listing](https://flathub.org/apps/com.ktechpit.whatsie) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://github.com/keshavbhatt/whatsie/blob/main/README.md) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.ktechpit.whatsie) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.ktechpit.whatsie/blob/master/com.ktechpit.whatsie.yaml) declares `whatsie` as its launch command. The Linux process inventory includes `whatsie`, with executable path `/app/bin/whatsie`. The Flatpak per-app data and configuration root is `~/.var/app/com.ktechpit.whatsie/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The embedded web engine authenticates and exchanges messages with WhatsApp Web and related media endpoints. Other WebEngine subprocesses may make the connections, and destination IPs vary; attribute traffic through the whatsie process tree and package ID rather than equating every WhatsApp DNS event with this client.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Keshav Bhatt** [on the package listing](https://flathub.org/apps/com.ktechpit.whatsie) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The public Keshav Bhatt Whatsie repository was created in April 2021. Keshav Bhatt is identified as developer, and his own Ktechpit terms place his solo operation in Uttarakhand, India; the public sources do not establish a separate Whatsie corporation. The icon and WhatsApp-like styling are project/store metadata and do not imply Meta affiliation or code signing. [History source](https://api.github.com/repos/keshavbhatt/whatsie) (Third Party). [Flathub package and icon](https://flathub.org/apps/com.ktechpit.whatsie) (Third party).

## Analyst notes

The upstream README currently lists Linux and Windows packages; no macOS build was verified for this maintained repository. The Flathub command and CMake build identify whatsie, with /app/bin/whatsie scoped to the reviewed Flatpak. Do not confuse it with similarly named historical Whatsie forks or with the official WhatsApp desktop application. The upstream README documents Flatpak WebEngine dictionaries under ~/.var/app/com.ktechpit.whatsie/data/ktechpit/whatsie/qtwebengine_dictionaries/. The direct NVD CVE query returned HTTP 429 during this review, so the absence of a CVE row is not an established zero-vulnerability count. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Decide whether an independent WhatsApp client is permitted for business messaging. Review chat and media data handling, QR-linked account sessions, browser-engine patch cadence, local profile and downloaded files, notifications, clipboard access, and the developer’s update and incident-response capacity. Verify WhatsApp policy implications separately.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T19:54:41Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Whatsie Flathub package and icon](https://flathub.org/apps/com.ktechpit.whatsie) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.ktechpit.whatsie/blob/master/com.ktechpit.whatsie.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.ktechpit.whatsie/blob/master/com.ktechpit.whatsie.yaml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/keshavbhatt/whatsie/blob/main/README.md) (First party)
- [Publisher or project history](https://api.github.com/repos/keshavbhatt/whatsie) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Whatsie) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
