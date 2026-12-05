---
title: Microsoft Edge
slug: microsoft-edge
category: browsers
summary: Microsoft browser with managed profiles, extensions, synchronization, and enterprise policy controls.
vendor: Microsoft
website: https://www.microsoft.com/edge
updated: '2026-12-05'
updated_utc: '2026-12-05T21:13:16Z'
supported_os:
- name: Windows
  scope: Desktop browser; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-supported-operating-systems
- name: macOS
  scope: Desktop browser; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-supported-operating-systems
- name: Linux
  scope: Desktop browser; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-supported-operating-systems
- name: Android
  scope: Mobile browser; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-supported-operating-systems
- name: iOS
  scope: Mobile browser; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-supported-operating-systems
indicators:
  binaries:
  - value: msedge.exe
    role: Windows application process
    source: https://learn.microsoft.com/en-us/troubleshoot/microsoft-edge/performance/edge-crashes-fails-to-launch
  paths:
  - value: C:\Program Files (x86)\Microsoft\Edge\Application\
    role: Documented Windows application directory
    source: https://learn.microsoft.com/en-us/troubleshoot/microsoft-edge/performance/edge-crashes-fails-to-launch
  domains: []
  certificates: []
recent_research: []
---

# Microsoft Edge

## Application brief

[Microsoft Edge](https://www.microsoft.com/edge) is microsoft browser with managed profiles, extensions, synchronization, and enterprise policy controls. It can integrate with Microsoft accounts and Microsoft 365 while handling authentication and web content in the endpoint process. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `msedge.exe` on Windows. [Review the source](https://learn.microsoft.com/en-us/troubleshoot/microsoft-edge/performance/edge-crashes-fails-to-launch) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files (x86)\Microsoft\Edge\Application\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Microsoft** brand. The [official product site](https://www.microsoft.com/edge) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Uncontrolled extensions or profile synchronization can expose work sessions and browsing data. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Browser profile data, account tokens, passwords, history, and extensions. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
