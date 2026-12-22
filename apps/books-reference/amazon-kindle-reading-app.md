---
title: 'Amazon Kindle: Reading App'
slug: amazon-kindle-reading-app
category: books-reference
summary: Windows 11 Kindle reader for an Amazon account library, offline books, reading preferences, and synchronized reading state.
vendor: Amazon
website: https://www.amazon.com/kindleapps
updated: '2026-12-22'
updated_utc: '2026-12-22T20:13:18Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store product 9P8JQ0JJSTLL, package family AMZNKindle.AmazonKindleReadingApp_m1sc522ngdk36; Windows 11 is the current publisher-supported desktop OS.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9P8JQ0JJSTLL?market=JP&languages=en-US
  source_party: third-party
- name: macOS
  scope: Amazon also offers a Kindle desktop reader for Mac, but the reviewed Windows Store package and indicators do not identify its Mac executable or bundle.
  source: https://digprjsurvey.amazon.com/csad/help/node/GZSM7D8A85WKPYYD
  source_party: first-party
indicators:
  binaries:
  - value: Kindle.exe
    role: Main executable observed inside the exact AmazonKindleReadingApp Windows Store package; require the guarded package image path because legacy Kindle for PC also used Kindle.exe.
    source: https://www.reddit.com/r/Calibre/comments/1xkdqfi/latest_dedrm_plugin_seems_to_be_failing_with/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\AMZNKindle.AmazonKindleReadingApp_
    role: Version-independent image-path prefix for the exact Windows Store package family; the observed 1.1.4132.0 x64 executable resides in its KatxopoApp subdirectory.
    source: https://www.reddit.com/r/Calibre/comments/1xkdqfi/latest_dedrm_plugin_seems_to_be_failing_with/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Amazon Kindle: Reading App

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Amazon+Kindle+Reading+App&resultsPerPage=20). The current Microsoft Store package AMZNKindle.AmazonKindleReadingApp_m1sc522ngdk36 has no exact reviewed CPE. NVD Kindle for PC hits are versioned legacy application identities and are excluded from this Store package.

## Application brief

[Amazon's desktop help](https://digprjsurvey.amazon.com/csad/help/node/GZSM7D8A85WKPYYD) identifies the current Kindle application as a reader for Windows and Mac and says the older Kindle for PC application became unsupported on June 30, 2026. The [exact Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9P8JQ0JJSTLL?market=US&languages=en-US) names the Windows Store package `AMZNKindle.AmazonKindleReadingApp_m1sc522ngdk36` and a `Windows.Desktop` bundle at version 1.2.4426.0 in the US response reviewed 2026-12-22T20:13:18Z. The current package is a separate installation and update channel from the legacy Windows desktop installer. It signs into an Amazon account to display the user's Kindle library, download eligible books, adjust reading presentation, and synchronize reading state. A library or process observation does not reveal which titles were read or whether a book was transferred off device.

## Operating system support

Amazon lists **Windows 11** and **Mac** in its [current desktop support article](https://digprjsurvey.amazon.com/csad/help/node/GZSM7D8A85WKPYYD). This brief's detection selectors cover the **Windows Microsoft Store package only**. The Mac reader is supported at the product level, but no Mac process or bundle path was verified for this exact Windows Store identity. Do not reuse Windows package evidence for Mac and do not match the unsupported legacy Kindle for PC build by filename alone.

## Endpoint footprint

A [third-party WindowsApps directory listing](https://www.reddit.com/r/Calibre/comments/1xkdqfi/latest_dedrm_plugin_seems_to_be_failing_with/) shows `Kindle.exe` inside `C:\Program Files\WindowsApps\AMZNKindle.AmazonKindleReadingApp_1.1.4132.0_x64__m1sc522ngdk36\KatxopoApp\`. The **package identity** independently matches the [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P8JQ0JJSTLL?market=US&languages=en-US). The observed image is version 1.1.4132.0, while the current catalog advertises 1.2.4426.0; the package-family prefix is stable across those records, but the current image and signer still require installed-package confirmation. The hunt pairs the process basename with the version-independent `C:\Program Files\WindowsApps\AMZNKindle.AmazonKindleReadingApp_` image-path prefix. This avoids treating a legacy `Kindle.exe` under a user profile as the same Store package. Validate the installed full package family, architecture, version, image hash, and signature when triaging a hit. User data is reported under the package's `LocalState\Classic\Content` directory, but this is contextual library storage, not a process-image detection path. The supported macOS edition remains a research gap: no Mac executable or bundle path was verified for this brief, and these detections cover only the Windows Store package.

## Network telemetry

The reader uses an Amazon account and can retrieve books and synchronize reading progress. The reviewed sources do not establish a stable set of exclusive Kindle desktop domains for the Store package. Amazon and CDN traffic can also originate from browsers or other Amazon software, so a domain-only event is not reliable installation evidence. Correlate any Kindle-related connection with the guarded `Kindle.exe` image path, user sign-in, package identity, and organization-approved use. Mac traffic should be assessed separately.

## Signing certificates

The [Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9P8JQ0JJSTLL?market=JP&languages=en-US) lists **AMZN Kindle** as the Store publisher and package publisher identity `CN=0FFC96E0-F797-4E94-87FB-CA2F8265EC08`. That identity is not a verified `Kindle.exe` Authenticode leaf subject, chain, serial, or thumbprint. The executable signer remains **not established**. Verify the installed package signature before signer-based policy or vendor attribution.

## Company and iconography

The Amazon publisher record in this catalog uses **Amazon.com, Inc., founded in 1994 in the United States**, based on an [Amazon company announcement](https://press.aboutamazon.com/1997/3/amazon-com-announces-new-pricing-and-twice-as-many-titles). The Store account is displayed as **AMZN Kindle** for this package. The [official Store listing](https://www.microsoft.com/ja-jp/p/amazon-kindle-reading-app/9p8jq0jjstll) carries the current Kindle title and application artwork; an icon or wordmark alone cannot establish the installed package or signer. The 1994 date describes the company, not the Kindle application launch.

## Analyst notes

The Store package can coexist with or replace an older Kindle for PC install. `Kindle.exe` without the package image path is ambiguous. For a presence finding, record the full Appx family, version, install location, executable signature, user account context, and whether content is cached locally. The generated queries are package-scoped presence leads, not evidence of a book purchase, account misuse, or malicious behavior.

## TPRM intake considerations

**Potential risk.** The reader has access to a named Amazon account and can cache licensed content locally. Reading position and library state can synchronize to Amazon. This creates account, document-retention, privacy, and licensing questions on managed endpoints. A mismatched legacy build may have a different support and update posture.

**Questions and evidence to request.** Confirm the approved business use, whether personal accounts are permitted, current Store package and update ownership, acceptable local/offline storage, account sign-out and data removal on offboarding, handling of notes or imported documents, access logging, regional data processing terms, and patch support for Windows and Mac. Capture the actual installed signature and receipt before creating allow rules.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-15 through 2026-12-15 UTC; checked 2026-12-15T20:44:47Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month threat intelligence or malware report was verified as specifically assessing this Windows Store package. Reports about the legacy Kindle for PC installer, Kindle hardware, or third-party DRM tools are not attributed to the current reader.

## Sources

- [Amazon Kindle desktop support](https://digprjsurvey.amazon.com/csad/help/node/GZSM7D8A85WKPYYD) (First party; Windows and Mac support, legacy transition; reviewed 2026-12-15 UTC)
- [Exact Microsoft Store catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9P8JQ0JJSTLL?market=US&languages=en-US) (Third party; US Store identity, package family and version; reviewed 2026-12-22T20:13:18Z)
- [Windows Store package directory listing](https://www.reddit.com/r/Calibre/comments/1xkdqfi/latest_dedrm_plugin_seems_to_be_failing_with/) (Third party; `Kindle.exe` and installed Appx path; reviewed 2026-12-15 UTC)
- [Amazon company announcement](https://press.aboutamazon.com/1997/3/amazon-com-announces-new-pricing-and-twice-as-many-titles) (First party; publisher year and country; reviewed 2026-12-15 UTC)
- [NVD CPE search for current product](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Amazon+Kindle+Reading+App&resultsPerPage=20) (Third party; no exact current CPE; reviewed 2026-12-15 UTC)
- [NVD CPE search for legacy Kindle for PC](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kindle+for+PC&resultsPerPage=20) (Third party; legacy CPE scope; reviewed 2026-12-15 UTC)
