---
title: WordPal – Write & Format
slug: wordpal
category: productivity
summary: Windows desktop document editor for common text formats including DOCX, RTF, HTML, ODT, EPUB, and TXT, with PDF export.
vendor: WunderApps GmbH
website: https://apps.microsoft.com/detail/9nwf1knsdp2l
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store product 9NWF1KNSDP2L, published by Tim Grabinat and developed by WunderApps GmbH; observed WindowsApps package family is 61545TimGrabinat.WordPalWPF_.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9NWF1KNSDP2L?market=US&languages=en-US
  source_party: third-party
indicators:
  binaries:
  - value: WordPal.exe
    role: Main Windows application executable observed running and crashing inside the exact Store package family
    source: https://www.bleepingcomputer.com/forums/t/818597/getting-a-green-screen/page-2
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\61545TimGrabinat.WordPalWPF_
    role: Product-specific Store package family; version, architecture, and suffix vary
    source: https://www.bleepingcomputer.com/forums/t/818597/getting-a-green-screen/page-2
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# WordPal – Write & Format

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WordPal). Exact WordPal CPE and CVE keyword searches returned no records on 2026-12-10. No findings were inferred from unrelated WordPal products.

## Application brief

The [exact Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9NWF1KNSDP2L?market=US&languages=en-US) describes **WordPal – Write & Format** as a Windows text editor for opening, editing, and saving DOC, DOCX, RTF, HTML, TXT, ODT, EPUB, and related documents, with formatting tools, recent-file handling, and PDF export. Its catalog fields name **WunderApps GmbH** as developer and **Tim Grabinat** as publisher. This is a document editor, not Microsoft Word or the unrelated WordPal vocabulary and web messaging apps. A running WordPal process indicates the editor started; it does not show which document was opened or whether it was exported.

## Operating system support

- **Windows:** Store product **9NWF1KNSDP2L** targets desktop Windows. A [September 2026 diagnostic record](https://www.bleepingcomputer.com/forums/t/818597/getting-a-green-screen/page-2) identifies an installed x64 Store package and its running process. A [third-party Arm compatibility catalog](https://onarm.net/apps/wordpaleditdocx) also records an Arm64 package, though that record is not a device test. The Store listing should govern current minimum Windows version and architecture in an enterprise rollout. No macOS or Linux edition of this exact product was established.

## Endpoint footprint

The [Windows diagnostic report](https://www.bleepingcomputer.com/forums/t/818597/getting-a-green-screen/page-2) contains both a live process entry and a crash event for `WordPal.exe` at `C:\Program Files\WindowsApps\61545TimGrabinat.WordPalWPF_1.3.1.0_x64__rcb0qdgx4z9ca\WordPal\WordPal.exe`. The report also gives the package full name and an application-relative ID. This is unusually strong process-to-package evidence for the exact Store identity. The generated Windows detections match `WordPal.exe` only when its folder starts with the reviewed `61545TimGrabinat.WordPalWPF_` package prefix, removing most bare-name collisions. Version, CPU architecture, and package suffix can change; verify those locally when triaging a hit. The crash is an availability observation, not evidence of exploitation.

## Network telemetry

WunderApps' [WordPal privacy notice](https://wordpal.info/wordpal/privacy) says it uses Visual Studio App Center for anonymous app-version, usage-feature, and crash measurements; it describes US-hosted Microsoft Azure services. This is a publisher statement, not a packet capture or proof of a fixed destination. App Center hostnames are shared by many products and were not promoted to domain-only detections. The editor primarily handles local files; identify any external transfer through process-attributed network events and document storage integrations in the deployed build.

## Signing certificates

Microsoft's catalog identifies the publisher as **Tim Grabinat** and developer as **WunderApps GmbH**. Those labels do not establish the installed package's current leaf certificate or Authenticode signer. No serial, fingerprint, issuer, or current signer sample was verified. Before creating signer queries, inspect a representative installed Store package and correlate its package identity with Microsoft signing telemetry.

## Company and iconography

WunderApps' [imprint](https://wunderapps.pages.dev/imprint) identifies the company, its Berlin address, and CEO Tim Grabinat. A [German corporate register aggregation](https://openregister.de/company/DE-HRB-F1103-251510) records a **2017** founding in **Germany**, with Tim Grabinat as manager; this is a company fact, not WordPal's first release. The [Store listing](https://displaycatalog.mp.microsoft.com/v7.0/products/9NWF1KNSDP2L?market=US&languages=en-US) supplies the current application icon and screenshots. Use Store ID and package family as identity anchors because office-editor iconography is easy to imitate.

## Analyst notes

The observed package is `WordPalWPF_`, while the Store's visible title includes “Write & Format.” A third-party [compatibility listing](https://onarm.net/apps/wordpaleditdocx) uses the alternate name “WordPal - Edit DOCX.” These name variants are consistent with the same Tim Grabinat package family, but should not be used alone for detection. The report's .NET null-reference crash should not be mistaken for a security advisory.

## TPRM intake considerations

**Potential risk.** The editor opens business documents, including formats that may carry sensitive content or embedded objects, and can export PDFs. It can create local working copies and may send app usage or crash telemetry to a US-hosted service per the developer privacy notice. Confirm how documents, error reports, and extension libraries are handled before broad deployment.

**Questions and evidence to request.** Ask for approved document classifications and file sources, supported formats and parser update cadence, macro or active-content behavior, PDF export fidelity, local storage and temporary-file handling, telemetry controls and retention, subprocessor details, data residency, incident response, current signer/package evidence, and an enterprise update and removal procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:43:03Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware research story was verified as specifically discussing this WunderApps WordPal package. The [September 2026 process/crash report](https://www.bleepingcomputer.com/forums/t/818597/getting-a-green-screen/page-2) supports an endpoint path, but is not a WordPal threat-intelligence finding.

## Sources

- [Exact Microsoft catalog product, developer, publisher, and description](https://displaycatalog.mp.microsoft.com/v7.0/products/9NWF1KNSDP2L?market=US&languages=en-US) (Third party catalog carrying publisher-supplied listing)
- [Installed process, executable path, and Store package identity](https://www.bleepingcomputer.com/forums/t/818597/getting-a-green-screen/page-2) (Third party)
- [WunderApps WordPal privacy notice](https://wordpal.info/wordpal/privacy) (First party)
- [WunderApps imprint](https://wunderapps.pages.dev/imprint) (First party)
- [German company registration history](https://openregister.de/company/DE-HRB-F1103-251510) (Third party)
- [NVD CPE query](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WordPal) (Third party)
