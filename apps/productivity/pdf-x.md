---
title: 'PDF X: PDF Editor & PDF Reader'
slug: pdf-x
category: productivity
summary: Windows PDF reader and editor with annotation, conversion, signing, page operations, and paid features.
vendor: NG PDF Lab
website: https://www.pdfxapp.com/
updated: '2026-12-07'
updated_utc: '2026-12-07T01:03:00Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store product ID 9P3CP9G025RM; observed package paths are version-dependent.
  source: https://www.microsoft.com/en-us/p/pdf-x-pdf-editor-pdf-reader/9p3cp9g025rm
  source_party: third-party
indicators:
  binaries:
  - value: pdf.exe
    role: Main application filename in a PDF X package; generic name requires package-path corroboration
    source: https://www.file.net/process/pdf.exe.html
    source_party: third-party
  - value: FileWatcher.exe
    role: Companion process observed under a PDF X package; generic name, contextual only
    source: https://www.file.net/process/filewatcher.exe.html
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\6760NGPDFLab.PDFX_
    role: PDF X Store package directory prefix; version and architecture vary
    source: https://www.file.net/process/filewatcher.exe.html
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# PDF X: PDF Editor & PDF Reader

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NG+PDF+Lab+PDF+X). No exact NVD CPE was verified for NG PDF Lab PDF X; similarly named PDF-XChange families are excluded.

## Application brief

[PDF X](https://www.microsoft.com/en-us/p/pdf-x-pdf-editor-pdf-reader/9p3cp9g025rm) is a Windows PDF viewer and editor from NG PDF Lab. The Store description and [vendor privacy notice](https://www.pdfxapp.com/privacy.htm) connect this product to PDF viewing, annotation, page manipulation, conversion, forms, signing, and optional paid features. PDF editing gives the application routine access to sensitive local documents; the precise data processing path for each feature should be tested with vendor documentation and endpoint telemetry.

## Endpoint footprint

A [process inventory](https://www.file.net/process/pdf.exe.html) (Third party) reports `pdf.exe` under `C:\Program Files\WindowsApps\6760NGPDFLab.PDFX_...`. A separate [FileWatcher.exe observation](https://www.file.net/process/filewatcher.exe.html) (Third party) places a companion process in the same package family. A [Store package index](https://dbox.tools/store/products/9P3CP9G025RM/) (Third party) maps the exact Store ID to `6760NGPDFLab.PDFX_sbe4t8mqwq93a`, strengthening the package-family attribution. These names are generic and may belong to unrelated software. The detector uses `pdf.exe` as a hunt lead; require the `6760NGPDFLab.PDFX_` prefix, installed AppX identity, and signature before attributing it to PDF X. `FileWatcher.exe` is context only. Generated Windows process, signing, and network-activity hunts require the `6760NGPDFLab.PDFX_` path. `FileWatcher.exe` remains context only.

## Operating system support

The reviewed [Store listing](https://www.microsoft.com/en-us/p/pdf-x-pdf-editor-pdf-reader/9p3cp9g025rm) covers Windows. No vendor-supported macOS or Linux executable was verified for this product. A browser PDF editor with a similar name would be a separate presence profile.

## Network telemetry

No product-specific telemetry hostname was verified. PDF files and optional account, licensing, or conversion features may produce network events, but the card does not publish inferred domains. Pivot from the verified package path and record observed destination and document sensitivity before deciding whether cloud processing occurred.

## Signing certificates

No exact certificate subject or fingerprint for this Store package was established. The package publisher display name “NG PDF Lab” is not a verified Authenticode signer. Collect signature information from the installed `pdf.exe` and `FileWatcher.exe` and compare their package identity before allowlisting.

## Company and iconography

The [vendor privacy notice](https://www.pdfxapp.com/privacy.htm) (First party) identifies NG PDF Lab as the service operator. A [third-party Store history](https://appagg.com/windows/business/pdf-x-pdf-editor-pdf-reader-34652217.html?hl=pt) dates the product's first listing to September 2019; that is a product date, not a verified company founding date. A corporate registration country was not established. Use the official Store listing for current PDF X iconography rather than assuming an unrelated PDF-XChange logo represents this product.

## Analyst notes

Validate publisher legal entity, support channel, and data flows before approving use with regulated documents. The observed process names are weak without a package path. The vendor's privacy notice describes device and usage information collection; confirm which conversion and document operations run locally and whether documents are uploaded.

## TPRM intake considerations

**Potential risk.** PDFs can contain regulated records and embedded active content. Editing, OCR, conversion, and signing functions may process document contents; unclear vendor entity and data-transfer details increase due-diligence needs.

**Questions and evidence to request.** Identify the legal entity and country of incorporation; request a DPA, subprocessor list, security contact, breach notice terms, and retention/deletion policy; test whether sample documents leave the endpoint during each feature; review auto-update and certificate validation; and document subscription/licensing and support terms.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story was verified within the six-month window. Unverified online allegations about this publisher are not treated as threat intelligence findings.

## Sources

- [PDF X Store listing](https://www.microsoft.com/en-us/p/pdf-x-pdf-editor-pdf-reader/9p3cp9g025rm) (Third party)
- [PDF X vendor privacy notice](https://www.pdfxapp.com/privacy.htm) (First party)
- [pdf.exe process inventory](https://www.file.net/process/pdf.exe.html) (Third party)
- [FileWatcher.exe process inventory](https://www.file.net/process/filewatcher.exe.html) (Third party)
- [PDF X Store ID to package-family map](https://dbox.tools/store/products/9P3CP9G025RM/) (Third party)
- [Product launch history](https://appagg.com/windows/business/pdf-x-pdf-editor-pdf-reader-34652217.html?hl=pt) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NG+PDF+Lab+PDF+X) (Third party)
