---
title: File Viewer Plus
slug: file-viewer-plus
category: utilities
summary: Windows file viewer, editor, and converter for documents, images, archives, audio, video, and other local formats.
vendor: Sharpened Productions, Inc.
website: https://fileviewerplus.com/
chart_aliases:
- source_type: windows
  source_id: 9NWBJWC6ZBV3
  name: File Viewer Plus
  identity_source: https://www.microsoft.com/en-us/p/file-viewer-plus/9nwbjwc6zbv3
  corroboration_source: https://fileviewerplus.com/support/license_activation
  scope_note: The vendor identifies this exact Store product as distinct from its direct-download installer. The observed Store image path is historical; verify the installed package family and version before using it for a current-build assertion.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store package 9NWBJWC6ZBV3 on Windows desktop; direct-download versions use a separate installer and license activation path.
  source: https://fileviewerplus.com/support/license_activation
  source_party: first-party
indicators:
  binaries:
  - value: fvp.exe
    role: Main File Viewer Plus executable observed in the Microsoft Store WindowsApps package and older direct installs; pair with package path.
    source: https://www.processchecker.com/file/fvp.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\SharpenedProductions.FileViewerPlus_
    role: Version-independent prefix of the independently observed Store package containing fvp.exe; historical 2.x and 3.x observations support family identity, not current version.
    source: https://www.processchecker.com/file/fvp.exe.html
    source_party: third-party
  - value: C:\Program Files\File Viewer Plus\
    role: Separate direct-download installer location; do not use for the reviewed Store identity.
    source: https://www.processchecker.com/file/fvp.exe.html
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# File Viewer Plus

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=File%20Viewer%20Plus). NVD search did not establish an exact CPE for the reviewed File Viewer Plus product. Similar names and other editions are excluded.

## Application brief

[File Viewer Plus](https://fileviewerplus.com/) opens and converts a broad range of document, image, archive, audio, video, and other file types on Windows. It can edit supported images and text-like documents and batch-convert files. Its breadth means a single application may parse untrusted email attachments, downloaded archives, images, media, and office files. The [vendor's license guide](https://fileviewerplus.com/support/license_activation) links Microsoft Store item `9NWBJWC6ZBV3` and explains that a Store purchase follows the Microsoft account license, while the web-download edition uses a separate activation key. That edition boundary is material to endpoint identification and procurement.

## Operating system support

The reviewed Store product is a **Windows desktop** application. The [vendor download page](https://fileviewerplus.com/download) describes current Windows 10 and 11 support for its direct-download release; older releases have different compatibility. Neither macOS nor Linux native support is asserted for this card. The Store package must be checked separately from the direct installer when testing version or entitlement.

## Endpoint footprint

A [third-party process inventory](https://www.processchecker.com/file/fvp.exe.html) records `fvp.exe` under `C:\Program Files\WindowsApps\SharpenedProductions.FileViewerPlus_2.2.9.0_x86__xkt78gamzntbr\` and another 2.x Store version; a separate [Windows software inventory](https://malwaretips.com/threads/adware-pop-up-flvto-biz.94237/) records the same package family at version 3.2.0.0. The catalog uses the version-independent family prefix with the executable as a Store-scoped presence hunt. These historical observations do not verify the currently sold Store version's exact file list. Confirm the live package family, path, file version, and signature on an endpoint before treating the match as a current build. The direct installer can also run `fvp.exe` under `Program Files`; that path is context only for this chart identity.

## Network telemetry

The [vendor activation guide](https://fileviewerplus.com/support/license_activation) says direct-download activation needs Internet access and a license key, while Store licensing is tied to a Microsoft account. Core local file viewing does not by itself establish a vendor network connection. No product-exclusive domain or IP has been verified for the Store build, so generic `fileviewerplus.com` browser visits or Microsoft Store traffic are not installation detections. Investigate actual image-to-destination telemetry only after matching the installed edition and user activity.

## Signing certificates

The publisher shown for the product is **Sharpened Productions**, but the reviewed public sources do not expose the current Store MSIX leaf signer, serial, or thumbprint. The package path is an identity cue, not certificate proof. Record `Get-AppxPackage` publisher and verify `fvp.exe` Authenticode on a current installed build before introducing a signer-only rule. The direct installer may have different signing and update provenance.

## Company and iconography

[Sharpened Productions](https://sharpened.com/about) says it was founded in **2003** in the **United States** and incorporated as Sharpened Productions, Inc. in **2007**. These are organization dates, not a File Viewer Plus release date. The [vendor product site](https://fileviewerplus.com/) and [Store page](https://apps.microsoft.com/detail/9nwbjwc6zbv3) provide first-party product art and iconography references. Avoid treating icons for File Viewer Lite or File Viewer for Android as this Store package's identity.

## Analyst notes

Use the process and WindowsApps package family together. A bare `fvp.exe` can also be a direct-download build and cannot establish a Store installation. Correlate package version, account entitlement, opened file path, file origin, and resulting output path when investigating activity. A file parser process is normal for this tool; it is not a standalone malware or exfiltration finding.

## TPRM intake considerations

**Potential risk.** A broad file parser increases exposure to malformed or malicious documents and media. Conversion and editing create local copies whose handling depends on user workflow. Store and direct-download editions have different licensing and update paths, which can complicate patch compliance and software inventory.

**Questions and evidence to request.** Establish approved editions and versions, file types and data classifications, default file associations, patch/update cadence, license model, signer verification, supported OS, telemetry/privacy behavior, vulnerability disclosure route, and incident contact. Ask whether batch conversion may write sensitive output to shared folders or cloud-synced locations, and how cached files, saved settings, and licenses are removed at offboarding. Confirm the legal entity and contractual support scope.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:14:12Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security, malware, or threat-intelligence story in the reviewed six-month window was verified as specifically discussing **File Viewer Plus by Sharpened Productions**. Search results for other file viewers and file-format vulnerabilities are not product attribution.

## Sources

- [Product features and official iconography](https://fileviewerplus.com/) (First party)
- [Vendor Store versus direct-download license guide and exact Store ID](https://fileviewerplus.com/support/license_activation) (First party)
- [Vendor current download and Windows support](https://fileviewerplus.com/download) (First party)
- [Vendor company founding and location](https://sharpened.com/about) (First party)
- [Microsoft Store item](https://apps.microsoft.com/detail/9nwbjwc6zbv3) (First party Store)
- [Store-installed fvp.exe image paths](https://www.processchecker.com/file/fvp.exe.html) (Third party)
- [Independent Store package family inventory](https://malwaretips.com/threads/adware-pop-up-flvto-biz.94237/) (Third party)
- [NVD product CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=File%20Viewer%20Plus) (Third party)
