---
title: KDE Connect
slug: kde-connect
category: file-transfer
summary: KDE's local-network bridge for file transfer, clipboard sharing, notifications, and device control.
vendor: KDE e.V.
website: https://kdeconnect.kde.org/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:56:10Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store desktop item 9N93MRMSXBF0; a Store user's report identifies its package family and running processes.
  source: https://kdeconnect.kde.org/download.html
  source_party: first-party
- name: Linux
  scope: KDE supplies Linux desktop builds; no Linux executable path was reviewed for active detection in this card.
  source: https://kdeconnect.kde.org/download.html
  source_party: first-party
- name: macOS
  scope: KDE supplies a separate stable macOS download; no Mac bundle executable was reviewed for active detection.
  source: https://kdeconnect.kde.org/download.html
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: kdeconnectd.exe
    role: Windows background daemon reported running by a Microsoft Store user.
    source: https://www.mail-archive.com/kde-bugs-dist@kde.org/msg1130991.html
    source_party: third-party
  - value: kdeconnect-app.exe
    role: Windows main app process reported running by the same Microsoft Store user.
    source: https://www.mail-archive.com/kde-bugs-dist@kde.org/msg1130991.html
    source_party: third-party
  - value: kdeconnect-indicator.exe
    role: Windows tray indicator reported running by the same Microsoft Store user.
    source: https://www.mail-archive.com/kde-bugs-dist@kde.org/msg1130991.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\KDEe.V.KDEConnect_
    role: Default WindowsApps junction prefix for the versioned Store family reported by a Store user; require a KDE Connect process name as well.
    source: https://www.mail-archive.com/kde-bugs-dist@kde.org/msg1130991.html
    source_party: third-party
  - value: D:\WindowsApps\KDEe.V.KDEConnect_
    role: Non-system drive Store package prefix reported by the same user; other drive letters remain a detection gap.
    source: https://www.mail-archive.com/kde-bugs-dist@kde.org/msg1130991.html
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes: []
    paths: []
  macOS:
    processes: []
    paths: []
recent_research:
- title: 'KDE Connect: Malformed packets can flood D-Bus and freeze the desktop'
  url: https://kde.org/info/security/advisory-20261030-2.txt
  published_utc: '2026-10-30'
  scope_note: Publisher advisory for desktop KDE Connect before 26.08.3; Windows Store build version and platform applicability must be confirmed locally.
chart_aliases:
- source_type: windows
  source_id: 9N93MRMSXBF0
  name: KDE Connect
  identity_source: https://www.microsoft.com/en-us/p/kde-connect/9n93mrmsxbf0
  corroboration_source: https://kdeconnect.kde.org/download.html
  scope_note: KDE first-party download page links the exact Microsoft Store product. The Microsoft catalog family KDEe.V.KDEConnect_7vt06qxq7ptv8 matches a KDE bug reporter's Store installation root and the reporter identifies kdeconnectd.exe, kdeconnect-app.exe, and kdeconnect-indicator.exe as running processes. The detection uses that package-family root plus process names; check actual drive, version, package receipt, and signature on each endpoint.
---

# KDE Connect

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:kde:kdeconnect:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=kdeconnect). NVD lists KDEConnect desktop-family versions under this name. The exact Store AppX package version and platform applicability require local validation; Android and protocol-only findings must be separately scoped.

## Application brief

[KDE Connect](https://kdeconnect.kde.org/) pairs devices over a local network to share files and URLs, synchronize clipboard content and notifications, control media and presentations, and use remote-input features. The [KDE download page](https://kdeconnect.kde.org/download.html) links the Windows Microsoft Store item, an offline installer, Linux desktop distributions, and a separate macOS build. The [current Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9N93MRMSXBF0?market=US&languages=en-US) identifies package family `KDEe.V.KDEConnect_7vt06qxq7ptv8` and publisher KDE e.V. File transfer, clipboard sync, and remote input are distinct capabilities that can cross managed-device boundaries.

## Operating system support

**Windows, Linux, and macOS** desktop editions are offered by KDE. This chart identity and generated endpoint detection are scoped to the **Windows Store** edition. No Linux process/path or macOS bundle image was verified for this card; use platform-specific package inventory to evaluate those systems rather than extending the Windows selector to them. Android and iOS are peer device apps, not desktop evidence.

## Endpoint footprint

A [KDE bug report from a Microsoft Store user](https://www.mail-archive.com/kde-bugs-dist@kde.org/msg1130991.html) describes `kdeconnect-indicator.exe`, `kdeconnect-app.exe`, and `kdeconnectd.exe` remaining in memory after the user exits. It records a Store installation under `D:\WindowsApps\KDEe.V.KDEConnect_25.803.5525.0_x64__7vt06qxq7ptv8` and a junction under `C:\Program Files\WindowsApps`. The package family suffix matches the current catalog. The Windows hunt requires those process names inside the observed package-family root. It covers the reported C: junction and D: package root; other installation drives and package layouts need local validation.

The macOS executable path, bundle ID, and signer and the Linux binary path are research gaps. KDE's OS support statement is not used as an endpoint selector on those systems.

## Network telemetry

KDE's [Windows packaging discussion](https://discuss.kde.org/t/integrate-into-windows-11-share-and-share-with-menus/47033) quotes a build blueprint with TCP and UDP firewall rules for ports **1714–1764**, and KDE community troubleshooting describes local discovery traffic in that range. This range can guide scoped network review, but it is shared protocol telemetry, not proof of installation. Correlate paired peer IPs, process identity, port use, and file-transfer events; do not treat arbitrary traffic to 1716 as KDE Connect by itself.

## Signing certificates

The Store catalog identifies **KDE e.V.** as package publisher. Neither the Store-user bug report nor the catalog record provides a verified current PE signer subject, leaf certificate serial, or fingerprint for the installed executables. Inspect package and PE signatures locally before a signer-only detector or application-control rule is made.

## Company and iconography

KDE's [organizational timeline](https://timeline.kde.org/) says **KDE e.V. was founded in 1997 in Tübingen, Germany**. KDE e.V. is the legal association representing the international KDE community; it is the Store publisher for this item. KDE Connect uses KDE's recognizable device-link branding and KDE gear mark on its official site and Store card. Artwork and a familiar publisher label help intake review but do not replace package and binary verification.

## Analyst notes

The Store report establishes process names and a package-family root, though it is one user's Windows 11 configuration rather than a measured fleet-wide inventory. A missing process event cannot rule out installation while closed; correlate AppX inventory and paired-device configuration. The October 2026 advisory concerns malformed local-network packets; assess the installed KDE Connect version and Windows behavior before declaring a particular host affected.

## TPRM intake considerations

**Potential risk.** Clipboard and file transfer may move confidential data between corporate and personal devices. Notification mirroring can reveal message content; remote-input features can affect the desktop. LAN discovery and exposed protocol ports create a local-network trust boundary.

**Questions and evidence to request.** Confirm allowed pairing peers, file and clipboard controls, encryption and authentication, protocol port policy, auditability, data retention, update channel and cadence, Windows Store signer, vulnerability disclosure and patch SLA, macOS/Linux distribution support, and whether administrators can disable individual plugins and revoke pairings.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 1.** The publisher's linked advisories assign these CVE IDs in the 2026-06-29 through 2026-12-29 UTC publication window; checked 2026-12-29T23:56:10Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-111426](https://kde.org/info/security/advisory-20261030-2.txt) | 2026-12-25 | Malformed LAN packets repeatedly trigger D-Bus signals, degrading or freezing the KDE Connect desktop process. [Vendor confirmation](https://kde.org/info/security/advisory-20261030-2.txt) | 3.1 (v3.1, LOW) |

## Threat intelligence and security research

- [KDE Connect: Malformed packets can flood D-Bus and freeze the desktop](https://kde.org/info/security/advisory-20261030-2.txt) — KDE security advisory, published 2026-10-30. It names desktop versions before 26.08.3; the exact Store package version and Windows-specific effect should be checked before host-level attribution.

The separate December 2026 Android crash advisory CVE-2026-111431 is not counted as a Windows desktop finding.

## Sources

- [KDE Connect product and downloads](https://kdeconnect.kde.org/download.html) (First party; exact Store channel and Windows/Linux/Mac support; GET reviewed 2026-12-29 UTC)
- [Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9N93MRMSXBF0?market=US&languages=en-US) (Third-party platform; Store package family and publisher; GET reviewed 2026-12-29 UTC)
- [Store user's Windows process and package-root report](https://www.mail-archive.com/kde-bugs-dist@kde.org/msg1130991.html) (Third-party user report in KDE bug system; process names, package path, junction; GET reviewed 2026-12-29 UTC)
- [KDE Connect Windows packaging discussion](https://discuss.kde.org/t/integrate-into-windows-11-share-and-share-with-menus/47033) (Third-party KDE community post quoting packaging blueprint; protocol port range; GET reviewed 2026-12-29 UTC)
- [KDE organizational timeline](https://timeline.kde.org/) (First party; KDE e.V. founding and country; GET reviewed 2026-12-29 UTC)
- [KDE Connect security advisory](https://kde.org/info/security/advisory-20261030-2.txt) (First party; CVE, affected desktop version, issue and patch; GET reviewed 2026-12-29 UTC)
- [NVD KDEConnect CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=kdeconnect) (Third party; mapped CPE family; GET reviewed 2026-12-29 UTC)
- [NVD CVE-2026-111426](https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2026-111426) (Third party; CVE publication date and CVSS 3.1 score; GET reviewed 2026-12-29 UTC)
