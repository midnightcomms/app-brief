---
title: BreeZip
slug: breezip
category: archive-tools
summary: Windows archive manager for opening, extracting, and creating ZIP, RAR, 7Z, and other formats.
vendor: BreeZip
website: https://www.breezip.com/
updated: '2026-12-07'
updated_utc: '2026-12-07T04:00:48Z'
supported_os:
- name: Windows
  scope: Native Microsoft Store package 9PB13JL37ZV4; other distributions or platforms require separate
    evidence.
  source: https://www.microsoft.com/bg-bg/p/zip-rar-7z/9pb13jl37zv4
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: BreeZip.exe
    role: Product-specific Store executable; require matching package path
    source: https://www.bleepingcomputer.com/forums/t/808173/unknown-infection-%3B-breezip-awezip%3B-possbile-network-intruder/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\3138AweZip.AweZip_
    role: Versioned Microsoft Store package root; validate full family suffix
    source: https://www.bleepingcomputer.com/forums/t/808173/unknown-infection-%3B-breezip-awezip%3B-possbile-network-intruder/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
chart_aliases:
- source_type: windows
  source_id: 9PB13JL37ZV4
  name: ZIP RAR & 7Z
  identity_source: https://www.microsoft.com/bg-bg/p/zip-rar-7z/9pb13jl37zv4
  corroboration_source: https://displaycatalog.mp.microsoft.com/v7.0/products/9PB13JL37ZV4?market=BG&languages=en-US
  scope_note: The chart listing uses ZIP RAR & 7Z; this brief uses BreeZip for the same exact Store product
    ID. Endpoint indicators below are scoped to this package.
---

# BreeZip

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=BreeZip). An exact CPE for the BreeZip Store package was not verified; the NVD lookup timed out during this review, so a product CVE count cannot be established.

## Application brief

BreeZip is a GUI archive utility. The Microsoft Store listing claims browsing, extraction, and creation across ZIP, RAR, 7Z, TAR, Gzip, and related formats. Its archive parser touches untrusted downloaded files and attachments. This card is the BreeZip Store product 9PB13JL37ZV4, whose package identity is 3138AweZip.AweZip; it is not WinRAR, 7-Zip, or similarly named ZIP utilities. [Store listing](https://www.microsoft.com/bg-bg/p/zip-rar-7z/9pb13jl37zv4) (third-party distribution metadata); [publisher catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9PB13JL37ZV4?market=BG&languages=en-US) (third-party package metadata).

## Endpoint footprint

A 2025 FRST user diagnostic lists BreeZip.exe inside 3138AweZip.AweZip_ versioned Store packages and records the AppModel executable AweZip\BreeZip.exe. The log is an endpoint observation, not evidence that this archive utility caused the reported symptoms. [Endpoint source](https://www.bleepingcomputer.com/forums/t/808173/unknown-infection-%3B-breezip-awezip%3B-possbile-network-intruder/) (third-party observation). Hunt for `BreeZip.exe` only when the process path begins `C:\Program Files\WindowsApps\3138AweZip.AweZip_` and then confirm the complete family suffix `ffd303wmbhcjt`. The file name on its own is insufficient attribution.

## Operating system support

The reviewed product identity is the Windows Store listing [9PB13JL37ZV4](https://www.microsoft.com/bg-bg/p/zip-rar-7z/9pb13jl37zv4). This card does not claim macOS or Linux native binaries. Web or mobile use, where offered by the publisher, is a different presence question.

## Network telemetry

No product-exclusive service hostname or mandatory cloud flow was verified. Archive work may be local. The vendor website is a business reference, not a network presence detector. Review process-attributed connections only when triaging an installation or update event.

## Signing certificates

The Microsoft catalog records a package publisher and a PublisherCertificateName identity, but the reviewed endpoint evidence does not establish a human-readable signer for this executable or a certificate fingerprint. Verify the installed AppX and PE signatures before trusting a signer rule.

## Company and iconography

The Microsoft catalog labels the publisher BreeZip and lists 12 July 2018 as the original Store release date. No legal entity, company founding year, or country of incorporation was verified for this publisher. The Microsoft Store art and the vendor site are the product icon references; a similarly named third-party utility is not proof of this Store package.

## Analyst notes

Match the executable and the full 3138AweZip.AweZip_ family before counting the app. Confirm the package registration, installed version, signer, and whether the file actually executed; a leftover icon cache or prefetch artifact is historical evidence, not a current install.

## TPRM intake considerations

**Potential risk.** Archive files can carry malicious executables, scripts, macros, path traversal payloads, or sensitive exports. A utility with broad local file access can be used to package and move data. The reviewed diagnostic does not establish malicious behavior by BreeZip.

**Questions and evidence to request.** Ask which teams need archive creation, whether password-protected archives are permitted, how extracted content is scanned, whether DLP covers archive uploads, the approved update channel, data handling terms, signer verification, and how support requests are handled.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:38:04Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month threat-intelligence or security article was verified as specifically assessing this exact Store package. Similar product names, generic platform advisories, and diagnostic posts are not assigned as product incidents without scope confirmation.

## Sources

- [Store identity and product description](https://www.microsoft.com/bg-bg/p/zip-rar-7z/9pb13jl37zv4) (Third party)
- [Microsoft catalog package family and release date](https://displaycatalog.mp.microsoft.com/v7.0/products/9PB13JL37ZV4?market=BG&languages=en-US) (Third party)
- [Vendor site](https://www.breezip.com/) (First party)
- [FRST package and executable observation](https://www.bleepingcomputer.com/forums/t/808173/unknown-infection-%3B-breezip-awezip%3B-possbile-network-intruder/) (Third party)
- [NVD CPE lookup](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=BreeZip) (Third party)
