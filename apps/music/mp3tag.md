---
title: Mp3tag
slug: mp3tag
category: music
summary: Desktop metadata editor that reads and writes tags in local audio files and can look up cover art and release data online.
vendor: Florian Heidenreich
website: https://www.mp3tag.de/en/
chart_aliases:
- source_type: windows
  source_id: 9NN77TCQ1NC8
  name: Mp3tag
  identity_source: https://www.microsoft.com/en-us/p/mp3tag/9nn77tcq1nc8
  corroboration_source: https://docs.mp3tag.de/getting-started/installation/
  scope_note: Developer documentation links the exact Store ID and package-family configuration directory. An independent 2019 Store installation listing records Mp3tag.exe in that same package family; verify current version and image path locally.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store item 9NN77TCQ1NC8 for Windows 10 and later; standalone Windows installs use different folders.
  source: https://docs.mp3tag.de/getting-started/installation/
  source_party: first-party
- name: macOS
  scope: Separate native Mac edition offered by the developer; its executable and installation paths are not reviewed for this card.
  source: https://www.mp3tag.de/en/download.html
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: Mp3tag.exe
    role: Developer-documented executable also observed in an exact Store package file listing
    source: https://community.mp3tag.de/t/using-the-google-play-music-web-source/45694
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\35795FlorianHeidenreich.Mp3tag_*\Mp3tag.exe
    role: Store package image path from a 2019 installed-file listing; wildcard spans version and architecture
    source: https://community.mp3tag.de/t/using-the-google-play-music-web-source/45694
    source_party: third-party
  - value: C:\Users\*\AppData\Local\Packages\35795FlorianHeidenreich.Mp3tag_rf0p6xgxmspcc\LocalCache\Roaming\Mp3tag\
    role: Developer-documented Microsoft Store edition configuration directory; file activity is a package-specific presence lead
    source: https://docs.mp3tag.de/getting-started/installation/
    source_party: first-party
  domains: []
  certificates: []
recent_research: []
---

# Mp3tag

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:mp3tag:mp3tag:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Mp3tag). NVD names the Mp3tag application family; verify edition, installed package, and affected version before CVE attribution.

## Application brief

[Mp3tag](https://www.mp3tag.de/en/) edits audio metadata and embedded artwork across common file formats, supports batch renaming and tag conversion, and can retrieve information from online tag sources. The [developer's installation guide](https://docs.mp3tag.de/getting-started/installation/) links the exact Microsoft Store item `9NN77TCQ1NC8` and distinguishes Store, standard, and portable Windows installations. This is a user-facing file editor, not an endpoint management agent.

## Operating system support

The [developer download page](https://www.mp3tag.de/en/download.html) lists Windows 7 through 11 and a separate macOS edition. The ranked Store item is a Windows 10+ package. This card's Windows detectors apply to that Store edition; the macOS edition is included as supported OS context without a verified Mac process or path.

## Endpoint footprint

The [first-party command-line guide](https://docs.mp3tag.de/command-line/) names `Mp3tag.exe` as the Windows executable. A [2019 user's installed Store-package listing](https://community.mp3tag.de/t/using-the-google-play-music-web-source/45694) shows `Mp3tag.exe` in `C:\Program Files\WindowsApps\35795FlorianHeidenreich.Mp3tag_2.95.0.0_x86__rf0p6xgxmspcc\`, directly binding that image to the charted package family for that older version. The [developer's current Store installation guide](https://docs.mp3tag.de/getting-started/installation/) places configuration under `C:\Users\<user>\AppData\Local\Packages\35795FlorianHeidenreich.Mp3tag_rf0p6xgxmspcc\LocalCache\Roaming\Mp3tag\`. The wildcard image selector spans version and architecture; confirm it on current packages. The configuration directory may survive uninstall and is an activity lead rather than proof of a running process. Also avoid confusing the separately named `Mp3tag.ShellExtension` package with the main Store application, as the [developer explains](https://community.mp3tag.de/t/mp3tag-kontextmenu-eintrag-windows-11-nur-noch-bei-dateien-nicht-mehr-bei-ordnern/61804).

The separately distributed macOS edition has no reviewed process and installed image path in this package-scoped brief.

## Network telemetry

The [installation requirements](https://docs.mp3tag.de/getting-started/installation/) state that an internet connection is needed for the optional Tag Sources feature. Destination hosts depend on chosen metadata providers and are not a stable Mp3tag presence signal. No domain detector is asserted.

## Signing certificates

The Store item and package family identify the publisher as **Florian Heidenreich**. No installed Store Authenticode certificate subject, issuer, or fingerprint was sampled, so this card does not generate a signer rule. Verify the signature of the actual `Mp3tag.exe` before enabling a certificate-based hunt.

## Company and iconography

[Florian Heidenreich's contact page](https://www.mp3tag.de/contact.html) identifies him as an independent software developer in Dresden, Germany. A legal company founding year was not established. The developer's [site and download page](https://www.mp3tag.de/en/) show the Mp3tag name and its current tag-shaped application icon; the icon is useful for visual triage but cannot authenticate a Windows package.

## Analyst notes

Mp3tag may modify large batches of audio files and write artwork or sidecar data, creating file activity that resembles bulk content manipulation. Distinguish sanctioned media-library maintenance from unexpected user installation by checking file targets, session owner, Store package identity, and known workflows. The package-specific LocalCache path is stronger than the shared process name but can persist after application removal.

## TPRM intake considerations

**Potential risk.** The app processes untrusted audio files and can query external tag providers. Files and metadata may contain personal or licensed content; optional network lookup may disclose titles or artist names to selected providers.

**Questions and evidence to request.** Identify the business use, allowed audio sources, Tag Sources configuration, update channel, endpoint signature, data retention and backup, license terms for metadata and artwork, vulnerability response process, and offboarding cleanup. Confirm whether network lookups are enabled and which providers receive queries.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-28 through 2026-12-28 UTC and associated with the mapped CPE family; checked 2026-12-28T16:14:11Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific security or malware research story published in the six months before this review was verified for the official Mp3tag Store edition. Older DLL search-path reports require affected-version review and do not establish current Store exposure.

## Sources

- [Developer installation guide linking Store ID and package data path](https://docs.mp3tag.de/getting-started/installation/) (First party; reviewed 2026-12-28 UTC)
- [Developer command-line guide naming Mp3tag.exe](https://docs.mp3tag.de/command-line/) (First party; reviewed 2026-12-28 UTC)
- [Observed 2019 Store package file listing with Mp3tag.exe](https://community.mp3tag.de/t/using-the-google-play-music-web-source/45694) (Third party; historical exact-package observation; reviewed 2026-12-28 UTC)
- [Developer clarification about separate Mp3tag shell-extension MSIX](https://community.mp3tag.de/t/mp3tag-kontextmenu-eintrag-windows-11-nur-noch-bei-dateien-nicht-mehr-bei-ordnern/61804) (First party within thread; reviewed 2026-12-28 UTC)
- [Developer download and OS support page](https://www.mp3tag.de/en/download.html) (First party; reviewed 2026-12-28 UTC)
- [Developer contact and Germany location](https://www.mp3tag.de/contact.html) (First party; reviewed 2026-12-28 UTC)
- [Exact Microsoft Store listing](https://www.microsoft.com/en-us/p/mp3tag/9nn77tcq1nc8) (Third party; package identity; reviewed 2026-12-28 UTC)
