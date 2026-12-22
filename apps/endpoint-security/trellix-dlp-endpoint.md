---
title: Trellix DLP Endpoint
slug: trellix-dlp-endpoint
category: endpoint-security
summary: Trellix data loss prevention endpoint client for managed Windows and macOS devices.
vendor: Trellix
website: https://www.trellix.com/en-us/products/dlp-endpoint.html
supported_os:
- name: Windows
  scope: Trellix DLP Endpoint for Windows client, managed through ePO.
  source: https://docs.trellix.com/data-and-email/docs/system-requirements-trellix-dlp-endpoint-3
  source_party: first-party
- name: macOS
  scope: Trellix DLP Endpoint for Mac client, separate from Trellix Agent.
  source: https://docs.trellix.com/data-and-email/docs/system-requirements-trellix-dlp-endpoint-3
  source_party: first-party
indicators:
  binaries:
  - value: fcag.exe
    role: Windows DLP client
    source: https://docs.trellix.com/data-and-email/docs/trellix-data-loss-prevention-endpoint-11141-release-notes-2
    source_party: first-party
  - value: fcags.exe
    role: Windows DLP client service; exact executable corroborated in 11.12 package inventory
    source: https://www.advanceduninstaller.com/Trellix-Data-Loss-Prevention---Endpoint-d5b550f09e5f4f197f1b4fe23ccdcf45-application.htm
    source_party: third-party
  - value: fcagte.exe
    role: Windows DLP text extractor; exact executable corroborated in 11.12 package inventory
    source: https://www.advanceduninstaller.com/Trellix-Data-Loss-Prevention---Endpoint-d5b550f09e5f4f197f1b4fe23ccdcf45-application.htm
    source_party: third-party
  paths:
  - value: C:\Program Files\McAfee\DLP\Agent\
    role: Windows DLP client directory in 11.12 package inventory
    source: https://www.advanceduninstaller.com/Trellix-Data-Loss-Prevention---Endpoint-d5b550f09e5f4f197f1b4fe23ccdcf45-application.htm
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: datalossd
      role: macOS DLP client process in 11.13 release notes
      source: https://docs.trellix.com/data-and-email/docs/trellix-dlp-endpoint-for-mac-11-13-0-release-notes
      source_party: first-party
    paths: []
recent_research:
- title: Trellix DLP Endpoint for Windows 11.14.1 Release Notes
  url: https://docs.trellix.com/data-and-email/docs/trellix-data-loss-prevention-endpoint-11141-release-notes-2
  published_utc: '2026-11-05'
  scope_note: Publisher documents security control changes and client fixes; this is a product update, not an exploitation
    report.
- title: Trellix DLP Endpoint for Mac 11.13.0 Release Notes
  url: https://docs.trellix.com/data-and-email/docs/trellix-dlp-endpoint-for-mac-11-13-0-release-notes
  published_utc: '2026-09-01'
  scope_note: Publisher documents macOS data discovery and browser extension fixes; this is a product update.
updated: '2026-12-22'
updated_utc: '2026-12-22T22:23:02Z'
---

# Trellix DLP Endpoint

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:trellix:data_loss_prevention:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trellix%20Data%20Loss%20Prevention). The trellix:data_loss_prevention CPE family includes DLP Endpoint for Windows and may span broader DLP components or historical versions. Do not infer that every family CVE affects the installed Mac or Windows agent.

## Application brief

[Trellix DLP Endpoint](https://www.trellix.com/en-us/products/dlp-endpoint.html) inspects data movement and applies endpoint data-protection rules for managed devices. The product is part of the former McAfee Enterprise DLP lineage and can be managed through ePolicy Orchestrator. It is separate from Trellix Endpoint Security antivirus, the base Trellix Agent, and network DLP appliances.

## Endpoint footprint

The [current Windows release notes](https://docs.trellix.com/data-and-email/docs/trellix-data-loss-prevention-endpoint-11141-release-notes-2) identify `fcag.exe` as the DLP Endpoint client. [Trellix's status reference](https://docs.trellix.com/data-and-email/docs/checking-the-agent-status-1) names the `Fcag` client, `Fcags` service, `Fcagte` text extractor, and `Fcagwd` watchdog roles; a [version 11.12 package inventory](https://www.advanceduninstaller.com/Trellix-Data-Loss-Prevention---Endpoint-d5b550f09e5f4f197f1b4fe23ccdcf45-application.htm) corroborates `fcag.exe`, `fcags.exe`, and `fcagte.exe` under `C:\Program Files\McAfee\DLP\Agent\`. It also lists `fcagswd.exe`, but the published watchdog role spelling differs, so that filename is not promoted as a current detector. The McAfee folder name persists after Trellix rebranding.

The [Mac 11.13.0 notes](https://docs.trellix.com/data-and-email/docs/trellix-dlp-endpoint-for-mac-11-13-0-release-notes) identify `datalossd` as a DLP client process. A reliable current full image path was not found in public documentation, so the process is the Mac indicator and path matching is omitted. The [system requirements](https://docs.trellix.com/data-and-email/docs/system-requirements-trellix-dlp-endpoint-3) document Windows and Mac client packages; no Linux DLP Endpoint client package was verified.

## Network telemetry

The Windows status view [reports connectivity to the configured ePO address](https://docs.trellix.com/data-and-email/docs/checking-the-agent-status-1), and the [11.14.1 notes](https://docs.trellix.com/data-and-email/docs/trellix-data-loss-prevention-endpoint-11141-release-notes-2) discuss secure communication between ePO and managed systems. A fixed Trellix public hostname is not sufficient to identify the DLP component. Correlate process, agent GUID, ePO address, policy, and incident flow; distinguish base Trellix Agent traffic from DLP client activity.

## Signing certificates

A [third-party inspection](https://www.freefixer.com/library/file/fcag.exe-302297/) reports `McAfee, Inc.` as signer of a legacy `fcag.exe` version 11.0.500. That is historical signer-name evidence only; current Trellix-branded 11.14 binaries may have a different signer. No current Windows certificate fingerprint or macOS Team ID was established. Verify the installed binary before signer-only hunting.

## Company and iconography

[Trellix's corporate timeline](https://careers.trellix.com/about-us/) dates the Trellix launch to January 2022 after McAfee Enterprise and FireEye joined under STG; the company launched in San Jose, California. The [11.10 rebranding notes](https://docs.trellix.com/data-and-email/docs/trellix-data-loss-prevention-endpoint-for-windows-11-10-0-release-notes) explain why older McAfee names and paths coexist with Trellix branding. Use the [current product page](https://www.trellix.com/en-us/products/dlp-endpoint.html) for iconography; a tray icon alone cannot distinguish DLP from other Trellix components.

## Analyst notes

Verify the installed DLP client version, ePO extension version, and platform package. Treat shared Trellix Agent processes as separate. On macOS, request a package manifest before path or signer matching; on Windows, guard `fcag.exe` with the product folder and current signer.

## TPRM intake considerations

**Potential risk.** The DLP client can inspect sensitive files, browser events, removable storage, clipboard, and printed output according to policy. Evidence archives and admin challenge-response settings need strong access controls.

**Questions and evidence to request.** Confirm the exact Windows and Mac modules, ePO hosting model and region, incident content capture, evidence encryption, retention, role and MFA settings, policy exceptions, signing transition after McAfee rebranding, update cadence, outage behavior, subprocessors, and offboarding process.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-22 through 2026-12-22 UTC and associated with the mapped CPE family; checked 2026-12-22T22:10:05Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

Reviewed product-scoped security research and updates in the past six calendar months as of 2026-12-10:

- [Trellix DLP Endpoint for Windows 11.14.1 Release Notes](https://docs.trellix.com/data-and-email/docs/trellix-data-loss-prevention-endpoint-11141-release-notes-2) — 2026-11-05 UTC. Publisher documents security control changes and client fixes; this is a product update, not an exploitation report.
- [Trellix DLP Endpoint for Mac 11.13.0 Release Notes](https://docs.trellix.com/data-and-email/docs/trellix-dlp-endpoint-for-mac-11-13-0-release-notes) — 2026-09-01 UTC. Publisher documents macOS data discovery and browser extension fixes; this is a product update.
