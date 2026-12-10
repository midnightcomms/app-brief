---
title: Microsoft Defender Antivirus
slug: microsoft-defender-antivirus
category: endpoint-security
summary: Built-in Windows antimalware engine and optional cloud protection, separate from the Defender app and Defender
  for Endpoint EDR sensor.
vendor: Microsoft
website: https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-windows
updated: '2026-12-10'
updated_utc: '2026-12-10T16:25:37Z'
supported_os:
- name: Windows
  scope: Built into Windows 10/11 and Windows Server 2016 or later; the Mac/Linux Defender for Endpoint agent is a different
    package and card.
  source: https://learn.microsoft.com/en-us/defender-endpoint/deploy-manage-report-microsoft-defender-antivirus
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: MsMpEng.exe
    role: WinDefend antimalware service process; indicates component presence, not active real-time protection or Defender
      for Endpoint onboarding.
    source: https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-windows
    source_party: first-party
  - value: MpDefenderCoreService.exe
    role: Defender Antivirus core service; contextual because its deployment and path can vary by platform release.
    source: https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-windows
    source_party: first-party
    detect: false
  - value: NisSrv.exe
    role: Optional network inspection service process WdNisSvc; context only.
    source: https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-windows
    source_party: first-party
    detect: false
  - value: MpCmdRun.exe
    role: Command-line utility for scans, updates and connectivity validation; an invocation is not proof of running
      protection.
    source: https://learn.microsoft.com/en-us/defender-endpoint/command-line-arguments-microsoft-defender-antivirus
    source_party: first-party
    detect: false
  paths:
  - value: C:\ProgramData\Microsoft\Windows Defender\Platform\*\MsMpEng.exe
    role: Observed versioned platform path for MsMpEng.exe on a 2026 Windows endpoint; version segment rotates with updates.
    source: https://learn.microsoft.com/en-us/answers/questions/5979217/windows-defender-crash-on-scan
    source_party: third-party
  - value: C:\Program Files\Windows Defender\MsMpEng.exe
    role: Microsoft-documented WinDefend image path for Windows Server; verify actual service image path on the host.
    source: https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-on-windows-server
    source_party: first-party
  - value: C:\ProgramData\Microsoft\Windows Defender\Platform\*\MpCmdRun.exe
    role: Versioned command-line utility path documented by Microsoft; context only.
    source: https://learn.microsoft.com/en-us/defender-endpoint/command-line-arguments-microsoft-defender-antivirus
    source_party: first-party
    detect: false
  domains:
  - value: '*.wdcp.microsoft.com'
    role: Microsoft Active Protection Service cloud-delivered protection over TCP 443; only when cloud protection is
      enabled and not unique to a license tier.
    source: https://learn.microsoft.com/en-us/defender-endpoint/configure-network-connections-microsoft-defender-antivirus
    source_party: first-party
  - value: '*.wdcpalt.microsoft.com'
    role: Alternate MAPS cloud-protection destination; correlate with MsMpEng.exe and the host protection mode.
    source: https://learn.microsoft.com/en-us/defender-endpoint/configure-network-connections-microsoft-defender-antivirus
    source_party: first-party
  - value: '*.wd.microsoft.com'
    role: Additional Microsoft-documented MAPS destination; context only because the suffix is shared across services.
    source: https://learn.microsoft.com/en-us/defender-endpoint/configure-network-connections-microsoft-defender-antivirus
    source_party: first-party
    detect: false
  certificates: []
recent_research:
- title: Microsoft Working on Patch for RoguePlanet Zero-Day
  url: https://www.securityweek.com/microsoft-working-on-patch-for-rogueplanet-zero-day/
  published_utc: '2026-06-17'
  scope_note: Third-party report on public CVE-2026-50656 Malware Protection Engine privilege-escalation research and
    Microsoft acknowledgment.
- title: New Microsoft Defender ShieldCrash zero-day grants SYSTEM access
  url: https://www.bleepingcomputer.com/news/security/new-microsoft-defender-shieldcrash-zero-day-grants-system-access/
  published_utc: '2026-09-09'
  scope_note: Third-party report of the researcher’s claimed post-patch bypass; the claim was not independently verified
    in this article.
- title: 'ShieldCrash: Testing the Claimed Microsoft Defender Zero-Day'
  url: https://www.cyderes.com/howler-cell/shieldcrash-microsoft-zero-day
  published_utc: '2026-09-09'
  scope_note: Independent replication did not reproduce the claimed privileged file read in the public proof of concept;
    research remains evolving.
---

# Microsoft Defender Antivirus

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20Defender%20Antivirus). The NVD dictionary has a historical Windows Defender name and a separate Microsoft Malware Protection Engine component CPE, but no exact current Defender Antivirus bundle CPE was established. The two listed CVEs affect the shared engine; they do not form a complete bundle CVE count.

## Application brief

[Microsoft Defender Antivirus](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-windows) is the Windows antimalware component behind the `WinDefend` service. It scans files and processes locally, uses security-intelligence and engine updates, and can optionally consult Microsoft Active Protection Service (MAPS) for cloud-delivered verdicts. Windows Security reports its protection status, while Intune, Configuration Manager, Group Policy, and PowerShell can manage policy. It is included in Windows 10/11 and supported Windows Server releases; the Microsoft 365 Personal/Family **Microsoft Defender app** and the enterprise **Defender for Endpoint EDR sensor** have separate cards. Defender Antivirus can be present in active, passive, or EDR block mode, so installation and running-process evidence alone do not establish the current control state. [Microsoft's compatibility guide](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-compatibility) explains the mode distinctions.

## Endpoint footprint

The [publisher's process inventory](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-windows) identifies `MsMpEng.exe` as the `WinDefend` service image, `MpDefenderCoreService.exe` as the core service, `NisSrv.exe` as the optional network inspection service, and `MpCmdRun.exe` as a command-line utility. Only `MsMpEng.exe` is an active presence detector here. A [2026 endpoint crash report](https://learn.microsoft.com/en-us/answers/questions/5979217/windows-defender-crash-on-scan) observes it under `C:\ProgramData\Microsoft\Windows Defender\Platform\4.18.26070.9-0\MsMpEng.exe`; the generated path rule allows one rotating platform-version segment. [Microsoft's Windows Server guide](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-on-windows-server) also documents `C:\Program Files\Windows Defender\MsMpEng.exe`. The scanner service can run in passive mode when another antivirus owns real-time protection. Confirm `WinDefend` service health, `AMRunningMode`, antimalware platform version, and tenant onboarding separately; `MsMpEng.exe` does not prove an MDE subscription.

## Operating system support

**Windows 10 and 11, Windows Server 2016 and later:** built-in antivirus component. Microsoft Defender for Endpoint on macOS and Linux uses separate `wdavdaemon` packaging, so this Windows component card does not assert Mac or Linux installation.

## Network telemetry

[Microsoft's Defender Antivirus connectivity guide](https://learn.microsoft.com/en-us/defender-endpoint/configure-network-connections-microsoft-defender-antivirus) lists `*.wdcp.microsoft.com` and `*.wdcpalt.microsoft.com` for MAPS cloud-delivered protection over TCP 443, plus `*.wd.microsoft.com`. The last suffix is context only because it spans Microsoft services. Security-intelligence updates also use Windows Update endpoints that are shared with the OS and are omitted from product presence detectors. A MAPS request is feature- and policy-dependent; correlate network events to the path-guarded `MsMpEng.exe`, cloud-protection configuration, and local protection mode. Absence of those destinations does not mean Defender Antivirus is absent.

## Signing certificates

A [third-party inspection of `MsMpEng.exe` version 4.18.25030.2](https://www.freefixer.com/library/file/MsMpEng.exe-321263/) reports signer **Microsoft Windows Publisher** and a Microsoft Windows Production PCA issuer. This is a point-in-time signer-name observation, not a current certificate fingerprint or serial. The generated signer hunt requires the guarded `MsMpEng.exe` path plus the observed signer, and investigators should verify the installed file signature and trust chain before a policy decision.

## Company and iconography

[Microsoft's company facts](https://news.microsoft.com/facts-about-microsoft/) date its founding to **1975** in the **United States**. The Windows Security interface uses Microsoft shield iconography for antivirus status; the presence card refers to the engine component and does not treat the shield UI or Microsoft 365 Defender brand as a distinct scanner binary. Confirm the edition, management channel, cloud tenant, and applicable Microsoft licensing terms in intake rather than inferring them from the ubiquitous Windows process.

## Analyst notes

`MsMpEng.exe` is common on supported Windows and therefore a high-volume inventory signal. A copied or renamed executable can produce a name-only hit; use its signed image path, hash, service configuration, engine version, and protection mode. The recent RoguePlanet and ShieldBreak CVEs affect the Malware Protection Engine component; compare the installed engine version with each Microsoft advisory. The later ShieldCrash claim lacks a separate assigned CVE in the cited research and is not counted in the CVE table.

## TPRM intake considerations

**Product and authority.** Determine whether Defender Antivirus is the active primary antivirus, passive alongside another product, or operating with Defender for Endpoint EDR block mode. Record the tenant, Intune or Configuration Manager administrator roles, local tamper-protection policy, exclusions, and change approval. **Data flows.** MAPS and sample submission can transfer file metadata and potentially submitted files to Microsoft; document consent, policy, region, retention, and any regulated-data exclusions. **Control evidence.** Collect the configured protection mode, last engine/security-intelligence update, cloud protection setting, alert routing, incident notification, support terms, and offboarding plan. An OS-included component still needs ownership and configuration review.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 2.** The publisher's linked advisories assign these CVE IDs in the 2026-06-10 through 2026-12-10 UTC publication window; checked 2026-12-10T16:25:37Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-69414](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-69414) | 2026-08-14 | Malware Protection Engine path handling flaw could allow local privilege escalation, reported as ShieldBreak. [Vendor confirmation](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-69414) | 7.8 (v3.1, HIGH) |
| [CVE-2026-50656](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-50656) | 2026-06-16 | Malware Protection Engine link-resolution flaw could allow a local user to elevate privileges during Defender remediation. [Vendor confirmation](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-50656) | 7.8 (v3.1, HIGH) |

## Threat intelligence and security research

- [Microsoft Working on Patch for RoguePlanet Zero-Day](https://www.securityweek.com/microsoft-working-on-patch-for-rogueplanet-zero-day/) — 2026-06-17; SecurityWeek reports Microsoft's acknowledgment of CVE-2026-50656 and the public privilege-escalation proof of concept.
- [New Microsoft Defender ShieldCrash zero-day grants SYSTEM access](https://www.bleepingcomputer.com/news/security/new-microsoft-defender-shieldcrash-zero-day-grants-system-access/) — 2026-09-09; BleepingComputer reports the researcher's post-patch bypass claim, which should not be treated as independently confirmed exploitation.
- [ShieldCrash: Testing the Claimed Microsoft Defender Zero-Day](https://www.cyderes.com/howler-cell/shieldcrash-microsoft-zero-day) — 2026-09-09; Cyderes tested the public proof of concept and did not reproduce its claimed privileged read.

## Sources

- [Microsoft Defender Antivirus overview](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-windows) (First party; component and process inventory)
- [Microsoft compatibility guide](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-compatibility) (First party; active/passive modes)
- [Microsoft Windows Server configuration](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-on-windows-server) (First party; service path)
- [Microsoft command-line utility documentation](https://learn.microsoft.com/en-us/defender-endpoint/command-line-arguments-microsoft-defender-antivirus) (First party; versioned platform directory)
- [Microsoft Defender Antivirus connectivity](https://learn.microsoft.com/en-us/defender-endpoint/configure-network-connections-microsoft-defender-antivirus) (First party; MAPS destinations)
- [2026 MsMpEng.exe endpoint observation](https://learn.microsoft.com/en-us/answers/questions/5979217/windows-defender-crash-on-scan) (Third party; versioned executable path)
- [Observed MsMpEng.exe signer](https://www.freefixer.com/library/file/MsMpEng.exe-321263/) (Third party; historical signer name)
- [Microsoft Windows Antivirus release notes](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint-releases) (First party; engine updates and CVE-2026-50656 fix)
- [Microsoft CVE-2026-50656 advisory](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-50656) (First party; engine vulnerability)
- [Microsoft CVE-2026-69414 advisory](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-69414) (First party; engine vulnerability)
