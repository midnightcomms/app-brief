---
title: AnLink
slug: anlink
category: utilities
summary: Windows desktop client for viewing and controlling an Android phone over USB or local WiFi.
vendor: EcoLink Technology Co., Ltd.
website: https://anl.ink/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:56:37Z'
supported_os:
- name: Windows
  scope: Microsoft Store desktop item 9NP036014JTG; the observed executable belongs to older ECOLINK.AnLink WindowsApps packages. The vendor also offers a separate direct installer.
  source: https://apps.microsoft.com/detail/9np036014jtg
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: AnLink.exe
    role: Main application executable observed under the exact Microsoft Store package family; a loose basename also occurs in direct installations.
    source: https://www.processchecker.com/file/AnLink.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\ECOLINK.AnLink_
    role: Version-independent prefix of the Store packages observed with AnLink.exe; verify current package and version locally.
    source: https://www.processchecker.com/file/AnLink.exe.html
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# AnLink

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AnLink). No exact NVD CPE for ECOLINK AnLink Android mirroring client was established; similarly named products are excluded.

## Application brief

[AnLink](https://anl.ink/) displays an Android phone in a Windows window and passes keyboard, mouse, touch, audio, and file-transfer interactions between the PC and the phone. The vendor describes USB debugging, QR-code WiFi pairing, multiple connected devices, screenshots, recording, scheduled backups, and optional AI-assisted phone control. The [Microsoft Store item 9NP036014JTG](https://apps.microsoft.com/detail/9np036014jtg) is the ranked Windows desktop product. The [vendor site](https://anl.ink/) also offers a direct installer; the Store and direct-install package locations must be distinguished.

## Operating system support

The [current product page](https://anl.ink/) specifies 64-bit Windows 10 or later and an Android phone with USB debugging enabled. The phone is the controlled device, not a separate AnLink desktop edition. The EULA contains generic operating-system examples, but the reviewed product page did not establish a supported macOS or Linux client.

## Endpoint footprint

An independent [installed-file inventory](https://www.processchecker.com/file/AnLink.exe.html) records `AnLink.exe` in the `ECOLINK.AnLink_` Microsoft Store package family for versions 3.5, 3.8, and 3.10. The same inventory lists roaming-profile and other direct-install locations with the identical basename. Generated Windows process hunts therefore require the Store package path prefix as well as the image name. The latest vendor download may have a different version and package layout; verify the installed package identity, receipt, image path, and version on the endpoint before attributing a hit to the ranked Store item.

## Network telemetry

The [vendor](https://anl.ink/) describes local WiFi pairing and USB operation. WiFi mirroring can produce traffic between the PC and the phone, while update checks and optional AI features may have different destinations. No stable, product-exclusive hostname or port was established for the Store build, so no network-only detector is published. Correlate network events with the guarded image, local device address, USB events, pairing activity, and user action.

## Signing certificates

The Store and third-party installed-file inventory identify the product and publisher, but neither supplies a current Authenticode leaf certificate subject, serial, or fingerprint for the Store image. The Store publisher field alone is not a certificate observation. Sample the installed package and executable signature before adding a signer-only hunt.

## Company and iconography

The [Microsoft Store listing](https://apps.microsoft.com/detail/9np036014jtg) identifies AnLink; [SourceForge's product listing](https://sourceforge.net/app/anlink/) and [AlternativeTo](https://alternativeto.net/software/anlink/about/) attribute the Android mirroring utility to **ECOLINK TECHNOLOGY CO., LTD.** AlternativeTo labels the publisher as Chinese, but the reviewed sources do not establish a company incorporation date or a legal-entity registry match. Search results for similarly named AnLink companies and blockchain platforms are separate entities. The product's phone-and-desktop branding helps an analyst recognize the UI but cannot authenticate an executable.

## Analyst notes

AnLink can read a phone's display and interact with apps and files through an approved pairing. A hit indicates a client image in an observed package family; it does not prove that a phone was connected, that files moved, or that AI control was enabled. Confirm the user's purpose, connected device, USB debugging state, WiFi session, and any backup or recording outputs.

## TPRM intake considerations

**Potential risk.** Screen mirroring, clipboard sharing, file transfer, recordings, and scheduled backups can copy sensitive mobile data onto a workstation. USB debugging and WiFi pairing may permit broad interaction with a connected phone. Optional AI control adds a separate data-access path when enabled.

**Questions and evidence to request.** Establish which phones and users are authorized, whether corporate mobile-management policy permits USB debugging, how WiFi pairing is protected, where backups and recordings are stored, how long they are retained, whether AI features are disabled or governed, which installer channel is approved, who validates package signatures and updates, and how access is removed at offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:55:58Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No verified AnLink Android mirroring client-specific malware or security research story from the past six months was established. Findings for similarly named hardware, corporate platforms, or Android components must not be transferred to this Windows client by name alone.

## Sources

- [AnLink product site](https://anl.ink/) (First party; features, current Windows requirements and installation channels)
- [AnLink Microsoft Store item](https://apps.microsoft.com/detail/9np036014jtg) (Third party; ranked Windows product identity)
- [AnLink installed-file observations](https://www.processchecker.com/file/AnLink.exe.html) (Third party; Store package family, executable, older versions, direct-install ambiguity)
- [AnLink SourceForge listing](https://sourceforge.net/app/anlink/) (Third party; publisher identity and product category)
- [AnLink AlternativeTo listing](https://alternativeto.net/software/anlink/about/) (Third party; publisher country attribution and product identity)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AnLink) (Third party; reviewed 2026-12-29 UTC)
