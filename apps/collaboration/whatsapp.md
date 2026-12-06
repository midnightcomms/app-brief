---
title: WhatsApp
slug: whatsapp
category: collaboration
summary: End-to-end encrypted messaging and calling client with linked desktop sessions, file transfer, and group communications.
vendor: WhatsApp Inc.
website: https://www.whatsapp.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T14:49:15Z'
supported_os:
- name: Windows
  scope: WhatsApp Desktop from Microsoft Store on Windows 10 64-bit version 1903 or later; older installers have different paths.
  source: https://www.whatsapp.com/download/windows
  source_party: first-party
- name: macOS
  scope: Desktop Mac app on macOS 11 or later; the executable evidence below is from a 2022 management guide.
  source: https://www.whatsapp.com/download/mac
  source_party: first-party
- name: Android
  scope: Phone app; no Android endpoint indicators are generated from this desktop profile.
  source: https://www.whatsapp.com/download
  source_party: first-party
- name: iOS
  scope: Phone app; no iOS endpoint indicators are generated from this desktop profile.
  source: https://www.whatsapp.com/download
  source_party: first-party
indicators:
  binaries:
  - value: WhatsApp.exe
    role: Windows desktop client, observed in both legacy installer and Microsoft Store packages
    source: https://www.freefixer.com/library/file/WhatsApp.exe-253006/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\5319275A.WhatsAppDesktop_
    role: Microsoft Store package directory prefix, with variable version and architecture
    source: https://www.ibm.com/support/pages/node/7230252
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: WhatsApp
      role: Main Mac desktop process in the reviewed management example
      source: https://manuals.plus/m/0e1870ce0a1628d1534315cb5a0d81d4347f383b1a732a0fa5505f9a116246af.pdf
      source_party: third-party
    paths:
    - value: /Applications/WhatsApp.app/Contents/MacOS/WhatsApp
      role: Main Mac executable path in the reviewed management example
      source: https://manuals.plus/m/0e1870ce0a1628d1534315cb5a0d81d4347f383b1a732a0fa5505f9a116246af.pdf
      source_party: third-party
recent_research:
- title: 'MA-1464.062026: Malware Campaign Delivering Malicious VBScript via WhatsApp Desktop'
  url: https://www.mycert.org.my/portal/advisories?id=7e2f5eb2-ecde-46e5-9760-a5fe94502e42&page=6&per-page=10
  published_utc: '2026-06-22'
  scope_note: MyCERT reports a Windows social-engineering campaign distributing VBS attachments through WhatsApp Desktop and Web; it does not report compromise of the official app.
- title: WhatsApp Security Advisories 2026
  url: https://www.whatsapp.com/security/advisories/2026/
  published_utc: '2026-11-20'
  scope_note: The November vendor advisory describes CVE-2026-44908 affecting WhatsApp for Mac Desktop before 2.26.23.72; its publication date is taken from NVD.
---

# WhatsApp

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WhatsApp). Historical desktop version CPEs exist under whatsapp:whatsapp, but no current Store-package family was verified; mobile and Business editions are excluded.

## Application brief

[WhatsApp](https://www.whatsapp.com/about/) provides account-linked messaging, group chats, voice and video calls, and document and media transfer. Desktop sessions are linked to a phone account and can synchronize messages and contacts. WhatsApp states that personal messages and calls are end-to-end encrypted, while business data handling and metadata require separate review. The Windows Store product `9NKSQGP7F2NH` is the official desktop listing in the [vendor's download instructions](https://www.whatsapp.com/download/windows).

## Endpoint footprint

An [IBM MaaS360 application catalog](https://www.ibm.com/support/pages/node/7230252) (Third party) maps Store ID `9nksqgp7f2nh` to `C:\Program Files\WindowsApps\5319275A.WhatsAppDesktop_2.2509.4.0_x64`. The detection uses the package-family prefix because version and architecture vary. A [legacy WhatsApp.exe sample](https://www.freefixer.com/library/file/WhatsApp.exe-253006/) (Third party) came from a per-user `AppData\Local\WhatsApp\app-0.2.2245` path; that sample establishes the filename and an older signer observation, but its location must not be applied to the current Store package. Confirm the AppX package family and file hash before attributing a process.

A [VMware macOS management guide](https://manuals.plus/m/0e1870ce0a1628d1534315cb5a0d81d4347f383b1a732a0fa5505f9a116246af.pdf) (Third party, 2022) lists `WhatsApp` at `/Applications/WhatsApp.app/Contents/MacOS/WhatsApp` and historical `WhatsApp Helper (GPU)`, `(Plugin)`, and `(Renderer)` processes. Those helper names are visible as historical context but excluded from generated detectors because current packaging may differ. Verify the installed bundle ID, executable, Team ID, and signature on a current Mac.

## Operating system support

[WhatsApp's Windows page](https://www.whatsapp.com/download/windows) (First party) requires Windows 10 64-bit version 1903 or later. Its [Mac page](https://www.whatsapp.com/download/mac) (First party) requires macOS 11 or later. Android and iOS phone apps are separate platform packages; [WhatsApp Web](https://web.whatsapp.com/) provides browser access on other supported systems but does not establish a native Linux desktop client.

## Network telemetry

Desktop messaging requires service connectivity, but a stable process-specific domain set was not established from the reviewed evidence. `web.whatsapp.com` is an official browser entry point, not an endpoint-only network indicator. The generated network queries pivot from `WhatsApp.exe` or the Mac process to observed destinations and require process, package, and time correlation. E2EE limits server-side content visibility; review approved account and device-linking controls separately.

## Signing certificates

The [legacy Windows sample](https://www.freefixer.com/library/file/WhatsApp.exe-253006/) (Third party) reports signer **WhatsApp, Inc.**, DigiCert SHA2 Assured ID Code Signing CA, and certificate serial `046660c4a56e0fd7e8fac0b7ba03a845`. It provides a file hash, not the certificate fingerprint needed for a full certificate record. [IBM's Store catalog](https://www.ibm.com/support/pages/node/7230252) (Third party) reports package publisher `CN=24803D75-212C-471A-BC57-9EF86AB91435`; this is package identity context, not proof that every executable uses the old signer. Validate the installed package signature and certificate chain.

## Company and iconography

The [audited WhatsApp Inc. financial statements](https://www.sec.gov/Archives/edgar/data/1326801/000132680114000047/exhibit991auditedwhatsappi.htm) (Third party host, company filing) say the company was founded and incorporated in California in February 2009, then reincorporated in Delaware in 2013. [WhatsApp's About page](https://www.whatsapp.com/about/) (First party) names founders Jan Koum and Brian Acton and its 2014 Facebook acquisition; the site currently identifies WhatsApp LLC in its footer. For intake, confirm the current contracting entity and regional terms rather than assuming the original company remains the counterparty. The official site and its linked [Brand Center](https://www.whatsapp.com/about/) are the reference for the current green chat icon and wordmark; no logo asset is redistributed here.

## Analyst notes

WhatsApp may be approved for customer or employee communication, but an unmanaged personal account can bypass corporate retention, legal hold, and DLP controls. Review who linked the desktop session, which phone account it represents, and whether documents were exchanged. The June 2026 campaign used messages and user execution of VBS files; a WhatsApp installation alone does not imply infection.

## TPRM intake considerations

**Potential risk.** Linked personal accounts, file exchange, contact synchronization, and calls can expose business records outside managed collaboration systems. Platform-specific vulnerabilities and attachment lures warrant version, script execution, and endpoint policy review. The Windows Store and Mac packages have distinct update and signing evidence.

**Questions and evidence to request.**

- Identify the business owner, users, phone numbers, approved account type, customer use cases, and which endpoints may link to those accounts.
- Document message, file, contact, metadata, and call data flows; review retention, deletion, export, legal hold, regional terms, and the correct WhatsApp or Meta contracting entity.
- Validate linked-device administration, two-step verification, offboarding, incident contact, and controls over untrusted attachments and script execution.
- Record package source, version, Store or Mac update channel, signer, patch cadence, and removal of sessions and local caches when a user or vendor relationship ends.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-05 through 2026-12-05 UTC and mention this product explicitly; checked 2026-12-05T22:59:43Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-44908](https://nvd.nist.gov/vuln/detail/CVE-2026-44908) | 2026-11-20 | WhatsApp for Mac Desktop before 2.26.23.72 incorrectly followed a remote-attestation certificate chain for Meta AI confidential computing; an attacker positioned inside Meta infrastructure could bypass the expected hardware root of trust. | 4.8 (v3.1, MEDIUM) |

## Threat intelligence and security research

- [MA-1464.062026: Malware Campaign Delivering Malicious VBScript via WhatsApp Desktop](https://www.mycert.org.my/portal/advisories?id=7e2f5eb2-ecde-46e5-9760-a5fe94502e42&page=6&per-page=10) — 2026-06-22 UTC. MyCERT describes Windows users being lured into running VBS attachments, followed by attacker remote access. The report concerns abuse of messaging, not a compromised official client.
- [WhatsApp Security Advisories 2026](https://www.whatsapp.com/security/advisories/2026/) — November 2026 update. The vendor describes the Mac Desktop remote-attestation trust-chain issue CVE-2026-44908; use the NVD publication date and CVSS score in the CVE table.

## Sources

- [WhatsApp product and company overview](https://www.whatsapp.com/about/) (First party)
- [Windows desktop requirements](https://www.whatsapp.com/download/windows) (First party)
- [Mac desktop requirements](https://www.whatsapp.com/download/mac) (First party)
- [2026 vendor security advisories](https://www.whatsapp.com/security/advisories/2026/) (First party)
- [IBM Store identity, package publisher, and path](https://www.ibm.com/support/pages/node/7230252) (Third party)
- [Historical WhatsApp.exe signer sample](https://www.freefixer.com/library/file/WhatsApp.exe-253006/) (Third party)
- [VMware Mac process example](https://manuals.plus/m/0e1870ce0a1628d1534315cb5a0d81d4347f383b1a732a0fa5505f9a116246af.pdf) (Third party)
- [WhatsApp Inc. audited history](https://www.sec.gov/Archives/edgar/data/1326801/000132680114000047/exhibit991auditedwhatsappi.htm) (Third party host)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WhatsApp) (Third party)
- [NVD CVE-2026-44908](https://nvd.nist.gov/vuln/detail/CVE-2026-44908) (Third party)
- [MyCERT VBS campaign report](https://www.mycert.org.my/portal/advisories?id=7e2f5eb2-ecde-46e5-9760-a5fe94502e42&page=6&per-page=10) (Third party)
