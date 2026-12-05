---
title: Sophos Endpoint
slug: sophos-endpoint
category: endpoint-security
summary: Endpoint security suite managed from Sophos Central.
vendor: Sophos
website: https://www.sophos.com/en-us/products/endpoint-antivirus
updated: '2026-12-05'
updated_utc: '2026-12-05T21:13:16Z'
supported_os:
- name: Windows
  scope: Endpoint agent; feature and version support follow the linked vendor requirements.
  source: https://docs.sophos.com/central/customer/help/en-us/PeopleAndDevices/ProtectDevices/
- name: macOS
  scope: Endpoint agent; feature and version support follow the linked vendor requirements.
  source: https://docs.sophos.com/central/customer/help/en-us/PeopleAndDevices/ProtectDevices/
- name: Linux
  scope: Endpoint agent with feature differences; feature and version support follow the linked vendor requirements.
  source: https://docs.sophos.com/central/customer/help/en-us/PeopleAndDevices/ProtectDevices/
indicators:
  binaries:
  - value: SophosHealth.exe
    role: Windows application process
    source: https://support.sophos.com/support/s/article/KBA-000048553?language=en_US
  - value: SophosLiveQueryService.exe
    role: Windows application process
    source: https://support.sophos.com/support/s/article/KBA-000048553?language=en_US
  paths: []
  domains: []
  certificates: []
recent_research: []
---

# Sophos Endpoint

## Application brief

[Sophos Endpoint](https://www.sophos.com/en-us/products/endpoint-antivirus) is endpoint security suite managed from Sophos Central. Its Windows components report health and support live query and response workflows. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `SophosHealth.exe`, `SophosLiveQueryService.exe` on Windows. [Review the source](https://support.sophos.com/support/s/article/KBA-000048553?language=en_US) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Sophos** brand. The [official product site](https://www.sophos.com/en-us/products/endpoint-antivirus) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Central administrator roles and live response capabilities affect endpoint access and telemetry exposure. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Host inventory, detections, process data, response logs, and device identities. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
