---
title: Forcepoint DLP Endpoint
slug: forcepoint-dlp-endpoint
category: endpoint-security
summary: Endpoint data loss prevention agent that classifies content and enforces configured data-use policies.
vendor: Forcepoint
website: https://www.forcepoint.com/product/dlp
supported_os:
- name: Windows
  scope: Forcepoint DLP Endpoint within the Forcepoint F1E endpoint suite.
  source: https://help.forcepoint.com/endpoint/en-us/onlinehelp/guid-f4dc3752-c91b-41d5-8ff1-e5f76bfb6569.html
  source_party: first-party
- name: macOS
  scope: Forcepoint DLP Endpoint with macOS Full Disk Access requirements.
  source: https://help.forcepoint.com/F1E/en-us/v25/ep_install/D19DA675-72CD-49BD-A5E6-529795064E80.html
  source_party: first-party
indicators:
  binaries:
  - value: wepsvc.exe
    role: Windows endpoint service
    source: https://help.forcepoint.com/endpoint/en-us/onlinehelp/guid-f4dc3752-c91b-41d5-8ff1-e5f76bfb6569.html
    source_party: first-party
  - value: EndPointClassifier.exe
    role: Windows content classification component
    source: https://help.forcepoint.com/endpoint/en-us/onlinehelp/guid-f4dc3752-c91b-41d5-8ff1-e5f76bfb6569.html
    source_party: first-party
  paths:
  - value: C:\Program Files\Forcepoint\DLP\
    role: Current Forcepoint DLP component directory resolved from %programfiles%
    source: https://help.forcepoint.com/endpoint/en-us/onlinehelp/guid-f4dc3752-c91b-41d5-8ff1-e5f76bfb6569.html
    source_party: first-party
  - value: C:\Program Files\Websense\Websense Endpoint\
    role: Legacy F1E directory; context only
    source: https://help.forcepoint.com/dlp/10.3.0/deployctr/9D700CCF-4E5E-4CF3-B36A-067BE18BF634.html
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: wsdlpd
      role: Forcepoint DLP Endpoint macOS daemon
      source: https://help.forcepoint.com/F1E/en-us/v25/ep_install/D19DA675-72CD-49BD-A5E6-529795064E80.html
      source_party: first-party
    - value: EndPointClassifier
      role: DLP content classification process
      source: https://help.forcepoint.com/F1E/en-us/v25/ep_install/D19DA675-72CD-49BD-A5E6-529795064E80.html
      source_party: first-party
    paths:
    - value: /Library/Application Support/Websense Endpoint/DLP/wsdlpd
      role: DLP daemon image for v20.12 and later F1E guidance
      source: https://help.forcepoint.com/F1E/en-us/v25/ep_install/D19DA675-72CD-49BD-A5E6-529795064E80.html
      source_party: first-party
    - value: /Library/Application Support/Websense Endpoint/EPClassifier/EndPointClassifier
      role: DLP classification image
      source: https://help.forcepoint.com/F1E/en-us/v25/ep_install/D19DA675-72CD-49BD-A5E6-529795064E80.html
      source_party: first-party
    - value: /Applications/Forcepoint DLP Endpoint.app
      role: Interactive app bundle; context only
      source: https://help.forcepoint.com/dlp/10.3.0/deployctr/9D700CCF-4E5E-4CF3-B36A-067BE18BF634.html
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-10'
updated_utc: '2026-12-10T15:37:11Z'
---

# Forcepoint DLP Endpoint

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Forcepoint%20DLP%20Endpoint). The NVD Forcepoint One Endpoint CPE covers a broader F1E family, including web security components. An exact DLP Endpoint component CPE was not established.

## Application brief

[Forcepoint DLP Endpoint](https://www.forcepoint.com/product/dlp) is the endpoint enforcement component of Forcepoint's data loss prevention offering. It classifies content and applies policies to user activities and data movement, depending on the deployed package and policy. This brief covers the DLP Endpoint component in the Forcepoint F1E family; Neo processes listed in broader endpoint documentation are not automatically DLP indicators.

## Endpoint footprint

On Windows, the [publisher's endpoint exclusions](https://help.forcepoint.com/endpoint/en-us/onlinehelp/guid-f4dc3752-c91b-41d5-8ff1-e5f76bfb6569.html) identify `wepsvc.exe` and `EndPointClassifier.exe` in `%programfiles%\Forcepoint\DLP`. The published list also includes numerous helper tools and shared Neo components; only the two DLP-specific runtime names are detected here. Older builds may use `C:\Program Files\Websense\Websense Endpoint\`, which is context only because the installation family and release must be verified.

On macOS, [Forcepoint's DLP Full Disk Access guide](https://help.forcepoint.com/F1E/en-us/v25/ep_install/D19DA675-72CD-49BD-A5E6-529795064E80.html) identifies `wsdlpd` at `/Library/Application Support/Websense Endpoint/DLP/wsdlpd` and `EndPointClassifier` at `/Library/Application Support/Websense Endpoint/EPClassifier/EndPointClassifier`. The [deployment test](https://help.forcepoint.com/F1E/en-us/v25/ep_install/966DA894-7849-4CA8-B1FD-C61C9D06996C.html) lists other F1E processes that vary by product, so they are not treated as DLP-specific detections. No Linux DLP Endpoint build was verified.

## Network telemetry

The endpoint reports to the organization's configured Forcepoint DLP management environment; [Forcepoint's product documentation](https://help.forcepoint.com/dlp/10/dlphelp/1F418E97-9F3D-4FE4-9F35-866C1526BB28.html) describes endpoint-to-server communication. The reviewed sources do not establish a stable vendor hostname for this component. Use the local agent configuration, proxy logs, and management-server inventory to validate observed destinations. The broader Neo agent's AWS IoT traffic is not assumed to belong to this DLP package.

## Signing certificates

A [third-party file observation](https://www.freefixer.com/library/file/wepsvc.exe-292431/) reports `Websense, Inc.` as signer of a legacy Forcepoint `wepsvc.exe` 8.5 sample, consistent with Forcepoint's Websense lineage. That certificate is historical; the current DLP build's signer, serial, and fingerprint require local verification. No macOS signing team ID was established for this DLP package.

## Company and iconography

[Forcepoint's 2016 naming announcement](https://www.forcepoint.com/newsroom/2016/raytheonwebsense-now-forcepoint) documents its creation from Raytheon|Websense and related businesses in Austin, Texas. The product's visible macOS menu-bar icon appears only in interactive mode; [the publisher's deployment test](https://help.forcepoint.com/F1E/en-us/v25/ep_install/966DA894-7849-4CA8-B1FD-C61C9D06996C.html) says stealth mode can hide it. The [official product page](https://www.forcepoint.com/product/dlp) is the current brand reference. Confirm the contracting legal entity and package family during procurement.

## Analyst notes

Check the F1E/DLP edition, management-server identity, policy version, package release, signer, and device owner. An F1E shared process or legacy Websense path is not sufficient by itself to prove that DLP Endpoint is deployed.

## TPRM intake considerations

**Potential risk.** Endpoint DLP can inspect sensitive content, browser activity, removable media use, and application traffic. Policy mistakes can block legitimate work or transfer regulated data into management logs.

**Questions and evidence to request.** Document data classes, monitoring channels, policy ownership and change control, administrator privileges, incident review and retention, storage location, subprocessors, agent tamper controls, user notice, exceptions, false-positive handling, and removal. Request an architecture showing whether management is on premises or hosted and whether any Neo modules are included.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:37:11Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-scoped security or malware research was established in the six-month review window. Check current publisher advisories and independent reporting before relying on this list.
