---
title: Monitorian
slug: monitorian
category: utilities
summary: Windows brightness and contrast control for internal and external displays using supported monitor
  interfaces.
vendor: emoacht
website: https://github.com/emoacht/Monitorian
chart_aliases:
- source_type: windows
  source_id: 9NW33J738BL0
  name: Monitorian
  identity_source: https://www.microsoft.com/en-us/p/monitorian/9nw33j738bl0
  corroboration_source: https://github.com/emoacht/Monitorian
  scope_note: Exact Windows Microsoft Store Monitorian package, family 10186emoacht.Monitorian_0q7myvhtpbc7w;
    independently distributed MSI and unpackaged copies are separate channels.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store package on Windows 10 version 1607 or later; the developer also offers an MSI for
    older Windows versions, which is outside this Store selector.
  source: https://github.com/emoacht/Monitorian
  source_party: first-party
indicators:
  binaries:
  - value: Monitorian.exe
    role: Store-linked Monitorian application executable; require exact package image root to distinguish an
      MSI or copied file
    source: https://github.com/emoacht/Monitorian
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\10186emoacht.Monitorian_*__0q7myvhtpbc7w
    role: Default installed MSIX package image root derived from exact Store package family and MSIX package-volume
      rules; package version, architecture and volume may vary
    source: https://displaycatalog.mp.microsoft.com/v7.0/products/9NW33J738BL0?market=US&languages=en-US
    source_party: third-party
  - value: C:\Users\<user>\AppData\Local\Microsoft\WindowsApps\Monitorian.exe
    role: Publisher-documented Store execution alias; reparse point and launch context, not actual process
      image
    source: https://github.com/emoacht/Monitorian
    source_party: first-party
    detect: false
  - value: C:\Users\<user>\AppData\Local\Monitorian
    role: Publisher-documented configuration root for portable or MSI extraction; not proven for the Store
      package
    source: https://github.com/emoacht/Monitorian
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# Monitorian

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Monitorian). NVD search did not establish an exact CPE for the reviewed Monitorian product. Similar names and other editions are excluded.

## Application brief

[Monitorian’s developer repository](https://github.com/emoacht/Monitorian) describes a desktop tray utility for changing brightness of multiple monitors individually or together. For external displays it depends on monitor DDC/CI support; it can also expose contrast, color-temperature preset, and input-source controls on compatible hardware. The repository links directly to the [exact Microsoft Store product](https://www.microsoft.com/en-us/p/monitorian/9nw33j738bl0) and distinguishes that channel from a separate MSI. The Store edition has optional subscription features. Monitorian runs in the signed-in user’s interactive session; it is not an RMM agent or general remote control service.

## Operating system support

The reviewed ranked package targets **Windows desktop**. The [developer requirements](https://github.com/emoacht/Monitorian) say the Store channel needs Windows 10 version 1607 or later; an MSI supports older Windows versions. No macOS or Linux client is established for this application.

## Endpoint footprint

The [catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9NW33J738BL0?market=US&languages=en-US) identifies `10186emoacht.Monitorian_0q7myvhtpbc7w` as the exact Store package family, while the [developer README](https://github.com/emoacht/Monitorian) documents `Monitorian.exe` as the Store execution alias. Microsoft’s [MSIX installation guide](https://learn.microsoft.com/en-us/windows/msix/desktop/desktop-to-uwp-behind-the-scenes) explains that package images default to `C:\Program Files\WindowsApps\<package_full_name>`; the version-tolerant detector combines that package family with the executable name. Other package volumes are possible. Confirm installed package identity and real process `FolderPath`, because the per-user `WindowsApps\Monitorian.exe` alias is a launcher reparse point and does not itself prove the image path. The developer’s `AppData\Local\Monitorian` settings directory applies to separately placed executable files and is context only for this Store review.

## Network telemetry

The core monitor-control function uses local Windows and display interfaces; the reviewed documentation does not establish a stable product hostname required for installation or ordinary display adjustment. Store purchase or update traffic is shared platform activity. Network destinations, if seen, should be interpreted with process image, package family, subscription feature, and user action rather than used alone as a presence detector.

## Signing certificates

The [catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NW33J738BL0?market=US&languages=en-US) reports package publisher certificate name `CN=5F9BAA2D-0994-4087-8DE9-3ED74FD92B0C` and publisher display name `emoacht`. The opaque CN is package metadata, not a human-readable verified executable signer or a reviewed leaf certificate. Leaf issuer, serial, validity, and fingerprint were not established; inspect the installed package and executable signature if required.

## Company and iconography

The [developer repository](https://github.com/emoacht/Monitorian) and [Store listing](https://www.microsoft.com/en-us/p/monitorian/9nw33j738bl0) attribute Monitorian to the developer handle **emoacht**. No incorporated company, founding year, or country of origin was independently established for that handle; the repository’s initial or update dates would not establish a company founding year. The Store listing and README use a display/brightness themed icon. Treat that visual mark as a human recognition aid, not a detector or proof of publisher control.

## Analyst notes

Use `9NW33J738BL0`, package family, actual image path, and user session to distinguish the Store variant. A plain `Monitorian.exe` hit may be an MSI or copied build. Display configuration changes do not imply unauthorized access; investigate the user and operation before assigning a security meaning.

## TPRM intake considerations

**Potential risk.** The utility can alter display settings and query connected monitor identifiers. Its optional Store subscription introduces purchase and account considerations. A developer-hosted MSI and Store build have different update and installation trust paths, so approval should specify the intended channel.

**Questions and evidence to request.** Who may install it, which monitors and DDC/CI features are in scope, and are display identifiers or settings exported? Ask for publisher identity, software bill of materials or dependency policy, data handling, subscription terms, update ownership, support and vulnerability reporting process. Verify the package signer and deployed version in endpoint inventory.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:15:54Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No scoped six-month threat-intelligence or malware story was established for this exact Store package during this review. A name match or generic display-driver issue is not evidence about Monitorian.

## Sources

- [Exact Store listing](https://www.microsoft.com/en-us/p/monitorian/9nw33j738bl0) (Store platform; ranked identity and icon; reviewed 2026-12-28T16:13:24Z)
- [Exact Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9NW33J738BL0?market=US&languages=en-US) (Store platform; package family, publisher certificate name, Windows desktop target; reviewed 2026-12-28T16:13:24Z)
- [Developer repository and usage guide](https://github.com/emoacht/Monitorian) (First party; functionality, Store ID, Windows requirements, executable alias, alternate MSI and settings caveat; reviewed 2026-12-28T16:13:24Z)
- [Microsoft MSIX installation behavior](https://learn.microsoft.com/en-us/windows/msix/desktop/desktop-to-uwp-behind-the-scenes) (First party platform documentation; default package image root and alternate-volume caveat; reviewed 2026-12-28T16:13:24Z)
