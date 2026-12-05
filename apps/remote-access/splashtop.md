---
title: Splashtop
slug: splashtop
category: remote-access
summary: Remote access platform using a streamer on controlled devices and operator clients for sessions.
vendor: Splashtop
website: https://www.splashtop.com/
updated: '2026-12-05'
updated_utc: '2026-12-05T21:13:16Z'
supported_os:
- name: Windows
  scope: Business client and streamer; feature and version support follow the linked vendor requirements.
  source: https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212729003-System-Requirements
- name: macOS
  scope: Business client and streamer; feature and version support follow the linked vendor requirements.
  source: https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212729003-System-Requirements
- name: Linux
  scope: Business client with feature limits; feature and version support follow the linked vendor requirements.
  source: https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212729003-System-Requirements
- name: Android
  scope: Mobile client; feature and version support follow the linked vendor requirements.
  source: https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212729003-System-Requirements
- name: iOS
  scope: Mobile client; feature and version support follow the linked vendor requirements.
  source: https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212729003-System-Requirements
indicators:
  binaries:
  - value: SRManager.exe
    role: Windows application process
    source: https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212724303-How-to-fix-Unable-to-reach-Splashtop-servers-error-on-Splashtop
  paths: []
  domains: []
  certificates: []
recent_research: []
---

# Splashtop

## Application brief

[Splashtop](https://www.splashtop.com/) is remote access platform using a streamer on controlled devices and operator clients for sessions. The streamer maintains service connectivity for remote control and can support file transfer and session recording by edition. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `SRManager.exe` on Windows. [Review the source](https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212724303-How-to-fix-Unable-to-reach-Splashtop-servers-error-on-Splashtop) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Splashtop** brand. The [official product site](https://www.splashtop.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Persistent streamer deployment and operator entitlements need explicit ownership and session audit. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Remote screen data, session logs, device metadata, and transferred files. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
