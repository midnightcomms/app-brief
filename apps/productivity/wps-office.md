---
title: WPS Office
slug: wps-office
category: productivity
summary: Office suite for documents, spreadsheets, presentations, and PDF work.
vendor: Kingsoft Office Software Inc.
website: https://www.wps.com/
chart_aliases:
- source_type: macos
  source_id: '1468073139'
  name: 'WPS Office: AI Doc, PDF, Sheet'
  identity_source: https://apps.apple.com/us/app/wps-office-ai-doc-pdf-sheet/id1468073139
  corroboration_source: https://itunes.apple.com/lookup?id=1468073139&country=us
  scope_note: Third-party installed Mac App Store build records bundle identifier com.kingsoft.wpsoffice.mac.global and /Applications/wpsoffice.app/Contents/MacOS/wpsoffice; Mac App Store ID 1468073139 is distinct from the iOS app ID and from the Linux Flatpak.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://www.wps.com/download/
  source_party: first-party
- name: macOS
  scope: Mac App Store product 1468073139, with a third-party observation of its global com.kingsoft.wpsoffice.mac.global bundle and native wpsoffice executable; other Mac installer channels require separate review.
  source: https://apps.apple.com/us/app/wps-office-ai-doc-pdf-sheet/id1468073139
  source_party: third-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.wps.Office
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: wpsoffice
      role: Native image recorded by an independent researcher after installing the global WPS Mac App Store build; corroborated by a separate regional build.
      source: https://github.com/Rsec-1/wps/blob/main/README.md
      source_party: third-party
    paths:
    - value: /Applications/wpsoffice.app/Contents/MacOS/wpsoffice
      role: Installed Mac App Store global bundle executable observed in independent codesign output; alternate installation locations can differ.
      source: https://github.com/Rsec-1/wps/blob/main/README.md
      source_party: third-party
  Linux:
    processes:
    - value: wps
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.wps.Office/blob/master/apply_extra.sh
      source_party: third-party
      command_line_marker: /app/extra/wps-office/wps
    - source_party: third-party
      value: et
      role: Spreadsheet suite launcher and process name; verify native /office6 image on installed
        revision
      source: https://github.com/flathub/com.wps.Office/blob/master/com.wps.Office.yml
      detect: false
    - source_party: third-party
      value: wpp
      role: Presentation suite launcher and process name; verify native /office6 image on installed
        revision
      source: https://github.com/flathub/com.wps.Office/blob/master/com.wps.Office.yml
      detect: false
    - source_party: third-party
      value: wpspdf
      role: PDF suite launcher and process name; verify native /office6 image on installed revision
      source: https://github.com/flathub/com.wps.Office/blob/master/com.wps.Office.yml
      detect: false
    - source_party: third-party
      value: wpscloudsvr
      role: Cloud helper observed in this Flatpak; context only
      source: https://github.com/flathub/com.wps.Office/issues/120
      detect: false
    paths:
    - value: /app/extra/wps-office/office6/wps
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.wps.Office/blob/master/apply_extra.sh
      source_party: third-party
    - source_party: third-party
      value: /app/bin/wps
      role: Flatpak shell launcher, not the native image
      source: https://github.com/flathub/com.wps.Office/blob/master/com.wps.Office.yml
      detect: false
    - source_party: third-party
      value: /app/extra/wps-office/wps
      role: Vendor Writer launch script imported from DEB; wrapper execution target
      source: https://github.com/flathub/com.wps.Office/blob/master/wps.sh
      detect: false
    - source_party: third-party
      value: /app/extra/wps-office/office6/wpscloudsvr
      role: Cloud helper executable path observed in the Flatpak
      source: https://github.com/flathub/com.wps.Office/issues/120
      detect: false
    - value: ~/.var/app/com.wps.Office/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# WPS Office

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:kingsoft:wps_office:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WPS+Office). NVD has the product family a:kingsoft:wps_office; match affected versions to the installed Flathub build. The NVD a:kingsoft:wps_office family includes other versions and Windows-specific findings. The pinned Linux 11.1.0.11723.XA build requires separate platform/version validation; a matching family is not evidence that every family CVE affects this Flatpak.

## Application brief

WPS Office provides Writer, Spreadsheets, Presentation, and PDF applications that read and write common Office and PDF formats. The reviewed com.wps.Office Flatpak is the x86-64 Linux package, not the newer WPS Office 2023 for Linux line. Its manifest pins proprietary vendor DEB 11.1.0.11723.XA as extra-data with a SHA-256 hash. The Flathub command /app/bin/wps is a shell wrapper; symlinked /app/bin/et, /app/bin/wpp, and /app/bin/wpspdf choose the corresponding vendor launch scripts under /app/extra/wps-office/. The vendor suite lives under /app/extra/wps-office/office6/. A Flatpak-specific crash report and independent same-version package inventory corroborate the native Writer image /app/extra/wps-office/office6/wps; other suite executable paths should be confirmed against an installed build before process-image rules are enabled. The sandbox grants network, X11, audio, GPU, selected document and media folders, and removable-media paths. [Official product](https://www.wps.com/) (First party); [exact Flathub listing](https://flathub.org/apps/com.wps.Office) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://www.wps.com/download/) (first-party).
- **macOS:** Mac App Store product `1468073139`; independent installed global-bundle process and path evidence is listed below. [Source](https://apps.apple.com/us/app/wps-office-ai-doc-pdf-sheet/id1468073139) (third-party Store).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.wps.Office) (third-party).

## Endpoint footprint

The [Mac App Store listing](https://apps.apple.com/us/app/wps-office-ai-doc-pdf-sheet/id1468073139) identifies this chart product. An [independent Mac App Store installation and codesign report](https://github.com/Rsec-1/wps/blob/main/README.md) records bundle identifier `com.kingsoft.wpsoffice.mac.global`, Team ID `2G98R5QYU5`, and image `/Applications/wpsoffice.app/Contents/MacOS/wpsoffice`. A separate [WPS community crash report](https://bbs.wps.cn/topic/82203) records the same image on a regional build. [Third-party app inventory](https://www.iboostup.com/app/com.kingsoft.wpsoffice.mac.global) maps the global bundle identifier to Mac App Store ID `1468073139`. Match `wpsoffice` with the Mac bundle path and verify the installed bundle ID, signature, and version; a generic filename or regional installer alone is insufficient.

The reviewed [Flatpak manifest](https://github.com/flathub/com.wps.Office/blob/master/com.wps.Office.yml) declares `wps` as its launch command. The Linux process inventory includes `wps`, with executable path `/app/extra/wps-office/office6/wps`. The Flatpak per-app data and configuration root is `~/.var/app/com.wps.Office/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Core document editing can be local. The reviewed Flatpak grants --share=network and contains a wpscloudsvr helper, so account sign-in, cloud features, updates, templates, and other optional services may produce traffic; exact destinations and enabled features must be confirmed for this older 11.1 build. WPS Cloud documentation identifies drive.wps.com as a service, but a connection to that domain alone cannot establish this Flatpak or prove document upload. Correlate com.wps.Office with the /app/extra/wps-office/office6/ suite images, user account state, file access, and observed egress. The 2026 vendor Linux release explicitly adds international account and cloud services; do not assume those newer behaviors exist in this pinned 2024-era Flatpak.

## Signing certificates

An [independent codesign report of the global Mac App Store bundle](https://github.com/Rsec-1/wps/blob/main/README.md) records Team ID `2G98R5QYU5` and bundle identifier `com.kingsoft.wpsoffice.mac.global`; it does not establish a current leaf subject, serial, or fingerprint. Verify these against the installed Mac bundle before a signer rule is introduced. No product-specific signing certificate subject was verified for the reviewed Linux Flatpak build. The publisher shown by Flathub is **Kingsoft Office Corporation** [on the package listing](https://flathub.org/apps/com.wps.Office) (Third party); that display name is not a cryptographic signer assertion.

## Company and iconography

WPS says Kingsoft Office Software Inc. traces its founding to 1988 in Beijing, China; the WPS word processor launched in 1989. The company supplies Writer, Spreadsheet, Presentation, and PDF branding and reports more than 600 million monthly active users. The WPS global page footer names WPS SOFTWARE PTE. LTD. in Singapore, which is relevant to vendor intake and contracting but does not change the stated Chinese company origin. The reviewed Flathub manifest includes WPS icon sizes 64 through 512 pixels. Neither iconography nor corporate name verifies the installed Flatpak binary signer. [History source](https://www.wps.com/blog/what-is-kingsoft/) (First Party). [Flathub package and icon](https://flathub.org/apps/com.wps.Office) (Third party).

## Analyst notes

The exact manifest installs wps.sh as /app/bin/wps, symlinks et/wpp/wpspdf to that wrapper, and imports vendor DEB launch scripts plus the complete opt/kingsoft/wps-office tree through apply_extra.sh. The wrapper execs /app/extra/wps-office/$(basename "$0"); a same-version independent RPM probe and a com.wps.Office crash report place native suite images under /app/extra/wps-office/office6/. The DEB launch script itself was not inspected; verify /proc/<pid>/exe on a running Flatpak before enforcing exact native path hunts. WPS Office has NVD family a:kingsoft:wps_office, but a current exact Linux release CPE was not established. Historical exploit reports and the May 2026 Japanese named-pipe advisory do not establish risk for the reviewed Linux Flatpak or Mac App Store build. The generated OS-scoped process and path templates are presence leads, not a maliciousness verdict. Validate the installed version and any current product-specific advisory before judging exposure.

## TPRM intake considerations

**Potential risk.** Review document sensitivity, macro and embedded-object handling, external links, PDF parsing, template and extension sources, cloud-sync and AI feature policy, storage region, retention, account controls, and whether the older Linux Flatpak receives security fixes. The vendor lists a newer Linux version 12.1.2.29182 dated October 10, 2026, while the reviewed Flatpak manifest still pins 11.1.0.11723.XA. Validate that the installed revision matches an approved patch baseline; a same-family NVD CPE or Windows-only CVE must not be applied to this Linux build without affected-version and platform evidence. Confirm the legal contracting entity: WPS identifies its Beijing Kingsoft Office lineage, while its global site footer names WPS SOFTWARE PTE. LTD. in Singapore. The package hash and publisher name do not establish a Linux code-signing certificate.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-25 through 2026-12-25 UTC and associated with the mapped CPE family; checked 2026-12-25T16:29:28Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [WPS Office Flathub package and icon](https://flathub.org/apps/com.wps.Office) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.wps.Office/blob/master/com.wps.Office.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.wps.Office/blob/master/apply_extra.sh) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://www.wps.com/download/) (First party)
- [Publisher or project history](https://www.wps.com/blog/what-is-kingsoft/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WPS+Office) (Third party)
- [Mac App Store product 1468073139](https://apps.apple.com/us/app/wps-office-ai-doc-pdf-sheet/id1468073139) (Third-party Store)
- [Independent installed Mac App Store bundle and codesign output](https://github.com/Rsec-1/wps/blob/main/README.md) (Third party)
- [Independent Mac bundle inventory and App Store link](https://www.iboostup.com/app/com.kingsoft.wpsoffice.mac.global) (Third party)
- [Regional Mac crash report with same image path](https://bbs.wps.cn/topic/82203) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
