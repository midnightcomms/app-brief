---
title: Quick Assist
slug: quick-assist
category: remote-access
summary: User-approved Microsoft remote support with screen viewing and optional control.
vendor: Microsoft
website: https://learn.microsoft.com/en-us/windows/client-management/client-tools/quick-assist
updated: '2026-12-07'
updated_utc: '2026-12-07T04:02:29Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Reviewed Microsoft Store package 9P7BP5VNWKX5; observed WindowsApps executable
    is version-specific.
  source: https://apps.microsoft.com/detail/9p7bp5vnwkx5
  source_party: first-party
- name: macOS
  scope: Available only for Microsoft Support interactions; no Mac executable was
    verified.
  source: https://learn.microsoft.com/en-us/windows/client-management/client-tools/quick-assist
  source_party: first-party
indicators:
  binaries:
  - value: QuickAssist.exe
    role: Observed Microsoft Store Quick Assist executable; require Store package
      prefix
    source: https://learn.microsoft.com/en-us/answers/questions/4306570/quick-assist
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\MicrosoftCorporationII.QuickAssist_
    role: Version-independent prefix from observed Store package path; pair with QuickAssist.exe
    source: https://learn.microsoft.com/en-us/answers/questions/4306570/quick-assist
    source_party: third-party
  domains:
  - value: remoteassistance.support.services.microsoft.com
    role: Microsoft-documented session service shared with Remote Help; context only
    source: https://learn.microsoft.com/en-us/windows/client-management/client-tools/quick-assist
    source_party: first-party
    detect: false
  certificates: []
recent_research:
- title: 'From help desk impersonation to AD CS abuse: Investigating ESC1 and ESC8
    intrusion paths'
  url: https://www.microsoft.com/en-us/security/blog/2026/10/30/help-desk-impersonation-ad-cs-abuse-investigating-esc1-esc8-intrusion-paths/
  published_utc: '2026-10-30'
  scope_note: Microsoft Threat Intelligence documents social engineering through Teams
    to obtain user-approved Quick Assist access, followed by portable runtime staging
    and AD CS abuse. This is misuse of legitimate support software, not a Quick Assist
    vulnerability.
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Quick+Assist
  scope_note: The exact Microsoft Quick Assist remote-support client has no NVD CPE
    in the reviewed name search. Intel Quick Assist Technology is unrelated and excluded.
cve_snapshot:
  checked_utc: '2026-12-07T03:45:40Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
---

# Quick Assist

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Quick+Assist). The exact Microsoft Quick Assist remote-support client has no NVD CPE in the reviewed name search. Intel Quick Assist Technology is unrelated and excluded.

## Application brief

[Quick Assist](https://learn.microsoft.com/en-us/windows/client-management/client-tools/quick-assist) is Microsoft's on-demand remote support client. A helper signs in with a Microsoft account or Microsoft Entra ID, shares a short code, and can view a sharer's screen or request control after the sharer consents. Microsoft says the sharer need not authenticate and the session uses its Remote Assistance Service. The Windows Store app uses Edge WebView2. This card tracks Store product `9P7BP5VNWKX5`, not Windows' older built-in Quick Assist executable or Intune Remote Help. It is categorized as remote access because the documented flow is a user-approved support session rather than persistent fleet management.

## Operating system support

- **Windows:** Microsoft Store package `9P7BP5VNWKX5`; the observed executable below is scoped to this package. [Store listing](https://apps.microsoft.com/detail/9p7bp5vnwkx5) (First party).
- **macOS:** Available only during Microsoft Support interactions. Microsoft does not offer that Mac client for general peer-to-peer support, and no Mac executable was verified here. [Microsoft documentation](https://learn.microsoft.com/en-us/windows/client-management/client-tools/quick-assist) (First party).

## Endpoint footprint

A [Microsoft Q&A fault report](https://learn.microsoft.com/en-us/answers/questions/4306570/quick-assist) (Third party user-submitted telemetry) records `QuickAssist.exe` under `C:\Program Files\WindowsApps\MicrosoftCorporationII.QuickAssist_2.0.6.0_x64__8wekyb3d8bbwe\`. Microsoft documents the package name `MicrosoftCorporationII.QuickAssist` and its Store distribution [here](https://learn.microsoft.com/en-us/windows/client-management/client-tools/quick-assist) (First party). The generated process hunt requires the `MicrosoftCorporationII.QuickAssist_` image-path prefix because `QuickAssist.exe` alone can refer to older built-in copies or renamed files. The full Store path changes with version and architecture; inspect `Get-AppxPackage` and the installed image before attribution. WebView2 processes are dependencies and cannot identify Quick Assist in isolation.

The Microsoft Support-only macOS client has no verified process name or install path in this review. Its Mac footprint remains a research gap and produces no macOS detection template.

## Network telemetry

Microsoft documents outbound HTTPS/TCP 443 to `remoteassistance.support.services.microsoft.com` for the Remote Assistance Service, with TLS 1.2 and RDP transport. This endpoint is also used by Remote Help, so it is context only and excluded from standalone domain detections. Correlate a connection with the guarded Quick Assist process, session start time, helper identity, and user consent. Microsoft says it logs session start and end times, errors, and feature use, but Quick Assist lacks the enterprise role controls and audit model of Remote Help. [Network and privacy documentation](https://learn.microsoft.com/en-us/windows/client-management/client-tools/quick-assist) (First party).

## Signing certificates

The Store publisher is Microsoft. No leaf certificate subject, serial number, or thumbprint for the observed `QuickAssist.exe` was verified. Store publisher identity is not a substitute for checking the installed binary's Authenticode signer and package signature.

## Company and iconography

Microsoft was founded in 1975 in the United States, as documented in the existing catalog's [company facts](https://news.microsoft.com/facts-about-microsoft/) (First party). The Quick Assist icon and Store branding identify the product experience, not the signer of a local executable. The vendor offers Quick Assist as a Windows client and a Microsoft Support-only Mac client. [Microsoft product documentation](https://learn.microsoft.com/en-us/windows/client-management/client-tools/quick-assist) (First party); [Store icon](https://apps.microsoft.com/detail/9p7bp5vnwkx5) (First party).

## Analyst notes

Presence of a valid Quick Assist process can be normal help-desk activity. Investigate who initiated the contact, the helper account, consent, source of the support code, session timing, launched child processes, downloads, and post-session authentication activity. A process image without the Store package prefix is a weaker lead. The Microsoft October 2026 intrusion report shows legitimate Quick Assist used for social engineering; do not label every session malicious.

## TPRM intake considerations

**Potential risk.** A sharer can grant interactive control to someone impersonating support. Review help-desk identity verification, allowed helpers, user training, domain blocking if the tool is unapproved, endpoint logging, session review, clipboard/file movement, and incident response. Microsoft states Quick Assist has no organizational roles or policies; compare that limitation with enterprise remote-help requirements. The shared service domain means a network block can also disrupt Remote Help.

**Intake evidence to request.** Capture the business owner, approved use cases, support staffing and authentication, consent policy, logging and retention, data residency, subcontractor access, patch owner, escalation path, and offboarding. Request the current Store package and signer observed on managed endpoints.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:45:40Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [From help desk impersonation to AD CS abuse: Investigating ESC1 and ESC8 intrusion paths](https://www.microsoft.com/en-us/security/blog/2026/10/30/help-desk-impersonation-ad-cs-abuse-investigating-esc1-esc8-intrusion-paths/) (2026-10-30 UTC): Microsoft Threat Intelligence describes Teams impersonation, user-approved Quick Assist access, portable runtime staging, and Active Directory Certificate Services abuse. This is abuse of a legitimate tool, not a product CVE.

## Sources

- [Microsoft Quick Assist architecture, endpoints, privacy, and macOS scope](https://learn.microsoft.com/en-us/windows/client-management/client-tools/quick-assist) (First party)
- [Exact Microsoft Store product](https://apps.microsoft.com/detail/9p7bp5vnwkx5) (First party)
- [Observed Store executable and package path](https://learn.microsoft.com/en-us/answers/questions/4306570/quick-assist) (Third party)
- [Microsoft Threat Intelligence investigation](https://www.microsoft.com/en-us/security/blog/2026/10/30/help-desk-impersonation-ad-cs-abuse-investigating-esc1-esc8-intrusion-paths/) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Quick+Assist) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
