---
title: fre:ac - free audio converter
slug: freac
category: music
summary: Open-source audio converter and CD ripper with desktop builds and an optional Microsoft Store edition.
vendor: fre:ac project
website: https://www.freac.org/
chart_aliases:
- source_type: windows
  source_id: 9P1XD8ZQJ7JD
  name: fre:ac - free audio converter
  identity_source: https://www.microsoft.com/en-us/p/fre-ac-free-audio-converter/9p1xd8zqj7jd
  corroboration_source: https://github.com/enzo1982/freac/blob/master/Readme.md
  scope_note: First-party README links exact Store ID and names freac.exe; current Microsoft catalog supplies the Store package family. The package-family data path is derived from Microsoft's Windows app-data convention, not an observed fre:ac file sample.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store item 9P1XD8ZQJ7JD; direct installer and ZIP distributions have different folders.
  source: https://github.com/enzo1982/freac/blob/master/Readme.md
  source_party: first-party
- name: macOS
  scope: Separate project desktop distribution; no Mac executable/path detector reviewed for this Windows Store card.
  source: https://github.com/enzo1982/freac/blob/master/Readme.md
  source_party: first-party
- name: Linux
  scope: Separate project desktop distribution; no Linux executable/path detector reviewed for this Windows Store card.
  source: https://github.com/enzo1982/freac/blob/master/Readme.md
  source_party: first-party
indicators:
  binaries:
  - value: freac.exe
    role: First-party documented Windows GUI image; combine with exact Store package family to attribute this chart item
    source: https://github.com/enzo1982/freac/blob/master/Readme.md
    source_party: first-party
  paths:
  - value: C:\Users\*\AppData\Local\Packages\17479thefreacproject.freac-freeaudioconverter_b4f9ysynd7xvm\
    role: Version-independent per-user Store package data root derived from current catalog family and Windows package convention
    source: https://displaycatalog.mp.microsoft.com/v7.0/products/9P1XD8ZQJ7JD?market=US&languages=en-US
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# fre:ac - free audio converter

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=fre%3Aac). NVD search did not establish an exact CPE for the reviewed fre:ac - free audio converter product. Similar names and other editions are excluded.

## Application brief

[fre:ac](https://www.freac.org/) converts audio files among common formats and rips CDs with metadata lookup. The [first-party README](https://github.com/enzo1982/freac/blob/master/Readme.md) lists the Windows GUI binary `freac.exe` and links exact [Microsoft Store item 9P1XD8ZQJ7JD](https://apps.microsoft.com/store/detail/freac-free-audio-converter/9P1XD8ZQJ7JD). The project says the Store edition has the regular GUI feature set but omits the `freaccmd` command-line interface, so `freaccmd.exe` is not used as a Store detector.

## Operating system support

The [project README](https://github.com/enzo1982/freac/blob/master/Readme.md) describes Windows, macOS, and Linux builds. The ranked identity here is a Windows Store desktop package. Mac and Linux distributions are separate installation channels; this card does not assert their current executable names or folders.

## Endpoint footprint

The [first-party README](https://github.com/enzo1982/freac/blob/master/Readme.md) instructs Windows users to run `freac.exe` and directly links the Store version. The [Microsoft product catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P1XD8ZQJ7JD?market=US&languages=en-US) identifies package family `17479thefreacproject.freac-freeaudioconverter_b4f9ysynd7xvm`. [Microsoft's app-data documentation](https://learn.microsoft.com/en-us/windows/uwp/get-started/fileio-learning-track) describes `C:\Users\<user>\AppData\Local\Packages\<package identifier>\` for Store packages; combining those facts yields the path prefix in front matter. This is a package-family derivation and file-activity lead, not a sampled Store image path. `freac.exe` also occurs in direct installs, so check package identity and signed path locally.

The separately distributed macOS edition has no reviewed process and installed image path in this package-scoped brief.

## Network telemetry

Optional metadata lookup and update checks may produce network traffic; no stable product-exclusive destination was verified. The Store and standalone update channels differ. A generic CD metadata service or Microsoft Store connection does not prove fre:ac installation.

## Signing certificates

The Store catalog's package publisher field is not an observed Authenticode certificate. No installed `freac.exe` leaf subject or fingerprint was verified. Check the file signature and package family on a representative endpoint before enabling signer rules.

## Company and iconography

The [fre:ac project repository](https://github.com/enzo1982/freac) identifies an open-source project associated with Robert Kausch, but this review did not establish an incorporated publisher's founding year or country. The [product site](https://www.freac.org/) displays its blue-and-orange waveform icon. That icon is branding, not a package-authenticity signal.

## Analyst notes

Bulk audio conversion and CD extraction can create substantial local file churn. Distinguish expected media workflow from unexpected software installation by checking the input files, output locations, process ancestry, Store package family, and user request. Do not confuse direct-installer `freaccmd.exe` with the charted Store edition, where the CLI is omitted.

## TPRM intake considerations

**Potential risk.** The app processes untrusted media and may contact external metadata providers. Local recordings or licensed audio can contain sensitive or restricted content.

**Questions and evidence to request.** Establish approved use, source and license of media, codec update ownership, metadata lookup destinations, data retention, Store update controls, executable signing, vulnerability response, and removal procedure. Confirm whether the GUI is allowed to access network services in the intended environment.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:17:58Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story published in the six months before this review was verified for the exact fre:ac Store package.

## Sources

- [First-party README linking exact Store ID and executable](https://github.com/enzo1982/freac/blob/master/Readme.md) (First party; reviewed 2026-12-28 UTC)
- [First-party fre:ac project and icon](https://www.freac.org/) (First party; reviewed 2026-12-28 UTC)
- [Microsoft product catalog package family](https://displaycatalog.mp.microsoft.com/v7.0/products/9P1XD8ZQJ7JD?market=US&languages=en-US) (Third party; exact Store package; reviewed 2026-12-28 UTC)
- [Microsoft Store package data convention](https://learn.microsoft.com/en-us/windows/uwp/get-started/fileio-learning-track) (Third party; path derivation; reviewed 2026-12-28 UTC)
