---
title: Webex App
slug: webex
category: collaboration
summary: Cisco collaboration client for meetings, messaging, and calling.
vendor: Cisco
website: https://www.webex.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:15:38Z'
supported_os:
- name: Windows
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://help.webex.com/en-us/article/fz1e4b/System-Requirements-for-Cisco-Webex-Services
- name: macOS
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://help.webex.com/en-us/article/fz1e4b/System-Requirements-for-Cisco-Webex-Services
- name: Linux
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://help.webex.com/en-us/article/fz1e4b/System-Requirements-for-Cisco-Webex-Services
- name: Android
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://help.webex.com/en-us/article/fz1e4b/System-Requirements-for-Cisco-Webex-Services
- name: iOS
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://help.webex.com/en-us/article/fz1e4b/System-Requirements-for-Cisco-Webex-Services
indicators:
  binaries:
  - value: CiscoCollabHost.exe
    role: Windows application process
    source: https://github.com/ScoopInstaller/Extras/blob/master/bucket/webex.json
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Webex
      role: Webex App macOS main executable shown in an Apple training codesign example
      source: https://static1.squarespace.com/static/6411c838a6d97e22f974d3c4/t/66e57ec36648381e69d4bd5d/1726316251156/Apple_Device_Support_Activity_Guide_Mac_2024.pdf#page=125
      source_party: third-party
    paths:
    - value: /Applications/Webex.app/Contents/MacOS/Webex
      role: Webex App macOS executable in the 2024 training example; verify current package
      source: https://static1.squarespace.com/static/6411c838a6d97e22f974d3c4/t/66e57ec36648381e69d4bd5d/1726316251156/Apple_Device_Support_Activity_Guide_Mac_2024.pdf#page=125
      source_party: third-party
recent_research: []
---

# Webex App

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Webex+App). NVD search returned only an old iOS WebEx CPE and CPEs for the Webex web app; no exact current desktop Webex App CPE was established.

## Application brief

[Webex App](https://www.webex.com/) is cisco collaboration client for meetings, messaging, and calling. The Windows host process supports conferencing and collaboration; installed components vary by Webex package and version. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The community package manifest identifies `CiscoCollabHost.exe` on Windows. [Review the source](https://github.com/ScoopInstaller/Extras/blob/master/bucket/webex.json) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, an [Apple device-support training example](https://static1.squarespace.com/static/6411c838a6d97e22f974d3c4/t/66e57ec36648381e69d4bd5d/1726316251156/Apple_Device_Support_Activity_Guide_Mac_2024.pdf#page=125) shows the Webex App executable as `Webex` at `/Applications/Webex.app/Contents/MacOS/Webex`, with identifier `Cisco-Systems.Spark`. The [current Webex Homebrew cask](https://formulae.brew.sh/cask/webex) confirms the `Webex.app` destination but does not identify its inner executable. Verify the installed build; the separate Webex Meetings client and older Webex Teams builds can have different images.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Cisco** brand. The [official product site](https://www.webex.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** External meetings, recordings, and message retention can expose communications beyond the intended audience. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Meeting content, messages, recordings, call metadata, and shared files. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
