---
title: Trio Office
slug: trio-office
category: productivity
summary: Windows Store office suite for documents, spreadsheets, presentations, and PDFs.
vendor: GT Office PDF Studio
website: https://apps.microsoft.com/detail/9p9f6dzjbblj
chart_aliases:
- source_type: windows
  source_id: 9P9F6DZJBBLJ
  name: 'Trio Office: DOCX & XLSX Editor'
  identity_source: https://www.microsoft.com/en-us/p/trio-office-docx-xlsx-editor/9p9f6dzjbblj
  corroboration_source: https://dbox.tools/store/products/9P9F6DZJBBLJ/
  scope_note: Exact Store ID maps to package 64343GTDocStudio.OfficeDocOpener; a user endpoint log observed
    FileWatcher.exe in that package at version 3.4.2.0. Main editor executable is not verified.
updated: '2026-12-07'
updated_utc: '2026-12-07T04:00:48Z'
supported_os:
- name: Windows
  scope: Microsoft Store package 9P9F6DZJBBLJ; no macOS or Linux edition of this product was verified.
  source: https://apps.microsoft.com/detail/9p9f6dzjbblj
  source_party: third-party
indicators:
  binaries:
  - value: FileWatcher.exe
    role: Startup/background file watcher observed in Trio Office Store package version 3.4.2.0, not the
      main editor.
    source: https://www.bleepingcomputer.com/forums/t/797949/computer-controlled/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\64343GTDocStudio.OfficeDocOpener_
    role: Version-independent prefix of the exact Trio Office Store package family.
    source: https://dbox.tools/store/products/9P9F6DZJBBLJ/
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
---

# Trio Office

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Trio%20Office). No exact NVD CPE was established for the GT Doc Studio Microsoft Store product 9P9F6DZJBBLJ; unrelated office suites are excluded.

## Application brief

[Trio Office](https://apps.microsoft.com/detail/9p9f6dzjbblj) is a Windows document suite marketed for DOCX, XLSX, presentation, and PDF workflows. The exact Store record is **9P9F6DZJBBLJ**; [independent Store metadata](https://dbox.tools/store/products/9P9F6DZJBBLJ/) resolves it to `64343GTDocStudio.OfficeDocOpener`. This identity is separate from Microsoft Office, LibreOffice, and other similarly named Store packages.

## Endpoint footprint

A [2024 user diagnostic log](https://www.bleepingcomputer.com/forums/t/797949/computer-controlled/) records `C:\Program Files\WindowsApps\64343GTDocStudio.OfficeDocOpener_3.4.2.0_x64__3h5nez1g3qt2c\FileWatcher\FileWatcher.exe` and a startup entry for Trio Office. The package identity is independently corroborated by [Store metadata](https://dbox.tools/store/products/9P9F6DZJBBLJ/). The observed file is a **background file watcher**; no main editor executable name was established. Version and architecture change in the package path, so the detection uses the package prefix. Validate the actual installed Appx identity before responding.

## Operating system support

**Windows**: Microsoft Store package 9P9F6DZJBBLJ. No product-specific macOS or Linux client was established.

## Network telemetry

The reviewed evidence does not establish a fixed network hostname unique to this Store package. Store updates, document import/export, and any cloud feature should be investigated from observed process telemetry and user activity; no domain-only presence detection is generated.

## Signing certificates

[Store metadata](https://dbox.tools/store/products/9P9F6DZJBBLJ/) exposes package publisher identity `CN=EEDAA6AB-26BE-455F-9139-769243BEFDA8`. This is **package identity metadata, not a verified leaf certificate for `FileWatcher.exe`**. The observed Store publisher is **GT Office PDF Studio**. Verify an installed package's Authenticode signer, serial, and fingerprint before signer-based policy.

## Company and iconography

The [Store catalog record](https://dbox.tools/store/products/9P9F6DZJBBLJ/) dates the product's original listing to **3 January 2019**. [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/4023393/where-did-trio-office-go-with-automatic-update-tod) reports the publisher label GT Office PDF Studio or GT Doc Studio; no reliable legal-company founding year or country of origin was established. The current Store listing is the reference for product icon and visual identity. Do not treat the listing year as a company founding date.

## Analyst notes

Require both `FileWatcher.exe` and the `64343GTDocStudio.OfficeDocOpener_` package path. `soffice.exe` may appear in generic office-suite discussions but was not tied to this exact package in the reviewed evidence and is excluded. A [historical LibreOffice community discussion](https://listarchives.libreoffice.org/global/marketing/2020/msg00058.html) questioned third-party Store branding; that discussion is provenance context, not evidence that this installed package is malicious.

## TPRM intake considerations

**Potential risk.** Office documents can contain confidential business material and active content. The publisher's legal identity, support channel, update commitment, software-license provenance, data handling, and incident-notification terms need confirmation. **Intake evidence.** Request the current publisher entity and jurisdiction; privacy terms; document storage and cloud-transfer behavior; supported file types and macro handling; software bill of materials and third-party licenses; signer details; update cadence; and data deletion/export procedures.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:42:04Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No report published in the reviewed six-month window was verified as specific to this Store product. Generic office-suite stories and similarly named executables are excluded.

## Sources

- [Microsoft Store product 9P9F6DZJBBLJ](https://apps.microsoft.com/detail/9p9f6dzjbblj) (Third Party; exact Store identity)
- [DBox Store package identity and release date](https://dbox.tools/store/products/9P9F6DZJBBLJ/) (Third Party)
- [Observed endpoint diagnostic log](https://www.bleepingcomputer.com/forums/t/797949/computer-controlled/) (Third Party)
- [Microsoft Q&A on publisher identity](https://learn.microsoft.com/en-us/answers/questions/4023393/where-did-trio-office-go-with-automatic-update-tod) (Third Party)
- [LibreOffice community discussion](https://listarchives.libreoffice.org/global/marketing/2020/msg00058.html) (Third Party)
