---
title: ibis Paint
slug: ibis-paint
category: graphics
summary: ibis inc.'s digital drawing and painting application, with a Windows Store package scoped for endpoint hunts.
vendor: ibis inc.
website: https://ibispaint.com/about.jsp?lang=en-US
updated: '2026-12-10'
updated_utc: '2026-12-10T13:17:16Z'
supported_os:
- name: Windows
  scope: Official Microsoft Store desktop product 9PFDF2ZD4Z4N; the observed process/path comes from its ibisinc.ibisPaint package family.
  source: https://ssl.ibis.ne.jp/faq/11/ibisPaintforiPad/q/91/?lang=en
  source_party: first-party
- name: macOS
  scope: Official Mac App Store desktop edition 6737590363; no version-specific Mac executable path was verified in this review.
  source: https://ssl.ibis.ne.jp/faq/11/ibisPaintforiPad/q/91/?lang=en
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: IbisPaint.exe
    role: Main Windows Store image observed under the ibisinc.ibisPaint package; pair with package path
    source: https://processchecker.com/file/IbisPaint.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\ibisinc.ibisPaint_
    role: Version-independent Store package prefix independently seen in a process inventory and an installed-package inventory
    source: https://www.bleepingcomputer.com/forums/t/817878/dev7-attack/
    source_party: third-party
  domains:
  - value: ibispaint.com
    role: Product website and artwork community; context only and not installation-specific
    detect: false
    source: https://ibispaint.com/about.jsp?lang=en-US
    source_party: first-party
  certificates: []
recent_research: []
---

# ibis Paint

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ibisPaint). No exact NVD CPE was verified for the ibis inc. Windows Store item 9PFDF2ZD4Z4N; component findings require build-level confirmation.

## Application brief

[ibisPaint](https://ibispaint.com/about.jsp?lang=en-US) is a layer-based digital drawing and painting tool for illustrations, comics, and other artwork. It supports brush and material libraries, export, and optional artwork synchronization. The publisher's [FAQ](https://ssl.ibis.ne.jp/faq/11/ibisPaintforiPad/q/91/?lang=en) links the exact **Windows Store ID 9PFDF2ZD4Z4N** and a separate **Mac App Store ID 6737590363**. The Windows launch was [announced by ibis inc.](https://www.ibis.ne.jp/en/news/en20220630/) in 2022. This card's detection selectors cover the Windows Store edition; macOS is documented as supported without a guessed process path.

## Endpoint footprint

A [third-party file inventory](https://processchecker.com/file/IbisPaint.exe.html) records `C:\Program Files\WindowsApps\ibisinc.ibisPaint_9.4.9.0_x64__sxbx2qs82h9wr\IbisPaint\IbisPaint.exe` and labels its product and vendor ibisPaint / ibis inc. A separate [2026 installed-package inventory](https://www.bleepingcomputer.com/forums/t/817878/dev7-attack/) independently records `C:\Program Files\WindowsApps\ibisinc.ibisPaint_14.0.10.0_x64__sxbx2qs82h9wr` and ibis inc. Use the version-independent package prefix together with `IbisPaint.exe`; verify the full package family and installed build. The first file observation is older than the installed-package sample, so the current executable layout should be confirmed locally. The Mac edition has no reviewed process or bundle path in this record.

## Operating system support

The [publisher confirms Windows and macOS editions](https://ssl.ibis.ne.jp/faq/11/ibisPaintforiPad/q/91/?lang=en), alongside iOS and Android products. Its [platform requirements](https://ibispaint.com/about.jsp?lang=en-US) describe Windows and Mac desktop support. Mobile package names and process telemetry must not be substituted for desktop indicators.

## Network telemetry

The publisher describes [cloud synchronization of artwork between devices](https://ibispaint.com/productWin.jsp), but a fixed hostname unique to the Windows Store binary was not verified. `ibispaint.com` is also a public website and community destination, so domain traffic alone does not prove installation. Correlate a network event with the guarded image path, account use, feature workflow, and data transferred.

## Signing certificates

The [Store product](https://www.microsoft.com/en-us/p/ibis-paint/9pfdf2zd4z4n) and [installed-package inventory](https://www.bleepingcomputer.com/forums/t/817878/dev7-attack/) name publisher **ibis inc.**; this is publisher metadata, not a measured Authenticode leaf certificate. No current signer subject, issuer, serial, or fingerprint was verified for `IbisPaint.exe`. Inspect the installed package before signer-based enforcement.

## Company and iconography

[ibis inc. says](https://www.ibis.ne.jp/en/ir/faq/) it was established in **May 2000** in **Hamamatsu, Japan**, and later reorganized and moved its head office. The [Tokyo Stock Exchange listing outline](https://www.jpx.co.jp/english/listing/stocks/new/dreu2500000015iu-att/03ibis-OutlineEN.pdf) independently identifies incorporation on **11 May 2000** and ibisPaint as a principal business. The official [product site](https://ibispaint.com/about.jsp?lang=en-US) and [Store listing](https://www.microsoft.com/en-us/p/ibis-paint/9pfdf2zd4z4n) are iconography references; matching the exact Store ID matters because drawing app names and logos can be imitated.

## Analyst notes

An `IbisPaint.exe` process under the verified package prefix is a presence lead, not evidence of account use, policy approval, or malicious activity. The app can import artwork and materials and synchronize user content; review actual file types, account identity, data flow, and sharing settings when investigating sensitive content. A generic `ibispaint.com` visit or mobile app install is outside the Windows endpoint rule.

## TPRM intake considerations

**Potential risk.** Artwork may contain unreleased designs, customer data, personal images, or embedded metadata. Cloud sync and community posting can transfer content outside managed repositories. Imported brushes, reference images, and materials add file-processing surface. Licensing and premium features may affect governance.

**Questions and evidence to request.** Confirm the exact desktop edition and publisher, cloud sync and sharing settings, tenant or account ownership, regional data storage, retention and deletion, encryption, telemetry, incident notification, material-library provenance, update cadence, vulnerability response, and whether confidential artwork may be uploaded. Verify the installed image's signer and version.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:17:16Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, malware, or vulnerability report published in the reviewed six-month window was verified. Unofficial modified APK results are not evidence about the official Windows Store package.

## Sources

- [Publisher desktop Store IDs and supported platforms](https://ssl.ibis.ne.jp/faq/11/ibisPaintforiPad/q/91/?lang=en) (First party)
- [Publisher Windows launch announcement](https://www.ibis.ne.jp/en/news/en20220630/) (First party)
- [Publisher product and OS overview](https://ibispaint.com/about.jsp?lang=en-US) (First party)
- [Publisher cloud-sync description](https://ibispaint.com/productWin.jsp) (First party)
- [Publisher company history](https://www.ibis.ne.jp/en/ir/faq/) (First party)
- [Tokyo Stock Exchange company outline](https://www.jpx.co.jp/english/listing/stocks/new/dreu2500000015iu-att/03ibis-OutlineEN.pdf) (Third party)
- [Observed exact Store image path](https://processchecker.com/file/IbisPaint.exe.html) (Third party)
- [Independent 2026 installed-package inventory](https://www.bleepingcomputer.com/forums/t/817878/dev7-attack/) (Third party)
- [Microsoft Store item 9PFDF2ZD4Z4N](https://www.microsoft.com/en-us/p/ibis-paint/9pfdf2zd4z4n) (Third party; Store metadata)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ibisPaint) (Third party)
