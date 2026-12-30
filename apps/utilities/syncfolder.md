---
title: SyncFolder
slug: syncfolder
category: utilities
summary: Windows Store folder backup and synchronization app with scheduled, event-triggered, local, network, cloud, and mobile-device targets.
vendor: Jos Huybrighs
website: https://syncfolder.compuwise.be/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:50:32Z'
supported_os:
- name: Windows
  scope: Microsoft Store item 9NC73MJWHSWW is package 38124JosHuybrighs.SyncFolder; this brief covers the Windows desktop app rather than the Android mobile companion.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9NC73MJWHSWW?market=US&languages=en-US
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: SyncFolder.exe
    role: Current Store app execution alias and single-instance user process described by the vendor; require the package-family path before attribution
    source: https://syncfolder.compuwise.be/en/guide/command-line
    source_party: first-party
  - value: SyncFolder.Win32Task.exe
    role: Historical 1.2.8 Desktop Bridge helper, contextual only because the current 2.1 architecture uses a single process
    source: https://syncfolder.compuwise.be/en/faq
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\38124JosHuybrighs.SyncFolder_
    role: Exact Store package-family prefix in the vendor FAQ's installed helper path; current layout requires local verification
    source: https://syncfolder.compuwise.be/en/faq
    source_party: first-party
  domains: []
  certificates: []
recent_research: []
---

# SyncFolder

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SyncFolder). The live NVD CPE keyword search returned no exact CPE for Jos Huybrighs' Windows Store SyncFolder; similarly named SyncFolders software is excluded.

## Application brief

[SyncFolder](https://syncfolder.compuwise.be/en/faq) is a Windows folder backup and synchronization app delivered through the Microsoft Store. It supports one-way mirroring, two-way sync, blind copy, and cut/paste moves between local drives, USB media, network shares, mounted cloud folders, direct OneDrive access, mobile devices, and FTP/FTPS/SFTP servers. Tasks can run manually, on a schedule, at sign-in, after file changes, or when a configured USB device appears. The ranked [Store item 9NC73MJWHSWW](https://www.microsoft.com/en-us/p/syncfolder/9nc73mjwhsww) is the `38124JosHuybrighs.SyncFolder` Windows package. A separately named **SyncFolders** product is excluded.

## Operating system support

This card covers the native **Windows** Store application. The vendor also discusses an Android Mobile Sync companion, which is a different mobile app and does not make the Windows package a Linux or macOS application. Confirm supported Windows version and Store package architecture on the installed endpoint.

## Endpoint footprint

The [vendor's command-line guide](https://syncfolder.compuwise.be/en/guide/command-line) identifies `SyncFolder.exe` as the Store app execution alias used to start or reset tasks. The [2026 changelog](https://syncfolder.compuwise.be/en/changelog) describes a 2.1.x single-instance process that runs scheduled and event-triggered tasks and also serves the application window. The [vendor FAQ](https://syncfolder.compuwise.be/en/faq) gives a historical 1.2.8 installed helper path, `C:\Program Files\WindowsApps\38124JosHuybrighs.SyncFolder_1.2.8.0_x64__t2c8vhzy5m6xy\SyncFolder.Win32Task\SyncFolder.Win32Task.exe`. Microsoft's [exact Store catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NC73MJWHSWW?market=US&languages=en-US) still identifies the same package family. The generated process hunt uses `SyncFolder.exe` only with that package-family prefix. The old `SyncFolder.Win32Task.exe` is displayed as context but excluded from current detections; the current executable's exact inner path should be confirmed on a managed 2.1 installation. App execution aliases under a user's `WindowsApps` folder are a launch mechanism, not proof of the Store image location.

The FAQ names `SyncFolderUWP.log` and `SyncFolderWin32.log` as historical log files discoverable in the app's Settings page. Their locations vary by package version and user; no generic user-data path is promoted to a presence selector.

## Network telemetry

Network activity depends on configured jobs. The [vendor FAQ](https://syncfolder.compuwise.be/en/faq) lists SMB/network shares, direct OneDrive, FTP/FTPS/SFTP, and mobile sync over Wi-Fi; Google Drive direct access has been disabled while locally mounted Google Drive folders remain usable. No fixed cloud domain is exclusive to this product. A destination can be a customer NAS, tenant-specific cloud service, phone, or arbitrary FTP/SFTP server. Correlate guarded process activity with task settings, transfer times, file modification/deletion events, and destination ownership.

## Signing certificates

The Store item identifies its publisher as **Jos Huybrighs**. The listing and vendor documentation do not provide a current leaf signing certificate, serial, or fingerprint for the installed app. Verify the Store package signature and its `38124JosHuybrighs.SyncFolder` identity on the endpoint before using signer-based presence logic.

## Company and iconography

The [vendor site](https://syncfolder.compuwise.be/) presents SyncFolder under the Compuwise domain and credits Jos Huybrighs in the Microsoft Store package identity. Public evidence reviewed here did not establish a separate incorporated company, founding year, or country of origin; these should remain unasserted until a product-scoped business source is found. The Store listing's folder and synchronization icon helps users locate the app but can be imitated and is not installation evidence.

## Analyst notes

The app can delete files when mirroring or moving, and its synchronization traffic may resemble backup, exfiltration, or destructive file activity. Distinguish an approved task from an unexpected one by checking source and target folders, execution trigger, task owner, changed file count, conflict policy, and whether the destination is corporate managed. A process presence hit does not prove that a task transferred data.

## TPRM intake considerations

**Potential risk.** A misconfigured one-way or two-way task can delete or overwrite valuable files; a task to an external target can copy sensitive data outside managed storage. Background operation, broad file-system permission, removable media, and credentials for FTP/SFTP or cloud connections increase the need for controlled configuration.

**Questions and evidence to request.** Identify allowed source and destination classes, backup versus mirror intent, deletion confirmation, retention/version history, encryption in transit and at rest, credential storage, task scheduling authority, logging, restore tests, network share and mobile-device policies, change management, patch ownership, and offboarding of task definitions and stored credentials.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:46:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No dated security or malware research story from the past six months was verified for this exact SyncFolder Windows Store application. Generic file-sync abuse reports do not establish a product-specific finding.

## Sources

- [Microsoft Store catalog item 9NC73MJWHSWW](https://displaycatalog.mp.microsoft.com/v7.0/products/9NC73MJWHSWW?market=US&languages=en-US) (Third party; exact Windows package identity; reviewed 2026-12-29 UTC)
- [SyncFolder FAQ and historical installed path](https://syncfolder.compuwise.be/en/faq) (First party; product functions and 1.2.8 helper path; reviewed 2026-12-29 UTC)
- [SyncFolder command-line guide](https://syncfolder.compuwise.be/en/guide/command-line) (First party; current app execution alias; reviewed 2026-12-29 UTC)
- [SyncFolder changelog](https://syncfolder.compuwise.be/en/changelog) (First party; 2.1.x single-instance process architecture; reviewed 2026-12-29 UTC)
