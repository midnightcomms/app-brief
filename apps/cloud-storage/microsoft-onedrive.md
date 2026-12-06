---
title: Microsoft OneDrive
slug: microsoft-onedrive
category: cloud-storage
summary: Microsoft file synchronization client for OneDrive and SharePoint libraries.
vendor: Microsoft
website: https://www.microsoft.com/microsoft-365/onedrive/online-cloud-storage
first_party_domains: [microsoft.com]
updated: '2026-12-06'
updated_utc: '2026-12-06T14:37:00Z'
supported_os:
- name: Windows
  scope: Desktop sync client; feature and version support follow the linked vendor
    requirements.
  source: https://support.microsoft.com/en-us/onedrive/onedrive-system-requirements
- name: macOS
  scope: Desktop sync client; feature and version support follow the linked vendor
    requirements.
  source: https://support.microsoft.com/en-us/onedrive/onedrive-system-requirements
- name: Android
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://support.microsoft.com/en-us/onedrive/onedrive-system-requirements
- name: iOS
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://support.microsoft.com/en-us/onedrive/onedrive-system-requirements
indicators:
  binaries:
  - value: OneDrive.exe
    role: Windows application process
    source: https://learn.microsoft.com/en-us/sharepoint/use-group-policy
  paths: []
  domains: []
  certificates: []
recent_research: []
chart_aliases:
- source_type: macos
  source_id: '823766827'
  name: OneDrive
  identity_source: https://apps.apple.com/us/app/onedrive/id823766827
  corroboration_source: https://learn.microsoft.com/en-us/purview/endpoint-dlp-create-policy-auto-quarantine-for-onedrive
  scope_note: The Mac App Store OneDrive listing and Microsoft executable guidance
    identify the same sync client as the Microsoft OneDrive brief.
platform_indicators:
  macOS:
    processes:
    - value: OneDrive
      role: OneDrive macOS sync process
      source: https://learn.microsoft.com/en-us/purview/endpoint-dlp-create-policy-auto-quarantine-for-onedrive
      source_party: first-party
    paths:
    - value: /Applications/OneDrive.app/Contents/MacOS/OneDrive
      role: macOS OneDrive sync executable in the application bundle
      source: https://learn.microsoft.com/en-us/purview/endpoint-dlp-create-policy-auto-quarantine-for-onedrive
      source_party: first-party
---

# Microsoft OneDrive

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:microsoft:onedrive:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+OneDrive). The reviewed NVD application family identifies Microsoft OneDrive; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[Microsoft OneDrive](https://www.microsoft.com/microsoft-365/onedrive/online-cloud-storage) is microsoft file synchronization client for OneDrive and SharePoint libraries. The Windows sync process can hydrate and upload local files and apply Known Folder Move under policy. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `OneDrive.exe` on Windows. [Review the source](https://learn.microsoft.com/en-us/sharepoint/use-group-policy) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

Microsoft's [Endpoint DLP guidance](https://learn.microsoft.com/en-us/purview/endpoint-dlp-create-policy-auto-quarantine-for-onedrive) (First party) gives `/Applications/OneDrive.app/Contents/MacOS/OneDrive` as the macOS executable for the OneDrive sync app. The [Mac App Store listing](https://apps.apple.com/us/app/onedrive/id823766827) identifies the OneDrive product and Microsoft publisher. This path describes the standard application bundle, while a user may install or rename the bundle elsewhere; verify the app bundle ID, code signature, and account context.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Microsoft** brand. The [official product site](https://www.microsoft.com/microsoft-365/onedrive/online-cloud-storage) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Misconfigured sync, external sharing, or a compromised account can spread or disclose business files. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Synchronized files, file metadata, user identities, sharing links, and device information. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 1.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-65680](https://nvd.nist.gov/vuln/detail/CVE-2026-65680) | 2026-08-11 | Improper link resolution before file access ('link following') in Microsoft OneDrive allows an authorized attacker to elevate privileges locally. | 6.7 (v3.1, MEDIUM) |

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
