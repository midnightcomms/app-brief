---
title: Windows File Recovery
slug: windows-file-recovery
category: utilities
summary: Microsoft command-line tool for recovering deleted files from local storage volumes.
vendor: Microsoft
website: https://support.microsoft.com/en-us/windows/experience/backup-recovery/windows-file-recovery
chart_aliases:
- source_type: windows
  source_id: 9N26S50LN705
  name: Windows File Recovery
  identity_source: https://www.microsoft.com/en-us/p/windows-file-recovery/9n26s50ln705
  corroboration_source: https://www.ilsoftware.it/focus/recuperare-file-cancellati-come-fare-con-microsoft-windows-file-recovery_21425/
  scope_note: Microsoft documents winfr command; third-party installation guide identifies WinFR.exe in
    Microsoft.WindowsFileRecovery_ Store folder and ntfssalv_cli_exe subfolder.
updated: '2026-12-07'
updated_utc: '2026-12-07T04:00:48Z'
supported_os:
- name: Windows
  scope: Microsoft Store command-line app for Windows 10 and Windows 11; observed Store package path is
    historical.
  source: https://support.microsoft.com/en-us/windows/experience/backup-recovery/windows-file-recovery
  source_party: first-party
indicators:
  binaries:
  - value: WinFR.exe
    role: File recovery command-line executable in Microsoft Store package
    source: https://www.ilsoftware.it/focus/recuperare-file-cancellati-come-fare-con-microsoft-windows-file-recovery_21425/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.WindowsFileRecovery_
    role: Version-independent Store package prefix containing ntfssalv_cli_exe and WinFR.exe
    source: https://www.ilsoftware.it/focus/recuperare-file-cancellati-come-fare-con-microsoft-windows-file-recovery_21425/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
windows_process_path_guard: true
---

# Windows File Recovery

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20Windows%20File%20Recovery). No exact NVD CPE was verified for the standalone Microsoft.WindowsFileRecovery Store package; Windows operating-system CVEs are not assigned to this app.

## Application brief

[Microsoft Windows File Recovery](https://support.microsoft.com/en-us/windows/experience/backup-recovery/windows-file-recovery) is a Store-distributed command-line utility for recovering deleted files from local NTFS, FAT, exFAT, and other supported storage. It reads a source volume and writes recovered data to a different destination volume. The ranked identity is [Store item 9N26S50LN705](https://apps.microsoft.com/detail/9n26s50ln705), separate from File History, OneDrive restore, and third-party recovery suites.

## Operating system support

[Microsoft Support](https://support.microsoft.com/en-us/windows/experience/backup-recovery/windows-file-recovery) lists Windows 10 and Windows 11. Windows 10 support status may vary by edition and extended-support enrollment; validate the target estate before deployment.

## Endpoint footprint

Microsoft’s [usage guide](https://support.microsoft.com/en-us/windows/experience/backup-recovery/windows-file-recovery) documents the `winfr source-drive: destination-drive: [/mode] [/switches]` command and creation of a `Recovery_<date and time>` destination folder. A [third-party Store installation guide](https://www.ilsoftware.it/focus/recuperare-file-cancellati-come-fare-con-microsoft-windows-file-recovery_21425/) identifies `WinFR.exe` under `%ProgramFiles%\WindowsApps\Microsoft.WindowsFileRecovery*\ntfssalv_cli_exe`; [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/3757246/device-is-not-linked-to-microsoft-account-microsof) corroborates the `Microsoft.WindowsFileRecovery_` AppX package prefix. Pair process and package path, and verify current version and signature. Destination `Recovery_...` folders are output artifacts, not installation evidence.

## Network telemetry

Microsoft describes recovery from local storage and explicitly excludes cloud storage and network file shares as sources. No stable runtime network destination unique to `WinFR.exe` was verified. Store acquisition and update network traffic are separate from a recovery session.

## Signing certificates

The Microsoft Store publisher is Microsoft, but no current leaf Authenticode subject or fingerprint for `WinFR.exe` was verified. Confirm the installed AppX package publisher and executable signature on the endpoint.

## Company and iconography

[Microsoft’s official history](https://news.microsoft.com/about/) dates its founding to **1975** in the **United States** (First party). The Store listing and Windows Support page show Microsoft’s current product branding and utility icon. Iconography is a visual aid only; the AppX publisher and signed executable determine package provenance.

## Analyst notes

Execution is often interactive and may request elevation to access raw storage. Recovery of deleted material can be legitimate incident response or an unauthorized attempt to retrieve sensitive content. The filename alone does not distinguish intent; inspect command line, user, elevation, source and destination volumes, and case context.

## TPRM intake considerations

**Potential risk.** The tool can read residual deleted content and write recovered documents to removable or other local volumes. This creates data recovery and exfiltration paths even without network traffic.

**Questions and evidence to request.** Define approved operators, elevation policy, permitted source/destination media, audit logging, encryption of recovered output, retention and deletion, incident-response chain of custody, update control, Store publisher validation, and offboarding of recovered copies.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story published in the six months before this review was verified for this standalone Store utility. OS-level recovery and forensic articles are not evidence of a WinFR vulnerability.

## Sources

- [Microsoft Windows File Recovery usage guide](https://support.microsoft.com/en-us/windows/experience/backup-recovery/windows-file-recovery) (First party)
- [Windows File Recovery Store item](https://apps.microsoft.com/detail/9n26s50ln705) (Third party; platform metadata)
- [Store binary and package path report](https://www.ilsoftware.it/focus/recuperare-file-cancellati-come-fare-con-microsoft-windows-file-recovery_21425/) (Third party)
- [Microsoft Q&A package path observation](https://learn.microsoft.com/en-us/answers/questions/3757246/device-is-not-linked-to-microsoft-account-microsof) (Third party; user report hosted by Microsoft)
- [Microsoft founding history](https://news.microsoft.com/about/) (First party)
