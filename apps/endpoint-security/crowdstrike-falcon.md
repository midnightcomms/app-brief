---
title: CrowdStrike Falcon Sensor
slug: crowdstrike-falcon
category: endpoint-security
summary: Cloud-managed endpoint security sensor for prevention, detection, and response.
vendor: CrowdStrike
website: https://www.crowdstrike.com/platform/
updated: '2026-12-05'
updated_utc: '2026-12-05T21:13:16Z'
supported_os:
- name: Windows
  scope: Endpoint sensor; feature and version support follow the linked vendor requirements.
  source: https://www.crowdstrike.com/en-gb/products/faq/
- name: macOS
  scope: Endpoint sensor; feature and version support follow the linked vendor requirements.
  source: https://www.crowdstrike.com/en-gb/products/faq/
- name: Linux
  scope: Endpoint sensor; feature and version support follow the linked vendor requirements.
  source: https://www.crowdstrike.com/en-gb/products/faq/
indicators:
  binaries:
  - value: CSFalconService.exe
    role: Windows application process
    source: https://www.crowdstrike.com/wp-content/uploads/2024/07/Repairing-Falcon-Windows-Sensors-1.pdf
  paths:
  - value: C:\Program Files\CrowdStrike\
    role: Documented Windows application directory
    source: https://www.crowdstrike.com/wp-content/uploads/2024/07/Repairing-Falcon-Windows-Sensors-1.pdf
  domains: []
  certificates: []
recent_research: []
---

# CrowdStrike Falcon Sensor

## Application brief

[CrowdStrike Falcon Sensor](https://www.crowdstrike.com/platform/) is cloud-managed endpoint security sensor for prevention, detection, and response. The Windows service collects endpoint events and may apply prevention or response policies from the tenant. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `CSFalconService.exe` on Windows. [Review the source](https://www.crowdstrike.com/wp-content/uploads/2024/07/Repairing-Falcon-Windows-Sensors-1.pdf) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files\CrowdStrike\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **CrowdStrike** brand. The [official product site](https://www.crowdstrike.com/platform/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Tenant privileges, telemetry retention, and response authority require review because the sensor is deeply integrated. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Process and file telemetry, device identities, alerts, and response artifacts. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
