---
title: Microsoft Word
slug: microsoft-word
category: productivity
summary: Microsoft 365 word processor for documents, templates, comments, and collaboration.
vendor: Microsoft
website: https://www.microsoft.com/microsoft-365/word
updated: '2026-12-05'
updated_utc: '2026-12-05T21:13:16Z'
supported_os:
- name: Windows
  scope: Desktop app; feature and version support follow the linked vendor requirements.
  source: https://support.microsoft.com/en-us/office/system-requirements/system-requirements-for-microsoft-365-for-home-use
- name: macOS
  scope: Desktop app; feature and version support follow the linked vendor requirements.
  source: https://support.microsoft.com/en-us/office/system-requirements/system-requirements-for-microsoft-365-for-home-use
- name: Android
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://support.microsoft.com/en-us/office/system-requirements/system-requirements-for-microsoft-365-for-home-use
- name: iOS
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://support.microsoft.com/en-us/office/system-requirements/system-requirements-for-microsoft-365-for-home-use
indicators:
  binaries:
  - value: WINWORD.EXE
    role: Windows application process
    source: https://support.microsoft.com/en-au/office/lifecycle/command-line-switches-for-microsoft-office-products
  paths:
  - value: C:\Program Files\Microsoft Office\root\Office16\
    role: Documented Windows application directory
    source: https://support.microsoft.com/en-au/office/lifecycle/command-line-switches-for-microsoft-office-products
  domains: []
  certificates: []
recent_research: []
---

# Microsoft Word

## Application brief

[Microsoft Word](https://www.microsoft.com/microsoft-365/word) is microsoft 365 word processor for documents, templates, comments, and collaboration. Its desktop process opens document content and may authenticate to OneDrive or SharePoint for coauthoring and autosave. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `WINWORD.EXE` on Windows. [Review the source](https://support.microsoft.com/en-au/office/lifecycle/command-line-switches-for-microsoft-office-products) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files\Microsoft Office\root\Office16\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Microsoft** brand. The [official product site](https://www.microsoft.com/microsoft-365/word) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Macros, add-ins, and shared documents create data exposure and execution risk if controls are weak. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Document text, comments, metadata, credentials, and cloud sharing settings. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
