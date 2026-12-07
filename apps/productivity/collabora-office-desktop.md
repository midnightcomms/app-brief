---
title: Collabora Office Desktop
slug: collabora-office-desktop
category: productivity
summary: Local desktop document, spreadsheet, and presentation editor built from Collabora's office codebase.
vendor: Collabora Productivity
website: https://www.collaboraonline.com/collabora-office/
updated: '2026-12-07'
updated_utc: '2026-12-07T03:02:20Z'
supported_os:
- name: Windows
  scope: New Collabora Office Desktop, including Microsoft Store product 9P9MRBXJJG0M; distinct from Collabora Office Classic and Collabora Online.
  source: https://www.collaboraonline.com/collabora-office/
  source_party: first-party
- name: macOS
  scope: New desktop product family; this card does not claim a macOS process or package path.
  source: https://www.collaboraonline.com/collabora-office/
  source_party: first-party
- name: Linux
  scope: New desktop product family; this card does not claim a Linux process or package path.
  source: https://www.collaboraonline.com/collabora-office/
  source_party: first-party
indicators:
  binaries:
  - value: Collabora Office.exe
    role: Executable produced by the new Windows Desktop source build; confirm this filename in the installed Store package before edition attribution
    source: https://github.com/CollaboraOnline/online.mirror/blob/main/windows/coda/README.md
    source_party: first-party
  paths: []
  domains: []
  certificates: []
recent_research: []
---

# Collabora Office Desktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Collabora%20Office%20Desktop). No NVD CPE was established for the new Collabora Office Desktop package. Collabora Online, Collabora Office Classic, and LibreOffice CPEs do not automatically apply to this edition.

## Application brief

[Collabora Office Desktop](https://www.collaboraonline.com/collabora-office/) is the newer local editor for documents, spreadsheets, and presentations using Collabora's online-derived interface and engine. It opens ODF and Microsoft Office formats and runs locally on Windows, macOS, and Linux. It differs from **Collabora Office Classic**, the long-term-supported LibreOffice-derived desktop suite, and from **Collabora Online**, a browser/server deployment. This profile tracks the new Windows Microsoft Store listing **9P9MRBXJJG0M**, but the Store package's installed executable and MSIX family still require endpoint confirmation.

## Endpoint footprint

The [first-party Windows source build guide](https://github.com/CollaboraOnline/online.mirror/blob/main/windows/coda/README.md) says the new Desktop build produces `Collabora Office.exe` beside its engine and browser files. That guide describes a **developer build tree**, not the installed Store path. A [Collabora support discussion](https://forum.collaboraonline.com/t/how-to-install-fonts-for-collabora-office-desktop-on-windows/4222) confirms use of the Microsoft Store distribution and notes that font visibility can differ because of Store app behavior. No stable `C:\Program Files\WindowsApps\...` package family or leaf certificate was verified. The generated filename hunt is a product-family lead; confirm Store ID, Appx package identity, actual `FolderPath`, hash, and signer before marking the Store chart entry complete. The new Desktop edition also supports macOS and Linux, but package-specific process names and executable paths for those systems remain unverified.

## Operating system support

The vendor explicitly lists **Windows, macOS, and Linux** for the new Desktop edition. This brief currently has a Windows executable lead only. It does not reuse Classic's `soffice` paths or Online's web process to invent macOS/Linux presence indicators.

## Network telemetry

The editor can operate on local files; collaboration or online-connected workflows depend on configuration. No stable Desktop-process-specific destination was verified. Investigate traffic by process, user, document source, tenant or server configuration, and destination ownership. The product website and Collabora Online hostnames alone are not evidence that this local editor made a connection.

## Signing certificates

The Store listing and vendor source identify **Collabora Productivity** as the product publisher; neither provides a verified current Authenticode leaf for the installed Store executable. No certificate subject, serial, or fingerprint is claimed. Sample a known-good Store installation and validate its package and executable signature before using signer-based policy.

## Company and iconography

[UK Companies House material](https://find-and-update.company-information.service.gov.uk/company/08644931) records **Collabora Productivity Limited**, incorporated in **2013** in **England and Wales, United Kingdom**. The [vendor's company page](https://www.collaboraonline.com/about-us/) describes its office software and UK operations. The [official product page](https://www.collaboraonline.com/collabora-office/) and [Microsoft Store listing](https://www.microsoft.com/en-us/p/collabora-office-desktop/9p9mrbxjjg0m) are the references for current app iconography. Confirm which Collabora entity, integrator, or hosting partner is in contract scope.

## Analyst notes

Do not equate this card's `Collabora Office.exe` source-build observation with a verified Microsoft Store install. Check Windows package identity and installed path on a real endpoint. The new Desktop, Classic, and Online offerings have different code, update channels, and security boundaries.

## TPRM intake considerations

**Potential risk.** Imported documents, embedded media, macros or active content, plugins, and document-sharing paths can expose sensitive files or trigger parser vulnerabilities. The local editor's risk depends on its update mechanism and any connected server or cloud service.

**Questions and evidence to request.**

- Confirm the exact edition, Store package identity, deployment channel, administrator owner, supported file formats, and whether documents are stored locally or in a hosted service.
- Request the update and signature validation process, vulnerability disclosure terms, component inventory, macro/extension policy, and incident response contacts.
- Map any connected storage or collaboration server, data classes, hosting region, subprocessors, retention, access controls, audit logs, and backup/export terms.
- Test removal and migration of local documents, templates, user settings, credentials, and shared project data.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T02:49:19Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No report in the reviewed six-month window was verified as specific to the new Collabora Office Desktop Store package. Reports about Collabora Online or Classic are not transferred to this edition.

## Sources

- [New Collabora Office Desktop product and supported OS](https://www.collaboraonline.com/collabora-office/) (First party)
- [Windows Desktop executable build guide](https://github.com/CollaboraOnline/online.mirror/blob/main/windows/coda/README.md) (First party; source build, not Store install)
- [Collabora support discussion of Store build](https://forum.collaboraonline.com/t/how-to-install-fonts-for-collabora-office-desktop-on-windows/4222) (First party forum)
- [Microsoft Store product](https://www.microsoft.com/en-us/p/collabora-office-desktop/9p9mrbxjjg0m) (Third party; Store metadata)
- [Collabora company background](https://www.collaboraonline.com/about-us/) (First party)
- [UK Companies House record](https://find-and-update.company-information.service.gov.uk/company/08644931) (Third party; official registry)
