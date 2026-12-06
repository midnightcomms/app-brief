---
title: Sophos Endpoint
slug: sophos-endpoint
category: endpoint-security
summary: Endpoint security suite managed from Sophos Central.
vendor: Sophos
website: https://www.sophos.com/en-us/products/endpoint-antivirus
updated: '2026-12-06'
updated_utc: '2026-12-06T21:15:27Z'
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
platform_indicators:
  macOS:
    processes:
    - value: SophosScanD
      role: Sophos Endpoint macOS scan system-extension component named in vendor troubleshooting guidance
      source: https://support.sophos.com/support/s/article/KBA-000008813?language=en_US
      source_party: first-party
    paths:
    - value: /Applications/Sophos/Sophos Scan.app/Contents/MacOS/
      role: macOS scan component bundle directory in Sophos Endpoint extension guidance; native executable path not fully established
      source: https://support.sophos.com/support/s/article/KBA-000008813?language=en_US
      source_party: first-party
      detect: false
    - value: /Applications/Sophos/Sophos Scan.app/Contents/MacOS/SophosScanD.app
      role: Nested scan system-extension bundle observed in an Endpoint-specific support discussion; context only, not the inner executable
      source: https://community.sophos.com/sophos-endpoint/f/discussions/131298/uninstalling-sophos-endpoint/489755
      source_party: third-party
      detect: false
    - value: /Applications/Sophos/Sophos Network Extension.app
      role: Separate Sophos Endpoint macOS network-extension bundle; context only
      source: https://support.sophos.com/support/s/article/KBA-000008813?language=en_US
      source_party: first-party
      detect: false
    - value: /Library/Sophos Anti-Virus/SophosUpdater.app
      role: Sophos macOS updater bundle used in vendor full-disk-access guidance; context only
      source: https://docs.sophos.com/central/Customer/help/en-us/PeopleAndDevices/ProtectDevices/EndpointProtection/MacSecurityPermissions/index.html
      source_party: first-party
      detect: false
recent_research:
- title: Resolved LPE in Endpoint for macOS (CVE-2026-18367)
  url: https://www.sophos.com/en-us/security-advisories/sophos-sa-20260806-ep-macos-lpe
  published_utc: '2026-08-06'
  scope_note: Sophos reports a fixed local privilege escalation in Endpoint for macOS and says it has no evidence of exploitation
    or customer impact.
---

# Sophos Endpoint

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:sophos:endpoint_protection:*:*:*:*:*:*:*:*`, `cpe:2.3:a:sophos:intercept_x_endpoint:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Sophos+Endpoint). Endpoint Protection and Intercept X Endpoint cover the endpoint suite; the distinct Taegis agent is excluded.

## Application brief

[Sophos Endpoint](https://www.sophos.com/en-us/products/endpoint-antivirus) is endpoint security suite managed from Sophos Central. Its Windows components report health and support live query and response workflows. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

[Sophos Endpoint's system-extension troubleshooting guide](https://support.sophos.com/support/s/article/KBA-000008813?language=en_US) names `SophosScanD` in `/Applications/Sophos/Sophos Scan.app/Contents/MacOS/` and a separate `/Applications/Sophos/Sophos Network Extension.app` bundle (source party: first-party; scope: Sophos Fusion Mac Endpoint 2024.1.x and later on macOS 14; reviewed 2026-12-06T21:15:27Z). An [Endpoint-specific support discussion](https://community.sophos.com/sophos-endpoint/f/discussions/131298/uninstalling-sophos-endpoint/489755) gives the nested `SophosScanD.app` path (source party: third-party; scope: a Big Sur/Monterey Endpoint installation; reviewed 2026-12-06T21:17:35Z). These sources verify the scan component name and bundle locations, but not the full native executable path inside that nested app. [Sophos macOS security-permission guidance](https://docs.sophos.com/central/Customer/help/en-us/PeopleAndDevices/ProtectDevices/EndpointProtection/MacSecurityPermissions/index.html) also identifies `/Library/Sophos Anti-Virus/SophosUpdater.app` as an updater bundle. The bundle paths are context only; installed modules and extension behavior vary by release. Corroborate the system-extension bundle identifier and observed signer before attribution.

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

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [Resolved LPE in Endpoint for macOS (CVE-2026-18367)](https://www.sophos.com/en-us/security-advisories/sophos-sa-20260806-ep-macos-lpe) — 2026-08-06 UTC. Sophos reports a fixed local privilege escalation in Endpoint for macOS and says it has no evidence of exploitation or customer impact.
