---
title: AutoHotkey v2 Store Edition
slug: autohotkey-v2-store-edition
category: development
summary: Community-packaged Windows scripting runtime with AutoHotkey v1 and v2 interpreters, script associations, and execution aliases.
vendor: Descolada
website: https://github.com/Descolada/AutoHotkey-v2-Store-Edition
chart_aliases:
- source_type: windows
  source_id: 9PLQFDG8HH9D
  name: AutoHotkey v2 Store Edition
  identity_source: https://www.microsoft.com/en-us/p/autohotkey-v2-store-edition/9plqfdg8hh9d
  corroboration_source: https://github.com/Descolada/AutoHotkey-v2-Store-Edition/blob/main/AutoHotkey-MSIX-base/AppxManifest.xml
  scope_note: Microsoft catalog package identity matches the Descolada MSIX manifest and Windows.Desktop target. Executable paths come from the repository manifest, whose checked-in version is older than the current catalog revision; verify installed package files and signatures locally.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store item 9PLQFDG8HH9D, package family 53721Descolada.AutoHotkeyv2StoreEdition_m6g97a4f38wd4; native AutoHotkey downloads are separate channels.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9PLQFDG8HH9D?market=US&languages=en-US
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: AutoHotkey.exe
    role: Store edition Dash and script launcher from publisher MSIX manifest
    source: https://github.com/Descolada/AutoHotkey-v2-Store-Edition/blob/main/AutoHotkey-MSIX-base/AppxManifest.xml
    source_party: first-party
  - value: AutoHotkeyV2.exe
    role: Store edition v2 interpreter entry point from publisher MSIX manifest
    source: https://github.com/Descolada/AutoHotkey-v2-Store-Edition/blob/main/AutoHotkey-MSIX-base/AppxManifest.xml
    source_party: first-party
  - value: AutoHotkeyV1.exe
    role: Bundled v1 interpreter entry point from publisher MSIX manifest
    source: https://github.com/Descolada/AutoHotkey-v2-Store-Edition/blob/main/AutoHotkey-MSIX-base/AppxManifest.xml
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\53721Descolada.AutoHotkeyv2StoreEdition_*\VFS\ProgramFilesX64\AutoHotkey\v2\AutoHotkey.exe
    role: Store package image path derived from exact catalog family and publisher manifest
    source: https://github.com/Descolada/AutoHotkey-v2-Store-Edition/blob/main/AutoHotkey-MSIX-base/AppxManifest.xml
    source_party: first-party
  - value: C:\Program Files\WindowsApps\53721Descolada.AutoHotkeyv2StoreEdition_*\VFS\ProgramFilesX64\AutoHotkey\v2\AutoHotkeyV2.exe
    role: Store package v2 interpreter image path derived from exact catalog family and manifest
    source: https://github.com/Descolada/AutoHotkey-v2-Store-Edition/blob/main/AutoHotkey-MSIX-base/AppxManifest.xml
    source_party: first-party
  - value: C:\Program Files\WindowsApps\53721Descolada.AutoHotkeyv2StoreEdition_*\VFS\ProgramFilesX64\AutoHotkey\AutoHotkeyV1.exe
    role: Store package v1 interpreter image path derived from exact catalog family and manifest
    source: https://github.com/Descolada/AutoHotkey-v2-Store-Edition/blob/main/AutoHotkey-MSIX-base/AppxManifest.xml
    source_party: first-party
  domains: []
  certificates: []
recent_research: []
---

# AutoHotkey v2 Store Edition

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AutoHotkey+v2+Store+Edition). NVD search did not establish an exact CPE for the reviewed AutoHotkey v2 Store Edition product. Similar names and other editions are excluded.

## Application brief

[Descolada's Store edition](https://github.com/Descolada/AutoHotkey-v2-Store-Edition) packages AutoHotkey v1 and v2 for Windows as an MSIX app. It adds a Dash launcher, `.ahk` file associations, and execution aliases. The [publisher README](https://github.com/Descolada/AutoHotkey-v2-Store-Edition/blob/main/README.md) explains that the Store edition uses package virtualization and differs from a native AutoHotkey installation. The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9PLQFDG8HH9D?market=US&languages=en-US) maps item `9PLQFDG8HH9D` to `53721Descolada.AutoHotkeyv2StoreEdition_m6g97a4f38wd4`, matching the publisher's [MSIX manifest](https://github.com/Descolada/AutoHotkey-v2-Store-Edition/blob/main/AutoHotkey-MSIX-base/AppxManifest.xml). The Store publisher is Descolada; the catalog's reference to Chris Mallet and others describes AutoHotkey development and does not make this the official AutoHotkey Foundation distribution.

## Operating system support

The [MSIX manifest](https://github.com/Descolada/AutoHotkey-v2-Store-Edition/blob/main/AutoHotkey-MSIX-base/AppxManifest.xml) targets `Windows.Desktop` on x64. This chart item is the Windows Store edition. The upstream AutoHotkey runtime is Windows-focused, and there is no macOS or Linux package for this exact Store identity.

## Endpoint footprint

The publisher's [manifest](https://github.com/Descolada/AutoHotkey-v2-Store-Edition/blob/main/AutoHotkey-MSIX-base/AppxManifest.xml) declares `AutoHotkey.exe`, `AutoHotkeyV2.exe`, and `AutoHotkeyV1.exe` as three full-trust executable entry points. Their manifest-relative locations are `VFS\ProgramFilesX64\AutoHotkey\v2\AutoHotkey.exe`, `VFS\ProgramFilesX64\AutoHotkey\v2\AutoHotkeyV2.exe`, and `VFS\ProgramFilesX64\AutoHotkey\AutoHotkeyV1.exe`. Combined with the catalog package family, these yield the guarded `C:\Program Files\WindowsApps\53721Descolada.AutoHotkeyv2StoreEdition_*\...` paths above. The [publisher README](https://github.com/Descolada/AutoHotkey-v2-Store-Edition/blob/main/README.md) also explains per-user aliases in `%LOCALAPPDATA%\Microsoft\WindowsApps` and virtualized `C:\Program Files\AutoHotkey`. The checked-in manifest is a packaging blueprint rather than an installed-file scan; confirm the current Store version's actual paths, package family, command line, and signer when investigating.

## Network telemetry

Scripted HTTP requests can target arbitrary destinations chosen by the script author. No stable product-exclusive destination or protocol was verified. Attribute network events to the guarded interpreter path and inspect script provenance, arguments, parent process, and destination purpose. A connection to the AutoHotkey website is not evidence of this Store installation.

## Signing certificates

The Microsoft catalog gives package publisher identity `CN=DB1E1D5E-14D7-4171-BEBB-84EAB88BC464`, and the publisher manifest labels that string for release packaging. It is **not** a sampled Authenticode leaf for any installed executable. Verify the installed MSIX signature and interpreter signatures independently before creating signer rules.

## Company and iconography

The Store publisher and packaging repository identify **Descolada** as the maintainer of this edition. No reliable incorporation year, legal company name, or country of origin was established for that identity. AutoHotkey's original runtime authorship is separate from this Store publisher. The [manifest assets](https://github.com/Descolada/AutoHotkey-v2-Store-Edition/tree/main/AutoHotkey-MSIX-base/Assets) include AutoHotkey-themed tile logos, which are visual context and not proof of an authentic package.

## Analyst notes

AutoHotkey can automate input, launch child processes, read files, and run user-authored scripts. Treat an interpreter process as a capability lead; review the `.ahk` script, execution alias, user, parent chain, and package signature before judging purpose. Because the Store bundle includes v1 as well as v2, a v1 image should not be treated as a separate chart product.

## TPRM intake considerations

**Potential risk.** Scripts may access sensitive data or automate privileged applications, and packaging by a community maintainer creates a distinct update and supply-chain relationship from upstream AutoHotkey. Full-trust execution and file associations expand the impact of a malicious or unreviewed script.

**Questions and evidence to request.** Establish an approved script repository, code review, signed package and update validation, interpreter version policy, privilege restrictions, execution logging, incident response, maintainer identity, support channel, and offboarding. Ask whether enterprise policy permits both bundled interpreter generations.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:34:06Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific, dated security or malware report for this exact Store package was verified in the past six months. General misuse of AutoHotkey scripts is not evidence that this package is malicious.

## Sources

- [Microsoft Store catalog for exact item and family](https://displaycatalog.mp.microsoft.com/v7.0/products/9PLQFDG8HH9D?market=US&languages=en-US) (Third party; Store package scope; reviewed 2026-12-28 UTC)
- [Descolada Store-edition repository and product description](https://github.com/Descolada/AutoHotkey-v2-Store-Edition) (First party for this package; reviewed 2026-12-28 UTC)
- [Publisher's MSIX manifest with executable images and Windows target](https://github.com/Descolada/AutoHotkey-v2-Store-Edition/blob/main/AutoHotkey-MSIX-base/AppxManifest.xml) (First party; package blueprint scope; reviewed 2026-12-28 UTC)
- [Publisher's alias and virtualization notes](https://github.com/Descolada/AutoHotkey-v2-Store-Edition/blob/main/README.md) (First party; reviewed 2026-12-28 UTC)
