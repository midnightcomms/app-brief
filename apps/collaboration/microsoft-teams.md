---
title: Microsoft Teams
slug: microsoft-teams
category: collaboration
summary: Work chat, meetings, calling, and file collaboration within Microsoft 365.
vendor: Microsoft
website: https://www.microsoft.com/microsoft-teams/
updated: '2026-12-25'
updated_utc: '2026-12-25T16:40:36Z'
supported_os:
- name: Windows
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/microsoftteams/teams-client-system-requirements
- name: macOS
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/microsoftteams/teams-client-system-requirements
- name: Linux
  scope: Web or PWA only; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/microsoftteams/teams-client-system-requirements
- name: Android
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/microsoftteams/teams-client-system-requirements
- name: iOS
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/microsoftteams/teams-client-system-requirements
indicators:
  binaries:
  - value: ms-teams.exe
    role: Windows application process
    source: https://learn.microsoft.com/en-us/troubleshoot/microsoftteams/teams-administration/include-exclude-teams-from-antivirus-dlp
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: MSTeams
      role: New Microsoft Teams macOS executable observed in a version 26004 crash report
      source: https://learn.microsoft.com/en-us/answers/questions/5764251/teams-app-not-working-on-my-mac-studio
      source_party: third-party
    paths:
    - value: /Applications/Microsoft Teams.app/Contents/MacOS/MSTeams
      role: New Teams macOS executable for bundle ID com.microsoft.teams2; legacy Teams differs
      source: https://learn.microsoft.com/en-us/answers/questions/5764251/teams-app-not-working-on-my-mac-studio
      source_party: third-party
recent_research:
- title: 'Impersonating IT support: how threat actors turn a remote session into enterprise-wide access'
  url: https://www.microsoft.com/en-us/security/blog/2026/09/02/impersonating-it-support-threat-actors-turn-remote-session-into-enterprise-wide-access/
  published_utc: '2026-09-02'
  scope_note: Microsoft reports attackers using external Teams chats and calls to pose as IT support and obtain remote control;
    this is social engineering through Teams, not a Teams exploit.
---

# Microsoft Teams

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:microsoft:teams:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Teams). The reviewed NVD application family identifies Microsoft Teams; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[Microsoft Teams](https://www.microsoft.com/microsoft-teams/) is work chat, meetings, calling, and file collaboration within Microsoft 365. The new Windows client is MSIX-packaged and uses Edge WebView2; classic Teams used a different executable and installation path. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `ms-teams.exe` on Windows. [Review the source](https://learn.microsoft.com/en-us/troubleshoot/microsoftteams/teams-administration/include-exclude-teams-from-antivirus-dlp) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, a [Microsoft Q&A crash report](https://learn.microsoft.com/en-us/answers/questions/5764251/teams-app-not-working-on-my-mac-studio) identifies the new Teams process `MSTeams` at `/Applications/Microsoft Teams.app/Contents/MacOS/MSTeams` with bundle ID `com.microsoft.teams2` and version `26004.403.4267.4118`. This is user-submitted endpoint evidence; legacy Teams uses a different image. Verify the bundle ID and installed version alongside the path.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Microsoft** brand. The [official product site](https://www.microsoft.com/microsoft-teams/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Meeting content, chat history, file sharing, and external federation can expose sensitive discussions if access is overbroad. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Chats, meeting recordings, transcripts, files, contacts, and presence data. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 12.** CVEs published from 2026-06-25 through 2026-12-25 UTC and associated with the mapped CPE family; checked 2026-12-25T16:29:28Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-122783](https://nvd.nist.gov/vuln/detail/CVE-2026-122783) | 2026-12-08 | Incorrect authorization in Microsoft Teams for Android allows an authorized attacker to elevate privileges over a network. | 8.0 (v3.1, HIGH) |
| [CVE-2026-69901](https://nvd.nist.gov/vuln/detail/CVE-2026-69901) | 2026-11-10 | Origin validation error in Microsoft Teams for Android allows an unauthorized attacker to perform spoofing over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-122979](https://nvd.nist.gov/vuln/detail/CVE-2026-122979) | 2026-11-10 | Improper control of generation of code ('code injection') in Microsoft Teams for Android allows an unauthorized attacker to perform spoofing over a network. | 8.1 (v3.1, HIGH) |
| [CVE-2026-116926](https://nvd.nist.gov/vuln/detail/CVE-2026-116926) | 2026-11-10 | Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Teams allows an unauthorized attacker to perform spoofing over a network. | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-69559](https://nvd.nist.gov/vuln/detail/CVE-2026-69559) | 2026-09-08 | Origin validation error in Microsoft Teams for Android allows an authorized attacker to disclose information over a network. | 6.3 (v3.1, MEDIUM) |
| [CVE-2026-65812](https://nvd.nist.gov/vuln/detail/CVE-2026-65812) | 2026-09-08 | Insertion of sensitive information into sent data in Microsoft Teams for Android allows an authorized attacker to disclose information over a network. | 6.8 (v3.1, MEDIUM) |
| [CVE-2026-65769](https://nvd.nist.gov/vuln/detail/CVE-2026-65769) | 2026-08-11 | Exposure of sensitive information to an unauthorized actor in Microsoft Teams Mobile allows an unauthorized attacker to disclose information over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-65768](https://nvd.nist.gov/vuln/detail/CVE-2026-65768) | 2026-08-11 | Improper limitation of a pathname to a restricted directory ('path traversal') in Microsoft Teams for Android allows an unauthorized attacker to execute code over a network. | 9.8 (v3.1, CRITICAL) |
| [CVE-2026-65767](https://nvd.nist.gov/vuln/detail/CVE-2026-65767) | 2026-08-11 | Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Teams for Android allows an authorized attacker to perform spoofing over a network. | 7.6 (v3.1, HIGH) |
| [CVE-2026-65667](https://nvd.nist.gov/vuln/detail/CVE-2026-65667) | 2026-08-07 | Missing authorization in Microsoft Teams allows an unauthorized attacker to elevate privileges over a network. | 10.0 (v3.1, CRITICAL) |
| [CVE-2026-62918](https://nvd.nist.gov/vuln/detail/CVE-2026-62918) | 2026-08-07 | Improper verification of cryptographic signature in Microsoft Teams allows an unauthorized attacker to perform spoofing over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-62896](https://nvd.nist.gov/vuln/detail/CVE-2026-62896) | 2026-08-07 | Improper authentication in Microsoft Teams allows an authorized attacker to elevate privileges over a network. | 9.6 (v3.1, CRITICAL) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [Impersonating IT support: how threat actors turn a remote session into enterprise-wide access](https://www.microsoft.com/en-us/security/blog/2026/09/02/impersonating-it-support-threat-actors-turn-remote-session-into-enterprise-wide-access/) — 2026-09-02 UTC. Microsoft reports attackers using external Teams chats and calls to pose as IT support and obtain remote control; this is social engineering through Teams, not a Teams exploit.
