---
title: LibreOffice
slug: libreoffice
category: productivity
summary: Open-source office suite for documents, spreadsheets, presentations, and databases.
vendor: The Document Foundation
website: https://www.libreoffice.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:18:35Z'
supported_os:
- name: Windows
  scope: Desktop suite; feature and version support follow the linked vendor requirements.
  source: https://www.libreoffice.org/get-help/system-requirements/
- name: macOS
  scope: Desktop suite; feature and version support follow the linked vendor requirements.
  source: https://www.libreoffice.org/get-help/system-requirements/
- name: Linux
  scope: Desktop suite; feature and version support follow the linked vendor requirements.
  source: https://www.libreoffice.org/get-help/system-requirements/
indicators:
  binaries:
  - value: soffice.exe
    role: Windows application process
    source: https://github.com/ScoopInstaller/Extras/blob/master/bucket/libreoffice.json
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: soffice
      role: LibreOffice macOS launcher observed in version 25.8.3.2 support discussion
      source: https://bugs.documentfoundation.org/show_bug.cgi?id=169711
      source_party: third-party
    paths:
    - value: /Applications/LibreOffice.app/Contents/MacOS/soffice
      role: macOS LibreOffice executable path in the same support discussion
      source: https://bugs.documentfoundation.org/show_bug.cgi?id=169711
      source_party: third-party
  Linux:
    processes:
    - value: soffice.bin
      role: LibreOffice runtime process; corroborate with the Flatpak path
      source: https://help.libreoffice.org/latest/en-US/text/shared/guide/start_parameters.html
      source_party: first-party
    paths:
    - value: /app/libreoffice/program/soffice.bin
      role: Observed executable path in the Flathub build
      source: https://github.com/flathub/org.libreoffice.LibreOffice/issues/392
      source_party: third-party
recent_research: []
---

# LibreOffice

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:libreoffice:libreoffice:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LibreOffice). The reviewed NVD application family identifies LibreOffice; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[LibreOffice](https://www.libreoffice.org/) is open-source office suite for documents, spreadsheets, presentations, and databases. The `soffice.exe` launcher starts the desktop suite and opens multiple document formats. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The community package manifest identifies `soffice.exe` on Windows. [Review the source](https://github.com/ScoopInstaller/Extras/blob/master/bucket/libreoffice.json) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

On Linux, [LibreOffice help](https://help.libreoffice.org/latest/en-US/text/shared/guide/start_parameters.html) (First party) identifies `soffice.bin` as the running process. A [Flathub build issue](https://github.com/flathub/org.libreoffice.LibreOffice/issues/392) (Third party) records `/app/libreoffice/program/soffice.bin`. The [Flathub manifest](https://github.com/flathub/org.libreoffice.LibreOffice/blob/98ac207c91900d0100ed5679453f64a97863ea6f/org.libreoffice.LibreOffice.json) identifies the `org.libreoffice.LibreOffice` package and `libreoffice` launcher. Correlate the process with the observed path and Flatpak identity; `soffice.bin` alone can be copied or launched from another package.

A [LibreOffice macOS support discussion](https://bugs.documentfoundation.org/show_bug.cgi?id=169711) (Third party, user-submitted) records `soffice` at `/Applications/LibreOffice.app/Contents/MacOS/soffice` for version 25.8.3.2. This is the Mac application image, distinct from the Linux Flatpak `soffice.bin` path. Confirm the installed suite and signature before attribution.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **The Document Foundation** brand. The [official product site](https://www.libreoffice.org/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Macros, imported documents, and local document storage warrant policy and data handling review. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Documents, spreadsheets, presentations, macros, and local profile settings. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
