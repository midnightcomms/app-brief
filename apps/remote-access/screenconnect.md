---
title: ScreenConnect
slug: screenconnect
category: remote-access
summary: Remote support and access platform with persistent access agents and technician clients.
vendor: ConnectWise
website: https://www.connectwise.com/platform/screenconnect
first_party_domains: [screenconnect.com]
updated: '2026-12-05'
updated_utc: '2026-12-05T22:01:08Z'
supported_os:
- name: Windows
  scope: Access agent and control client; feature and version support follow the linked vendor requirements.
  source: https://www.screenconnect.com/features/compatibility
- name: macOS
  scope: Access agent and control client; feature and version support follow the linked vendor requirements.
  source: https://www.screenconnect.com/features/compatibility
- name: Linux
  scope: Access agent and control client; feature and version support follow the linked vendor requirements.
  source: https://www.screenconnect.com/features/compatibility
- name: Android
  scope: Mobile client; feature and version support follow the linked vendor requirements.
  source: https://www.screenconnect.com/features/compatibility
- name: iOS
  scope: Mobile client; feature and version support follow the linked vendor requirements.
  source: https://www.screenconnect.com/features/compatibility
indicators:
  binaries:
  - value: ScreenConnect.ClientService.exe
    role: Windows application process
    source: https://www.microsoft.com/en-us/security/blog/2026/09/29/phishing-abuses-rmm-tools-persistent-access/
  - value: ScreenConnect.WindowsClient.exe
    role: Windows application process
    source: https://www.microsoft.com/en-us/security/blog/2026/09/29/phishing-abuses-rmm-tools-persistent-access/
  paths: []
  domains: []
  certificates: []
recent_research:
- title: SCKit abuses ScreenConnect to deploy remote access and target technician
    sessions
  url: https://www.microsoft.com/en-us/security/blog/2026/11/13/sckit-abuses-screenconnect-deploy-remote-access-target-technician-sessions/
  published_utc: '2026-11-13'
  scope_note: Microsoft analyzes threat actor abuse of ScreenConnect and SCKit.
---

# ScreenConnect

## Application brief

[ScreenConnect](https://www.connectwise.com/platform/screenconnect) is remote support and access platform with persistent access agents and technician clients. The access service can maintain remote reachability while the client supports attended support sessions. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `ScreenConnect.ClientService.exe`, `ScreenConnect.WindowsClient.exe` on Windows. [Review the source](https://www.microsoft.com/en-us/security/blog/2026/09/29/phishing-abuses-rmm-tools-persistent-access/) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **ConnectWise** brand. The [official product site](https://www.connectwise.com/platform/screenconnect) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** An unexpected access agent can give an external operator durable interactive control. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Screen content, device inventory, session recordings, chat, and transferred files. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## Threat intelligence and security research

Reviewed research published in the past 90 days as of 2026-12-05:

- [SCKit abuses ScreenConnect to deploy remote access and target technician sessions](https://www.microsoft.com/en-us/security/blog/2026/11/13/sckit-abuses-screenconnect-deploy-remote-access-target-technician-sessions/) — 2026-11-13 UTC. Microsoft analyzes threat actor abuse of ScreenConnect and SCKit.
