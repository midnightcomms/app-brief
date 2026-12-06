---
title: TeamViewer
slug: teamviewer
category: rmm
summary: Remote access and endpoint management platform with a persistent Windows
  service.
vendor: TeamViewer
website: https://www.teamviewer.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:14:28Z'
supported_os:
- name: Windows
  scope: TeamViewer Remote and Tensor on supported Windows client and Server releases;
    versions and features vary by OS.
  source: https://www.teamviewer.com/en-us/global/support/knowledge-base/teamviewer-remote/download-and-installation/supported-operating-systems-for-teamviewer-remote/
- name: macOS
  scope: TeamViewer Remote and Tensor on supported macOS releases; current matrix
    includes macOS 14, 15, 26, and 27.
  source: https://www.teamviewer.com/en-us/global/support/knowledge-base/teamviewer-remote/download-and-installation/supported-operating-systems-for-teamviewer-remote/
- name: Linux
  scope: TeamViewer Classic on listed distributions; Wayland support has limitations.
  source: https://www.teamviewer.com/en-us/global/support/knowledge-base/teamviewer-remote/download-and-installation/supported-operating-systems-for-teamviewer-remote/
- name: Android
  scope: Remote Control, QuickSupport, and Host apps on Android 8 or later; control
    capability depends on device.
  source: https://www.teamviewer.com/en-us/global/support/knowledge-base/teamviewer-remote/download-and-installation/supported-operating-systems-for-teamviewer-remote/
- name: iOS / iPadOS
  scope: Remote Control and QuickSupport apps on iOS or iPadOS 17 or later.
  source: https://www.teamviewer.com/en-us/global/support/knowledge-base/teamviewer-remote/download-and-installation/supported-operating-systems-for-teamviewer-remote/
- name: ChromeOS
  scope: Remote Control, QuickSupport, and Host apps; QuickSupport and Host provide
    screen sharing rather than full remote control.
  source: https://www.teamviewer.com/en-us/global/support/knowledge-base/teamviewer-remote/download-and-installation/supported-operating-systems-for-teamviewer-remote/
indicators:
  binaries:
  - value: TeamViewer.exe
    role: Windows client
    source: https://dl.teamviewer.com/docs/en/TeamViewer_Tensor_SetupGuide_ScriptSolution.pdf
  - value: TeamViewer_Service.exe
    role: Windows service
    source: https://static.teamviewer.com/resources/2022/05/Remote-Management-User-Guide_v11-01-2205.pdf
  - value: TeamViewer_Desktop.exe
    role: Optional desktop component in managed deployments
    detect: false
    source: https://dl.teamviewer.com/docs/en/TeamViewer_Tensor_SetupGuide_ScriptSolution.pdf
  paths:
  - value: C:\Program Files (x86)\TeamViewer\
    role: Documented Windows service installation directory
    source: https://static.teamviewer.com/resources/2022/05/Remote-Management-User-Guide_v11-01-2205.pdf
  domains:
  - value: '*.teamviewer.com'
    role: TeamViewer network infrastructure; broad vendor domain
    source: https://www.teamviewer.com/en-us/global/support/knowledge-base/teamviewer-remote/troubleshooting/ports-used-by-teamviewer/
  certificates:
  - subject: CN=TeamViewer Germany GmbH,O=TeamViewer Germany GmbH,L=Göppingen,ST=Baden-Württemberg,C=DE
    issuer: CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,O=DigiCert\,
      Inc.,C=US
    serial: 62EE3FD7CDC52097C1DA6AFA87C745E
    sha256: 3A0A9BD3CBF08E350DACBFCB54C53F00113D929DAD01AF4C9D5BFE37ACF9F352
    valid_to: '2026-05-06'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - subject: CN=TeamViewer Germany GmbH,O=TeamViewer Germany GmbH,L=Göppingen,ST=Baden-Württemberg,C=DE
    issuer: CN=DigiCert Assured ID Code Signing CA-1,OU=www.digicert.com,O=DigiCert
      Inc,C=US
    serial: B446546C36525BF5F084F6BBBBA7097
    sha256: 61C15147A45994BF2AEDD5FA9818DB317CB470E6A9BBFCDE3CDA239BA8364A19
    valid_to: '2020-12-23'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
platform_indicators:
  macOS:
    processes:
    - value: TeamViewer
      role: Full-client GUI process shown in TeamViewer's macOS Activity Monitor guide;
        distinguish the full client from Host and QuickSupport editions
      source: https://static.teamviewer.com/resources/2022/05/Remote-Management-User-Guide_v11-01-2205.pdf
      source_party: first-party
    - value: TeamViewer_Service
      role: Full-client background service shown in the vendor's macOS guide and
        independently observed in a 2026 user report
      source: https://static.teamviewer.com/resources/2022/05/Remote-Management-User-Guide_v11-01-2205.pdf
      source_party: first-party
    - value: TeamViewer_Desktop
      role: Additional full-client desktop component in the vendor's 2022 Activity
        Monitor example; installation and version scope vary
      source: https://static.teamviewer.com/resources/2022/05/Remote-Management-User-Guide_v11-01-2205.pdf
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/TeamViewer.app/Contents/MacOS/TeamViewer
      role: Full-client GUI executable observed in a historical macOS crash report;
        context only because package placement and edition can differ
      source: https://community.teamviewer.com/English/discussion/comment/31830
      source_party: third-party
      detect: false
    - value: /Applications/TeamViewer.app/Contents/MacOS/TeamViewer_Service
      role: Full-client service executable observed in historical process and crash
        output; context only pending current package verification
      source: https://community.teamviewer.com/English/discussion/31917/teamviewer-13-1-wont-start-on-my-mac/
      source_party: third-party
      detect: false
    - value: /Applications/TeamViewer.app/Contents/Helpers/TeamViewer_Desktop
      role: Full-client desktop helper observed in historical macOS process output;
        context only pending current package verification
      source: https://community.teamviewer.com/German/discussion/70357/keine-verbindung-obwohl-teamviewer-dienste-laufen/p1
      source_party: third-party
      detect: false
recent_research:
- title: TeamViewer security advisory (AV26-977)
  url: https://www.cyber.gc.ca/en/alerts-advisories/teamviewer-security-advisory-av26-977
  published_utc: '2026-09-29'
  scope_note: The Canadian Cyber Centre lists affected TeamViewer Full Client and
    Host versions on Windows, macOS, and Linux and directs administrators to vendor
    fixes.
---

# TeamViewer

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:teamviewer:teamviewer:*:*:*:*:*:*:*:*`, `cpe:2.3:a:teamviewer:remote:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=TeamViewer). TeamViewer and TeamViewer Remote reflect the classic and current remote-access clients.

## Application brief

TeamViewer provides attended and unattended remote access, support, and managed endpoint functions. A Windows service can remain active outside an interactive session, while the client and desktop components support user-facing interaction. The access scope depends on account assignment, device enrollment, session permissions, and whether unattended access is enabled. Investigate session and account logs alongside process presence; an installed service alone does not prove a remote session.

## Endpoint footprint

The [official setup guide](https://dl.teamviewer.com/docs/en/TeamViewer_Tensor_SetupGuide_ScriptSolution.pdf) names `TeamViewer.exe`, `TeamViewer_Service.exe`, and optional `TeamViewer_Desktop.exe`. A [remote management guide](https://static.teamviewer.com/resources/2022/05/Remote-Management-User-Guide_v11-01-2205.pdf) shows the Windows service under `C:\Program Files (x86)\TeamViewer\`. The desktop component is listed as context because it is not present in every deployment. Paths vary by architecture and installation type.

For macOS, the same [first-party remote management guide](https://static.teamviewer.com/resources/2022/05/Remote-Management-User-Guide_v11-01-2205.pdf) shows `TeamViewer`, `TeamViewer_Service`, and `TeamViewer_Desktop` in Activity Monitor. A [2026 user report](https://community.teamviewer.com/English/discussion/109259/teamviewer-cant-open-on-osx) independently describes the GUI and service on a current full-client build. Historical [crash output](https://community.teamviewer.com/English/discussion/comment/31830) and [process output](https://community.teamviewer.com/German/discussion/70357/keine-verbindung-obwohl-teamviewer-dienste-laufen/p1) provide the listed bundle-relative executable paths. Those paths are context only; verify edition and current package location before using them as exact detections.

## Network telemetry

TeamViewer's [port guidance](https://www.teamviewer.com/en-us/global/support/knowledge-base/teamviewer-remote/troubleshooting/ports-used-by-teamviewer/) lists `master*.teamviewer.com` and `router*.teamviewer.com`, with TCP/UDP 5938 preferred and 443 available as a fallback. The generated query uses a broad `*.teamviewer.com` match scoped to the documented process names. Correlate the destination and port with a known tenant and session record; general vendor web traffic is not proof of remote control.

## Signing certificates

[LOLRMM's third-party signing observations](https://lolrmm.io/api/rmm_tools.json) include DER-encoded certificates associated with TeamViewer. Their subjects, issuers, serials, SHA-256 fingerprints, and expiration dates are shown below. These are sampled file observations, not a permanent allowlist; compare the certificate on the observed binary and its tenant context.

## Company and iconography

The publisher is TeamViewer. Its [legal imprint](https://www.teamviewer.com/en/legal/imprint/) lists Göppingen, Germany, as its headquarters. The [official site](https://www.teamviewer.com/) carries the current wordmark and product iconography. This catalog links to it without republishing a potentially outdated logo.

## Analyst notes

Confirm the deployment owner and management tenant. Examine service install time and session records before treating a presence or network hit as suspicious.

## TPRM intake considerations

**Potential risk.** Unattended access or a support session can expose an endpoint's screen, files, and interactive controls to a remote operator. The scale of impact depends on device assignment, technician roles, and how session approval is configured. Treat this as a scenario to evaluate, not evidence of misuse.

**Questions and evidence to request.**

- Specify full client, Host, Tensor, and remote-management modules; enrolled devices; unattended-access scope; external support parties; and whether end-user consent is required for each session type.
- Verify SSO/MFA, technician roles, device assignment, session allowlists, conditional access, and emergency access. Request configuration screenshots, session-log samples, recording policy, and SIEM export evidence.
- Identify screen, file-transfer, clipboard, chat, diagnostic, and session metadata processing. Review region, retention, DPA, subprocessors, and deletion terms using [TeamViewer's privacy resources](https://www.teamviewer.com/en-us/resources/trust-center/world-class-privacy/).
- Request current audit reports and scope, penetration test summary, incident notification process, service availability commitments, and support escalation terms for the specific product purchased.
- Define offboarding: revoke operator accounts, remove device assignments and unattended credentials, uninstall services, export required logs, and confirm deletion of stored tenant data.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [TeamViewer security advisory (AV26-977)](https://www.cyber.gc.ca/en/alerts-advisories/teamviewer-security-advisory-av26-977) — 2026-09-29 UTC. The Canadian Cyber Centre lists affected TeamViewer Full Client and Host versions on Windows, macOS, and Linux and directs administrators to vendor fixes.
