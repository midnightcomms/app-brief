---
title: Box Drive
slug: box-drive
category: cloud-storage
summary: Desktop file system integration for cloud content stored in Box.
vendor: Box
website: https://www.box.com/drive
updated: '2026-12-06'
updated_utc: '2026-12-06T21:13:06Z'
supported_os:
- name: Windows
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://support.box.com/hc/en-us/articles/29475996910867-Box-Drive-Frequently-Asked-Questions
- name: macOS
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://support.box.com/hc/en-us/articles/29475996910867-Box-Drive-Frequently-Asked-Questions
indicators:
  binaries:
  - value: Box.exe
    role: Windows application process
    source: https://support.box.com/hc/en-us/articles/360043695894-Technical-Information-for-Box-Drive-Administrators
  paths:
  - value: C:\Program Files\Box\Box\
    role: Documented Windows application directory
    source: https://support.box.com/hc/en-us/articles/360043695894-Technical-Information-for-Box-Drive-Administrators
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Box
      role: Historical Box Drive macOS process shown in a 2021 diagnostic log; context only
      source: https://community.box.com/support-forum-47/box-drive-hangs-on-startup-detecting-device-id-on-macos-monterey-8766
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Box.app/
      role: Current vendor-documented Box Drive macOS app bundle root; context only, not an executable
      source: https://support.box.com/hc/en-us/articles/360043695894-Technical-Information-for-Box-Drive-Administrators
      source_party: first-party
      detect: false
    - value: /Applications/Box.app/Contents/MacOS/Box
      role: Historical Box Drive executable shown in a 2021 diagnostic log; context only
      source: https://community.box.com/support-forum-47/box-drive-hangs-on-startup-detecting-device-id-on-macos-monterey-8766
      source_party: third-party
      detect: false
recent_research:
- title: Box Drive v2.55.145 - Critical Update
  url: https://support.box.com/hc/en-us/articles/56737045787795-Box-Drive-v2-55-145-Critical-Update
  published_utc: '2026-10-24'
  scope_note: Box says older Box Drive clients trusted compromised eMudhra intermediates, potentially enabling an on-path
    attacker to impersonate Box; v2.55.145 removes that trust.
---

# Box Drive

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Box+Drive). The returned CPE belongs to a third-party Box integration, not Box Drive.

## Application brief

[Box Drive](https://www.box.com/drive) is desktop file system integration for cloud content stored in Box. Box Drive exposes cloud files in Windows Explorer and macOS Finder and maintains local logs and cache. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `Box.exe` on Windows. [Review the source](https://support.box.com/hc/en-us/articles/360043695894-Technical-Information-for-Box-Drive-Administrators) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files\Box\Box\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, [Box's administrator guide](https://support.box.com/hc/en-us/articles/360043695894-Technical-Information-for-Box-Drive-Administrators) identifies `/Applications/Box.app` as the Box Drive bundle, but does not name its executable. A [Box Community diagnostic post](https://community.box.com/support-forum-47/box-drive-hangs-on-startup-detecting-device-id-on-macos-monterey-8766) shows `Box` at `/Applications/Box.app/Contents/MacOS/Box` in a 2021 process listing. Both entries are retained as context only; a current Box Drive package or process observation is needed before publishing a macOS executable hunt. This is Box Drive, not the separate Box Sync product.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Box** brand. The [official product site](https://www.box.com/drive) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Uncontrolled sharing or cache retention can expose files outside approved teams or after offboarding. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Cloud files, cached content, logs, user identity, and sharing permissions. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [Box Drive v2.55.145 - Critical Update](https://support.box.com/hc/en-us/articles/56737045787795-Box-Drive-v2-55-145-Critical-Update) — 2026-10-24 UTC. Box says older Box Drive clients trusted compromised eMudhra intermediates, potentially enabling an on-path attacker to impersonate Box; v2.55.145 removes that trust.
