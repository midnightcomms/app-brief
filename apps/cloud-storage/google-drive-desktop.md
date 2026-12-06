---
title: Google Drive for desktop
slug: google-drive-desktop
category: cloud-storage
summary: Google file streaming and synchronization client for Drive and shared drives.
vendor: Google
website: https://workspace.google.com/products/drive/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:15:38Z'
supported_os:
- name: Windows
  scope: Desktop sync client; feature and version support follow the linked vendor requirements.
  source: https://support.google.com/drive/answer/2375082
- name: macOS
  scope: Desktop sync client; feature and version support follow the linked vendor requirements.
  source: https://support.google.com/drive/answer/2375082
indicators:
  binaries:
  - value: GoogleDriveFS.exe
    role: Windows application process
    source: https://support.google.com/drive/thread/402032011/google-drive-error-message-on-windows-following-update-and-unable-to-uninstall-or-reinstall?hl=en
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Google Drive
      role: Google Drive for desktop macOS sync client executable
      source: https://learn.microsoft.com/en-us/purview/endpoint-dlp-create-policy-auto-quarantine-for-onedrive
      source_party: third-party
    paths:
    - value: /Applications/Google Drive.app/Contents/MacOS/Google Drive
      role: Google Drive for desktop macOS executable in the standard app bundle
      source: https://learn.microsoft.com/en-us/purview/endpoint-dlp-create-policy-auto-quarantine-for-onedrive
      source_party: third-party
recent_research: []
---

# Google Drive for desktop

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:google:drive:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Google+Drive). NVD calls the desktop sync product Google Drive; this family covers the Drive for desktop client.

## Application brief

[Google Drive for desktop](https://workspace.google.com/products/drive/) is google file streaming and synchronization client for Drive and shared drives. The Windows DriveFS process exposes cloud files through a local mount and may cache content on disk. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `GoogleDriveFS.exe` on Windows. [Review the source](https://support.google.com/drive/thread/402032011/google-drive-error-message-on-windows-following-update-and-unable-to-uninstall-or-reinstall?hl=en) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, [Microsoft's endpoint DLP guidance](https://learn.microsoft.com/en-us/purview/endpoint-dlp-create-policy-auto-quarantine-for-onedrive) identifies the Google Drive for desktop executable as `Google Drive` at `/Applications/Google Drive.app/Contents/MacOS/Google Drive`. [Google's own diagnostic guide](https://knowledge.workspace.google.com/admin/drive/capture-google-drive-for-desktop-logs-for-support) confirms the app's `Contents/MacOS` directory, although it names the separate `diagnostic_tool` there rather than the main sync process. Confirm the installed package path and account configuration before attribution.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Google** brand. The [official product site](https://workspace.google.com/products/drive/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Unapproved accounts or shared-drive access can move sensitive files between local storage and cloud tenants. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Drive files, cache, shared-drive metadata, account tokens, and file access logs. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
