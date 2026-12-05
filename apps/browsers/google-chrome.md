---
title: Google Chrome
slug: google-chrome
category: browsers
summary: Chromium-based browser with managed profiles, extensions, synchronization, and enterprise policies.
vendor: Google
website: https://www.google.com/chrome/
updated: '2026-12-05'
updated_utc: '2026-12-05T21:13:16Z'
supported_os:
- name: Windows
  scope: Desktop browser; feature and version support follow the linked vendor requirements.
  source: https://support.google.com/chrome/answer/95346?hl=en
- name: macOS
  scope: Desktop browser; feature and version support follow the linked vendor requirements.
  source: https://support.google.com/chrome/answer/95346?hl=en
- name: Linux
  scope: Desktop browser; feature and version support follow the linked vendor requirements.
  source: https://support.google.com/chrome/answer/95346?hl=en
- name: Android
  scope: Mobile browser; feature and version support follow the linked vendor requirements.
  source: https://support.google.com/chrome/answer/95346?hl=en
- name: iOS
  scope: Mobile browser; feature and version support follow the linked vendor requirements.
  source: https://support.google.com/chrome/answer/95346?hl=en
indicators:
  binaries:
  - value: chrome.exe
    role: Windows application process
    source: https://support.google.com/chrome/answer/142063?hl=en
  paths: []
  domains: []
  certificates: []
recent_research: []
---

# Google Chrome

## Application brief

[Google Chrome](https://www.google.com/chrome/) is chromium-based browser with managed profiles, extensions, synchronization, and enterprise policies. It renders web content in multiple processes and can synchronize bookmarks, history, credentials, and extensions when users sign in. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `chrome.exe` on Windows. [Review the source](https://support.google.com/chrome/answer/142063?hl=en) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Google** brand. The [official product site](https://www.google.com/chrome/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** A malicious extension or unmanaged profile can expose web sessions and locally saved credentials. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Browsing history, account identifiers, synced credentials, extension permissions, and diagnostic data. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
