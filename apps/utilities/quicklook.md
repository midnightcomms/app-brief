---
title: QuickLook
slug: quicklook
category: utilities
summary: Windows desktop utility that previews selected files from File Explorer with the space bar and optional format plugins.
vendor: QuickLook project (Paddy Xu)
website: https://github.com/QL-Win/QuickLook
updated: '2026-12-25'
updated_utc: '2026-12-25T16:43:13Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store product 9NV4BS3L1H4S; historical installed package image is shown, while MSI and portable channels differ.
  source: https://github.com/QL-Win/QuickLook/blob/master/README.md
  source_party: first-party
indicators:
  binaries:
  - value: QuickLook.exe
    role: Main process observed in the exact Store product's WindowsApps package; pair with the package path prefix.
    source: https://www.file.net/process/quicklook.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\21090PaddyXu.QuickLook_
    role: Version-independent prefix from historical Microsoft Store package image observations for product 9NV4BS3L1H4S; current package family should be verified.
    source: https://www.file.net/process/quicklook.exe.html
    source_party: third-party
  - value: C:\Program Files\WindowsApps\21090PaddyXu.QuickLook_3.7.3.0_neutral__egxr34yet59cg\Package\QuickLook.exe
    role: Historical versioned full image; context only and not a durable selector.
    source: https://www.file.net/process/quicklook.exe.html
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# QuickLook

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=QuickLook). The reviewed NVD keyword search for QuickLook returned no exact current application CPE. Similar names, distribution wrappers, and dependencies are excluded.

## Application brief

[QuickLook](https://github.com/QL-Win/QuickLook) is a Windows file-preview utility that opens a selected file's content when the user presses Space in File Explorer. Its project describes previews for documents, media, archives, code, and other formats, with optional community plugins. The [first-party README](https://github.com/QL-Win/QuickLook/blob/master/README.md) links Microsoft Store ID **9NV4BS3L1H4S** and distinguishes that Store channel from MSI, portable, Scoop, and nightly builds. Store sandboxing limits some Open/Save dialog integrations available to direct installers.

## Operating system support

The [project README](https://github.com/QL-Win/QuickLook/blob/master/README.md) states Windows support. This brief's presence detector covers the **Windows Store** package only. It does not make a process-path claim for the standalone MSI or portable releases.

## Endpoint footprint

The [project's Appx manifest](https://github.com/QL-Win/QuickLook/blob/master/QuickLook.Appx/Package.appxmanifest) declares a Windows.Desktop target and QuickLook application entry. A [third-party executable inventory](https://www.file.net/process/quicklook.exe.html) explicitly links Store ID **9NV4BS3L1H4S** to `QuickLook.exe` and reports historical images beneath `C:\Program Files\WindowsApps\21090PaddyXu.QuickLook_3.7.3.0_neutral__egxr34yet59cg\Package\`. A separate [public process listing](https://github.com/electron/electron/issues/18560) shows version 3.6.5.0 under the same package-family prefix. The generated selector combines `QuickLook.exe` with `C:\Program Files\WindowsApps\21090PaddyXu.QuickLook_`; it is based on observed older Store builds, so check the current package full name and signer before treating a nonmatch as absence.

## Network telemetry

No stable QuickLook-specific hostname was established. Plugins may fetch updates or render formats using their own dependencies; ordinary file previews can be entirely local. Correlate any network connection with the guarded QuickLook process image and the installed plugin set rather than claiming a domain is required for product presence.

## Signing certificates

The [historical executable inventory](https://www.file.net/process/quicklook.exe.html) associates the observed Store app with Paddy Xu/pooi.moe, and the [project Appx manifest](https://github.com/QL-Win/QuickLook/blob/master/QuickLook.Appx/Package.appxmanifest) contains a package publisher identity. Neither is a current, verified Authenticode leaf for the installed `QuickLook.exe`. No certificate subject, issuer, serial, or fingerprint is asserted; capture a known-good current Store image before using signer matching.

## Company and iconography

The [project repository](https://github.com/QL-Win/QuickLook) credits creator **Paddy Xu** and an open-source contributor team. It does not establish a separate incorporated company, founding year, or country of origin for the publisher. The README and Store listing show QuickLook's preview-themed iconography; compare package identity and code signature instead of relying on the icon.

## Analyst notes

QuickLook may legitimately run in the background and handle local files selected by a user. The generic process name and preview behavior can be imitated. Investigate Store package family, executable hash, signing state, installed plugins, version, user context, and file origin before assigning a hit to the legitimate product or describing an alert as malicious.

## TPRM intake considerations

**Potential risk.** The utility parses untrusted files in many formats, potentially including confidential documents and external attachments. Community plugins expand parser and supply-chain exposure. The application may integrate with Explorer and launch automatically for a user session.

**Questions and evidence to request.** Confirm the approved Store or direct-install channel, plugin allowlist and update source, supported file types, auto-start configuration, vulnerability response and patch SLA, preview of files carrying web-origin marks, telemetry and privacy settings, incident contact, and removal of application and plugin data at offboarding. Obtain a current package identity, signed binary sample, and installed plugin inventory from a managed endpoint.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-25 through 2026-12-25 UTC; checked 2026-12-25T16:29:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware article was verified as specifically assessing this Windows QuickLook Store package. General file-preview parser risk remains an intake consideration, not evidence of a product-specific vulnerability or compromise.

## Sources

- [QuickLook project README](https://github.com/QL-Win/QuickLook/blob/master/README.md) (First party; function, Windows support, exact Store ID, distribution channels and icon; GET reviewed 2026-12-25 UTC)
- [QuickLook Appx manifest](https://github.com/QL-Win/QuickLook/blob/master/QuickLook.Appx/Package.appxmanifest) (First party; desktop package declaration and publisher identity; GET reviewed 2026-12-25 UTC)
- [QuickLook executable inventory](https://www.file.net/process/quicklook.exe.html) (Third party; exact Store ID link, historical process name and full WindowsApps path; GET reviewed 2026-12-25 UTC)
- [Historical process listing](https://github.com/electron/electron/issues/18560) (Third party; older full Store process path under the same family prefix; GET reviewed 2026-12-25 UTC)
