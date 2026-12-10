---
title: Scanner - Quick and Easy Document Scanning
slug: simon-knuth-scanner
category: utilities
summary: Simon Knuth's Windows scanning application with WIA capture, PDF export, and an in-app document editor.
vendor: Simon Knuth
website: https://github.com/simon-knuth/scanner
updated: '2026-12-10'
updated_utc: '2026-12-10T13:17:16Z'
supported_os:
- name: Windows
  scope: Microsoft Store product 9N438MZHD3ZF, with stable v3 UWP package family 9390SimonKnuth.ScannerforWindows10; v4 preview is separately packaged.
  source: https://raw.githubusercontent.com/simon-knuth/scanner/main/README.md
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: Scanner.exe
    role: Main v3 Store app image inferred from the first-party package manifest's target-name token and Scanner project assembly name; require package path
    source: https://github.com/simon-knuth/scanner/blob/main/Scanner.Package/Package.appxmanifest
    source_party: first-party
  - value: ImageToPDF.exe
    role: Auxiliary full-trust PDF conversion executable named by the stable v3 Store package manifest; require package path
    source: https://github.com/simon-knuth/scanner/blob/main/Scanner.Package/Package.appxmanifest
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\9390SimonKnuth.ScannerforWindows10_
    role: Version-independent prefix for installed stable v3 Store package; verify family suffix 69n05hp4v3s90
    source: https://www.bleepingcomputer.com/forums/t/808416/please-assist-i-believe-i-have-some-sort-of-malwaretrojanvirus-on-pc/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Scanner - Quick and Easy Document Scanning

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Simon+Knuth+Scanner). No exact CPE was verified for the Simon Knuth stable v3 Store application or package family 9390SimonKnuth.ScannerforWindows10.

## Application brief

[Scanner](https://github.com/simon-knuth/scanner) captures pages from WIA-compatible devices, rotates and edits pages, exports images or multi-page PDFs, and shares scanned files with other Windows apps. Its [maintainer links the stable Microsoft Store listing](https://raw.githubusercontent.com/simon-knuth/scanner/main/README.md) **9N438MZHD3ZF**. The repository also offers a separately installable v4 preview, which is being rewritten for WinUI; this brief's executable and package-path selectors cover the stable v3 Store edition.

## Endpoint footprint

The [first-party stable package manifest](https://github.com/simon-knuth/scanner/blob/main/Scanner.Package/Package.appxmanifest) names `9390SimonKnuth.ScannerforWindows10`, declares a Windows desktop target, and specifies a main `$targetnametoken$.exe` plus `ImageToPDF\ImageToPDF.exe` as a full-trust helper. The linked [Scanner project file](https://github.com/simon-knuth/scanner/blob/main/Scanner/Scanner.csproj) sets assembly name `Scanner`, yielding `Scanner.exe` for that target-name token. A [third-party endpoint inventory](https://www.bleepingcomputer.com/forums/t/808416/please-assist-i-believe-i-have-some-sort-of-malwaretrojanvirus-on-pc/) records `C:\Program Files\WindowsApps\9390SimonKnuth.ScannerforWindows10_3.2.9.0_x64__69n05hp4v3s90` and publisher Simon Knuth. Pair either executable name with this package prefix, and verify the installed manifest and package family. The generic `Scanner.exe` basename is not unique.

## Operating system support

This stable package is a **Windows desktop** application. The [manifest](https://github.com/simon-knuth/scanner/blob/main/Scanner.Package/Package.appxmanifest) targets Windows 10 device families, and the [project](https://github.com/simon-knuth/scanner) describes a UWP app. No macOS or Linux build was verified for this product.

## Network telemetry

The reviewed package manifest grants `internetClient`, but this capability does not identify a specific destination. The [project features](https://github.com/simon-knuth/scanner) center on local scanning, editing, and file export. No unique runtime hostname was verified; network traffic alone should not assert this Store package's presence. Correlate any connection with the guarded process image, feature use, and user activity.

## Signing certificates

The [manifest](https://github.com/simon-knuth/scanner/blob/main/Scanner.Package/Package.appxmanifest) names publisher display **Simon Knuth** and a Store publisher ID beginning `CN=757034B5`, while the [installed-package inventory](https://www.bleepingcomputer.com/forums/t/808416/please-assist-i-believe-i-have-some-sort-of-malwaretrojanvirus-on-pc/) labels the package Simon Knuth. Neither source measures the current executable's Authenticode subject, issuer, serial, or leaf fingerprint. Verify those fields from an installed package before signer-based rules.

## Company and iconography

**Simon Knuth** is the named individual developer on the [repository](https://github.com/simon-knuth/scanner) and [Store listing](https://www.microsoft.com/en-us/p/scanner-quick-and-easy-document-scanning/9n438mzhd3zf). A company founding year or country of incorporation was **not established** for this individual publisher; do not substitute the project's release date. The [repository README](https://raw.githubusercontent.com/simon-knuth/scanner/main/README.md) contains the application icon and screenshots; confirm that the installed Store package matches the exact ID because the word “Scanner” is generic.

## Analyst notes

A `Scanner.exe` process is a weak standalone indicator. Require the `9390SimonKnuth.ScannerforWindows10_` package path or AppX family and check version, signature, and image hash. `ImageToPDF.exe` is an app helper that may start only when a conversion task runs. The [v4 preview release notes](https://github.com/simon-knuth/scanner/releases) describe a separate app identity, so a v4 process should not be silently mapped to this stable v3 Store item.

## TPRM intake considerations

**Potential risk.** Scanned documents can contain personal data, financial records, credentials, or confidential contracts. WIA device integration, image and PDF parsing, and file sharing expand the endpoint data surface. A scanner app's access to picture libraries and the network merits a purpose-specific review, even if the documented core workflow is local.

**Questions and evidence to request.** Identify the approved Store package and version, deployment and update owner, scan destinations, retention and deletion policy, OCR or cloud features if enabled, data processing and telemetry policy, PDF/image library inventory, vulnerability response, supported scanners, and whether v4 preview is allowed. Validate signer and package family on a test endpoint.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:17:16Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, malware, or vulnerability report published in the reviewed six-month window was verified. The [v4 preview announcement](https://github.com/simon-knuth/scanner/releases) is a product release notice, not a security incident.

## Sources

- [Maintainer README linking exact Store item](https://raw.githubusercontent.com/simon-knuth/scanner/main/README.md) (First party)
- [Stable package manifest with identity and executable tokens](https://github.com/simon-knuth/scanner/blob/main/Scanner.Package/Package.appxmanifest) (First party)
- [Scanner project assembly name](https://github.com/simon-knuth/scanner/blob/main/Scanner/Scanner.csproj) (First party)
- [Maintainer release notes separating v4 preview](https://github.com/simon-knuth/scanner/releases) (First party)
- [Observed installed stable Store package root](https://www.bleepingcomputer.com/forums/t/808416/please-assist-i-believe-i-have-some-sort-of-malwaretrojanvirus-on-pc/) (Third party)
- [Microsoft Store item 9N438MZHD3ZF](https://www.microsoft.com/en-us/p/scanner-quick-and-easy-document-scanning/9n438mzhd3zf) (Third party; Store metadata)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Simon+Knuth+Scanner) (Third party)
