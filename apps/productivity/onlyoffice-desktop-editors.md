---
title: ONLYOFFICE Desktop Editors
slug: onlyoffice-desktop-editors
category: productivity
summary: Desktop office suite for documents, spreadsheets, presentations, and PDFs.
vendor: ONLYOFFICE
website: https://www.onlyoffice.com/desktop
updated: '2026-12-06'
updated_utc: '2026-12-06T21:25:10Z'
supported_os:
- name: Windows
  scope: Vendor desktop package; no Windows process is inferred from the Linux Flatpak.
  source: https://helpcenter.onlyoffice.com/desktop/installation
  source_party: first-party
- name: macOS
  scope: Vendor macOS desktop package; the vendor documents the installed GUI executable path.
  source: https://helpcenter.onlyoffice.com/desktop/configuration/desktop-flags
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package.
  source: https://flathub.org/apps/org.onlyoffice.desktopeditors
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: ONLYOFFICE
      role: Main macOS Desktop Editors GUI image
      source: https://helpcenter.onlyoffice.com/desktop/configuration/desktop-flags
      source_party: first-party
    paths:
    - value: /Applications/ONLYOFFICE.app/Contents/MacOS/ONLYOFFICE
      role: Vendor-documented macOS Desktop Editors GUI executable
      source: https://helpcenter.onlyoffice.com/desktop/configuration/desktop-flags
      source_party: first-party
  Linux:
    processes:
    - value: DesktopEditors
      role: Main Linux Flatpak process
      source: https://github.com/ONLYOFFICE/DesktopEditors/issues/2145
      source_party: third-party
    paths:
    - value: /app/bin/opt/onlyoffice/desktopeditors/DesktopEditors
      role: Main Linux Flatpak executable image
      source: https://github.com/ONLYOFFICE/DesktopEditors/issues/2145
      source_party: third-party
recent_research: []
---

# ONLYOFFICE Desktop Editors

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=onlyoffice+desktop+editors). An exact current NVD CPE for the ONLYOFFICE Desktop Editors Linux Flatpak build was not established in this review; do not match unrelated products or bundled components.

## Application brief

ONLYOFFICE Desktop Editors opens and edits text documents, spreadsheets, presentations, and PDFs on a local computer. It can also connect to collaboration platforms, making the data flow different from offline editing. Document converters and plugins are separate parts of its runtime and may process attacker-controlled file content. [Official product](https://www.onlyoffice.com/desktop) (First party); [Flathub package](https://flathub.org/apps/org.onlyoffice.desktopeditors) (Third party).

## Operating system support

- **Windows:** Vendor desktop package; no Windows process is inferred from the Linux Flatpak. [Vendor source](https://helpcenter.onlyoffice.com/desktop/installation) (first-party).
- **macOS:** Vendor macOS desktop package; the vendor documents the installed GUI executable path. [Source](https://helpcenter.onlyoffice.com/desktop/configuration/desktop-flags) (first-party).
- **Linux:** Reviewed Flathub desktop package. [Store source](https://flathub.org/apps/org.onlyoffice.desktopeditors) (third-party).

## Endpoint footprint

On macOS, the [vendor command-line guide](https://helpcenter.onlyoffice.com/desktop/configuration/desktop-flags) gives `/Applications/ONLYOFFICE.app/Contents/MacOS/ONLYOFFICE` as the Desktop Editors GUI executable. Its process name is `ONLYOFFICE`; the Linux Flatpak image `DesktopEditors` is a separate build. (First party).

The Flathub manifest installs a `desktopeditors` launch wrapper and moves the bundled application under `/app/bin/opt/onlyoffice/desktopeditors`. A crash report in the upstream DesktopEditors tracker records the actual Linux executable as `/app/bin/opt/onlyoffice/desktopeditors/DesktopEditors` in the `org.onlyoffice.desktopeditors` Flatpak control group. The hunt uses `DesktopEditors` rather than the wrapper name. The reviewed Linux process is `DesktopEditors` and its executable path is `/app/bin/opt/onlyoffice/desktopeditors/DesktopEditors`. [Endpoint evidence](https://github.com/ONLYOFFICE/DesktopEditors/issues/2145) (Third party). The Windows image is not inferred from this Linux package; the macOS image is independently documented by the vendor.

## Network telemetry

Offline document editing need not contact a cloud service. If users attach a connector, the editor may authenticate and move documents to that provider. No single onlyoffice.com destination is necessary or sufficient to prove installation; inspect configured connectors, remote domains, and process attribution.

## Signing certificates

No product-specific code-signing certificate subject, serial, or fingerprint was established for this Linux Flatpak image. Verify the configured Flathub remote, installed app ID, build revision, and package provenance locally. Publisher display name is **ONLYOFFICE** from the [store listing](https://flathub.org/apps/org.onlyoffice.desktopeditors) (Third party); it is not a cryptographic signer assertion.

## Company and iconography

ONLYOFFICE identifies Ascensio System SIA as the project company and says it is headquartered in Riga, Latvia. This publisher relationship should not be confused with the product launch year. Its branded desktop icon is available in the Flathub package metadata and official download pages.

## Analyst notes

The lower-case `desktopeditors` launcher and capitalized `DesktopEditors` image are different observables. Correlate the executable path with package ID and version; a document converter child alone does not establish that the UI was opened. Generated KQL, Sigma, and LogScale hunts use only the sourced Linux executable identity. They are presence leads and require endpoint context.

## TPRM intake considerations

**Potential risk.** Office files can contain sensitive business data and complex embedded content. Ask for approved document types, cloud connector list, plugin governance, local cache and recovery-file handling, update SLA, file association policy, and the vendor’s incident and data-processing contacts.

**Intake evidence to request.** Confirm the business owner, approved use, installation source and version, data classification, license, update owner, security contact, incident reporting route, and offboarding procedure. Record local Flatpak permissions and user overrides for the deployed build.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [ONLYOFFICE Desktop Editors official site](https://www.onlyoffice.com/desktop) (First party)
- [Flathub product listing and icon](https://flathub.org/apps/org.onlyoffice.desktopeditors) (Third party)
- [Product and executable evidence](https://github.com/ONLYOFFICE/DesktopEditors/issues/2145) (Third party)
- [NVD CPE keyword search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=onlyoffice+desktop+editors) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
- [ONLYOFFICE company location](https://community.onlyoffice.com/t/we-are-hiring-start-your-career-at-onlyoffice/1543) (First party)
