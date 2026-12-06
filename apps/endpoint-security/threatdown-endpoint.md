---
title: ThreatDown Endpoint
slug: threatdown-endpoint
category: endpoint-security
summary: Cloud-managed endpoint protection and detection product from Malwarebytes.
vendor: Malwarebytes
website: https://www.threatdown.com/
updated: '2026-12-05'
updated_utc: '2026-12-05T23:06:58Z'
supported_os:
- name: Windows
  scope: Endpoint agent; feature and version support follow the linked vendor requirements.
  source: https://support.threatdown.com/hc/en-us/articles/4686971340819-System-requirements-for-OneView
- name: macOS
  scope: Endpoint agent; feature and version support follow the linked vendor requirements.
  source: https://support.threatdown.com/hc/en-us/articles/4686971340819-System-requirements-for-OneView
- name: Linux
  scope: Endpoint agent with feature differences; feature and version support follow the linked vendor requirements.
  source: https://support.threatdown.com/hc/en-us/articles/4686971340819-System-requirements-for-OneView
indicators:
  binaries:
  - value: MBCloudEA.exe
    role: Windows application process
    source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
  - value: MBAMService.exe
    role: Windows application process
    source: https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components
  paths: []
  domains: []
  certificates: []
recent_research: []
---

# ThreatDown Endpoint

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:malwarebytes:endpoint_detection_and_response:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Malwarebytes+Endpoint). The legacy Malwarebytes EDR CPE identifies a Linux component of the ThreatDown endpoint suite; this mapping does not cover every plan or operating system.

## Application brief

[ThreatDown Endpoint](https://www.threatdown.com/) is cloud-managed endpoint protection and detection product from Malwarebytes. Its agent and protection service collect endpoint state and enforce prevention settings. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `MBCloudEA.exe`, `MBAMService.exe` on Windows. [Review the source](https://support.threatdown.com/hc/en-us/articles/7419721172883-Endpoint-Agent-system-components) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Malwarebytes** brand. The [official product site](https://www.threatdown.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Policy authority, remediation actions, and endpoint telemetry transfer need vendor intake review. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Endpoint inventory, detections, quarantine metadata, and user or device identifiers. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
