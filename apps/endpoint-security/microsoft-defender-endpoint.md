---
title: Microsoft Defender for Endpoint
slug: microsoft-defender-endpoint
category: endpoint-security
summary: Endpoint detection and response platform for telemetry, investigation, and automated response.
vendor: Microsoft
website: https://www.microsoft.com/security/business/endpoint-security/microsoft-defender-endpoint
updated: '2026-12-25'
updated_utc: '2026-12-25T16:40:36Z'
supported_os:
- name: Windows
  scope: Endpoint sensor; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/defender-endpoint/minimum-requirements
- name: macOS
  scope: Endpoint agent; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/defender-endpoint/minimum-requirements
- name: Linux
  scope: Endpoint agent; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/defender-endpoint/minimum-requirements
- name: Android
  scope: Mobile protection; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/defender-endpoint/minimum-requirements
- name: iOS
  scope: Mobile protection; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/defender-endpoint/minimum-requirements
indicators:
  binaries:
  - value: MsSense.exe
    role: Windows application process
    source: https://learn.microsoft.com/en-us/defender-endpoint/streamlined-device-connectivity-urls-gov?tabs=Windows
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: wdavdaemon_enterprise
      role: macOS Defender for Endpoint EDR engine
      source: https://learn.microsoft.com/en-us/defender-endpoint/streamlined-device-connectivity-urls-commercial
      source_party: first-party
    - value: wdavdaemon_unprivileged
      role: macOS Defender antivirus engine
      source: https://learn.microsoft.com/en-us/defender-endpoint/streamlined-device-connectivity-urls-commercial
      source_party: first-party
    - value: telemetryd_v1
      role: macOS Defender for Endpoint EDR telemetry daemon
      source: https://learn.microsoft.com/en-us/defender-endpoint/streamlined-device-connectivity-urls-commercial
      source_party: first-party
    - value: Netext
      role: macOS Defender network system extension; context only because its image resides in a versioned system-extension
        directory
      source: https://learn.microsoft.com/en-us/defender-endpoint/streamlined-device-connectivity-urls-commercial
      source_party: first-party
      detect: false
    - value: Epsext
      role: macOS Defender endpoint-security system extension; context only because its image resides in a versioned
        system-extension directory
      source: https://learn.microsoft.com/en-us/defender-endpoint/streamlined-device-connectivity-urls-commercial
      source_party: first-party
      detect: false
    - value: mdatp
      role: macOS management CLI, not proof that the daemon is running; context only
      source: https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-macos-configure
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Application Support/Microsoft/Defender/
      role: Microsoft-documented directory for the three detected macOS Defender daemons
      source: https://learn.microsoft.com/en-us/defender-endpoint/streamlined-device-connectivity-urls-commercial
      source_party: first-party
    - value: /usr/local/bin/mdatp
      role: macOS management CLI path; context only, not a daemon image
      source: https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-macos-configure
      source_party: first-party
      detect: false
    - value: /Applications/Microsoft Defender.app/
      role: User-facing app bundle; context only, separate from daemon image directory
      source: https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-macos-configure
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: wdavdaemon
      role: Core Linux Defender for Endpoint daemon used for antimalware and EDR; verify service health and tenant
        onboarding
      source: https://learn.microsoft.com/en-us/defender-endpoint/linux-support-install
      source_party: first-party
    - value: wdavdaemonclient
      role: Management CLI target of the mdatp symlink; an invocation alone does not prove active protection
      source: https://learn.microsoft.com/en-us/defender-endpoint/linux-support-install
      source_party: first-party
      detect: false
    paths:
    - value: /opt/microsoft/mdatp/sbin/wdavdaemon
      role: Exact Linux daemon executable path in Microsoft's mdatp.service troubleshooting example
      source: https://learn.microsoft.com/en-us/defender-endpoint/linux-support-install
      source_party: first-party
    - value: /opt/microsoft/mdatp/sbin/wdavdaemonclient
      role: Linux CLI executable path; context only
      source: https://learn.microsoft.com/en-us/defender-endpoint/linux-support-install
      source_party: first-party
      detect: false
recent_research: []
---

# Microsoft Defender for Endpoint

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:microsoft:defender_for_endpoint:*:*:*:*:*:*:*:*`, `cpe:2.3:a:microsoft:defender_for_endpoint_edr_sensor:*:*:*:*:*:*:*:*`, `cpe:2.3:a:microsoft:windows_defender_for_endpoint:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Defender+for+Endpoint). The reviewed NVD application family identifies Microsoft Defender for Endpoint; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[Microsoft Defender for Endpoint](https://www.microsoft.com/security/business/endpoint-security/microsoft-defender-endpoint) is endpoint detection and response platform for telemetry, investigation, and automated response. The Windows sensor collects process, file, network, and security events for Defender XDR analysis. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `MsSense.exe` on Windows. [Review the source](https://learn.microsoft.com/en-us/defender-endpoint/streamlined-device-connectivity-urls-gov?tabs=Windows) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

Microsoft's [macOS client process table](https://learn.microsoft.com/en-us/defender-endpoint/streamlined-device-connectivity-urls-commercial) names `wdavdaemon_enterprise` (EDR), `wdavdaemon_unprivileged` (antivirus), and `telemetryd_v1` (EDR telemetry) under `/Library/Application Support/Microsoft/Defender/`. It separately lists `Netext` and `Epsext` in versioned macOS system-extension directories; their wildcard paths are not promoted to exact indicators here. The [`mdatp` CLI](https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-macos-configure) at `/usr/local/bin/mdatp` and the `/Applications/Microsoft Defender.app/` bundle are context only: a CLI execution is not proof that the EDR daemons are running.

On Linux, Microsoft's [service troubleshooting guide](https://learn.microsoft.com/en-us/defender-endpoint/linux-support-install) shows `mdatp.service` running `/opt/microsoft/mdatp/sbin/wdavdaemon` and separately names `/opt/microsoft/mdatp/sbin/wdavdaemonclient` as the target of the `mdatp` CLI symlink. The generated Linux presence search uses the exact daemon process and path. A CLI invocation or package directory alone is insufficient; verify service state, antivirus mode, current signatures, and Defender tenant onboarding.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

The reviewed macOS sources do not establish a certificate serial or fingerprint for the three daemon processes. Check the installed app and daemon signatures separately.

## Company and iconography

The product is published under the **Microsoft** brand. The [official product site](https://www.microsoft.com/security/business/endpoint-security/microsoft-defender-endpoint) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** The service handles sensitive endpoint telemetry and can execute authorized response actions. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Endpoint events, file metadata, user identities, alerts, and investigation artifacts. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 6.** CVEs published from 2026-06-25 through 2026-12-25 UTC and associated with the mapped CPE family; checked 2026-12-25T16:29:28Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-127994](https://nvd.nist.gov/vuln/detail/CVE-2026-127994) | 2026-12-08 | Incorrect default permissions in Windows Event Logging Service allows an authorized attacker to perform tampering locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-105726](https://nvd.nist.gov/vuln/detail/CVE-2026-105726) | 2026-10-13 | Out-of-bounds read in Microsoft Defender allows an authorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-54123](https://nvd.nist.gov/vuln/detail/CVE-2026-54123) | 2026-08-11 | Exposure of sensitive information to an unauthorized actor in Microsoft Defender for Endpoint allows an authorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-56178](https://nvd.nist.gov/vuln/detail/CVE-2026-56178) | 2026-07-14 | Time-of-check time-of-use (toctou) race condition in Microsoft Defender for Endpoint allows an authorized attacker to elevate privileges locally. | 7.0 (v3.1, HIGH) |
| [CVE-2026-50658](https://nvd.nist.gov/vuln/detail/CVE-2026-50658) | 2026-07-14 | Time-of-check time-of-use (toctou) race condition in Microsoft Defender allows an authorized attacker to elevate privileges locally. | 7.0 (v3.1, HIGH) |
| [CVE-2026-50657](https://nvd.nist.gov/vuln/detail/CVE-2026-50657) | 2026-07-14 | Exposure of private personal information to an unauthorized actor in Microsoft Defender allows an authorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
