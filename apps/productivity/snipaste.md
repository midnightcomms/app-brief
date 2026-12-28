---
title: Snipaste
slug: snipaste
category: productivity
summary: Desktop screen capture and annotation tool that pins images, text, and colors in floating windows.
vendor: Le Liu
website: https://www.snipaste.com/
chart_aliases:
- source_type: windows
  source_id: 9P1WXPKB68KX
  name: Snipaste
  identity_source: https://www.microsoft.com/en-us/p/snipaste/9p1wxpkb68kx
  corroboration_source: https://www.snipaste.com/download.html
  scope_note: Official download page links this exact Store item; Microsoft catalog family 45479liulios.17062D84F7C46_p7pnf6hceqser matches a 2025 user's Store-process log showing snipaste.exe and the WindowsApps package path. The log is version-specific, so verify current installed image and signer.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store item 9P1WXPKB68KX; portable Windows archives are a separate channel.
  source: https://www.snipaste.com/download.html
  source_party: first-party
- name: macOS
  scope: Vendor's separate macOS Universal desktop build; no Mac endpoint selector is asserted in this Store-focused card.
  source: https://www.snipaste.com/download.html
  source_party: first-party
- name: Linux
  scope: Vendor's separate x86_64 AppImage build; no Linux endpoint selector is asserted in this Store-focused card.
  source: https://www.snipaste.com/download.html
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: snipaste.exe
    role: Observed Windows Store process image in an exact package-family user log
    source: https://github.com/Snipaste/feedback/issues/3451
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\45479liulios.17062D84F7C46_*\snipaste.exe
    role: Exact Store package image path derived from a 2025 process log; wildcard spans version and architecture
    source: https://github.com/Snipaste/feedback/issues/3451
    source_party: third-party
  - value: C:\Users\*\AppData\Local\Packages\45479liulios.17062D84F7C46_p7pnf6hceqser\LocalState\
    role: Observed Store package data path, not an image-path proof by itself
    source: https://github.com/Snipaste/feedback/issues/3451
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Snipaste

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Snipaste). NVD search did not establish an exact CPE for the reviewed Snipaste product. Similar names and other editions are excluded.

## Application brief

[Snipaste](https://www.snipaste.com/) captures a screen region, annotates it, reads pixel colors, and pins screenshots or clipboard contents in floating desktop windows. Its [official downloads page](https://www.snipaste.com/download.html) distinguishes portable Windows, macOS Universal, Linux AppImage, and Microsoft Store editions and links the Store chart item `9P1WXPKB68KX`. The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P1WXPKB68KX?market=US&languages=en-US) identifies package family `45479liulios.17062D84F7C46_p7pnf6hceqser` and publisher Le Liu.

## Operating system support

The [vendor download page](https://www.snipaste.com/download.html) offers Windows, macOS, and Linux desktop builds. The Store item is Windows 10/11 only; Mac and Linux are supported OS context and must not inherit the Store's Windows process path. The vendor distinguishes Store Pro licensing from cross-platform desktop Pro licensing.

## Endpoint footprint

A [2025 report in the vendor feedback repository](https://github.com/Snipaste/feedback/issues/3451) includes a Kaspersky log for the **Microsoft Store** edition version 2.10.8. It records process `snipaste.exe` under `C:\Program Files\WindowsApps\45479liulios.17062D84F7C46_2.10.800.0_x64__p7pnf6hceqser` and a LocalState file under the matching package family. This directly ties the image and folder to the same product identified by the current Microsoft catalog. The log is a user report from an older version, not a current package file inventory; verify the current package, image path, and signer. The guarded wildcard covers version and architecture while retaining the exact package identity.

The separately distributed macOS edition has no reviewed process and installed image path in this package-scoped brief.

## Network telemetry

The primary snip and pin workflow is local. Optional update, support, or license traffic may occur, but no exclusive Snipaste endpoint hostname was verified for the Store build. A browser visit to snipaste.com does not establish installed application presence; correlate network activity with the guarded image and a legitimate business workflow.

## Signing certificates

The current catalog has package publisher identity `CN=B80E3F07-3BEE-46F7-9B4C-A2E23B97D30E` and lists Le Liu as publisher. This identity string is not an observed Authenticode leaf, serial, or fingerprint for installed `snipaste.exe`. Verify the local package and binary signatures before creating certificate detections.

## Company and iconography

[Le Liu's GitHub profile](https://github.com/liulex) identifies him as Snipaste's creator and gives **Guangzhou, China** as his location. That supports creator location, not a legal company country or incorporation date; neither legal founding year nor entity name was established. A [creator interview](https://sspai.com/post/35097) dates the Snipaste name to **2015**, a product milestone rather than company founding. The vendor site uses a stylized Snipaste wordmark and screenshot/pin imagery; copied icons cannot authenticate a Store package.

## Analyst notes

Screenshots and pinned clipboard text can expose passwords, customer data, code, and personal information. Review the captured content's storage location, user session, hotkeys, clipboard activity, and whether capture files were sent to another application. The 2025 feedback issue concerns an antivirus screen-locker heuristic; it is not evidence that the Store package was malicious.

## TPRM intake considerations

**Potential risk.** Screen and clipboard access can capture regulated data, and pinned windows can expose sensitive content to shoulder surfing or screen sharing. Portable and Store channels have different update and licensing controls.

**Questions and evidence to request.** Confirm approved capture scope, local retention and deletion, clipboard handling, crash/diagnostic data, license terms for business use, update channel, package signing, version support, vulnerability response, and offboarding. Decide whether screenshots may be stored in synced folders or shared through other tools.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:37:21Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific, dated security or malware research story for the official Snipaste Store package was verified in the past six months.

## Sources

- [Snipaste capabilities and license scope](https://www.snipaste.com/) (First party; reviewed 2026-12-28 UTC)
- [Vendor Store link and Windows/macOS/Linux builds](https://www.snipaste.com/download.html) (First party; reviewed 2026-12-28 UTC)
- [Microsoft exact item, publisher, and package family](https://displaycatalog.mp.microsoft.com/v7.0/products/9P1WXPKB68KX?market=US&languages=en-US) (Third party; reviewed 2026-12-28 UTC)
- [User's Store process and path log in vendor feedback repository](https://github.com/Snipaste/feedback/issues/3451) (Third party; 2025 installed-version observation; reviewed 2026-12-28 UTC)
- [Creator self-identified location](https://github.com/liulex) (First party; creator scope; reviewed 2026-12-28 UTC)
- [Creator interview about product origin](https://sspai.com/post/35097) (Third party; product launch scope; reviewed 2026-12-28 UTC)
