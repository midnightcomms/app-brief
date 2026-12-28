---
title: Sigma File Manager
slug: sigma-file-manager
category: utilities
summary: Open-source desktop file manager with search, local and network file operations, extensions, and optional LAN sharing.
vendor: Aleksey Hoffman
website: https://github.com/aleksey-hoffman/sigma-file-manager
chart_aliases:
- source_type: windows
  source_id: 9N7W62ND0NF9
  name: Sigma File Manager
  identity_source: https://www.microsoft.com/hu-hu/p/sigma-file-manager/9n7w62nd0nf9
  corroboration_source: https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/README.md
  scope_note: The repository's download table links this exact Store ID. The reviewed path is the MSIX package family, not the separate signed installer or portable build; confirm the current installed package version and executable.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:14:52Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store product 9N7W62ND0NF9 built as a full-trust MSIX; other signed, portable, and WinGet channels have different install paths.
  source: https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/README.md
  source_party: first-party
- name: macOS
  scope: Experimental upstream DMG for Apple Silicon and Intel; this brief does not claim an observed Mac process or installation path.
  source: https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/README.md
  source_party: first-party
- name: Linux
  scope: Upstream AppImage, Flatpak, and Snap distribution; these are separate packages from the reviewed Windows Store MSIX.
  source: https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/README.md
  source_party: first-party
indicators:
  binaries:
  - value: sigma-file-manager.exe
    role: Main executable in the project's Microsoft Store MSIX bundle configuration; pair with the Store package prefix.
    source: https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/src-tauri/gen/windows/bundle.config.json
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\6609AlekseyHoffman.SigmaFileManager_
    role: Version-independent Store MSIX package prefix; independently observed as an installed package family, with executable name from the project MSIX configuration.
    source: https://forum.sordum.net/viewtopic.php?t=228345
    source_party: third-party
  domains: []
  certificates: []
recent_research:
- title: CVE-2026-111936 — Sigma File Manager SSRF via extension download commands
  url: https://avd.aquasec.com/nvd/2026/cve-2026-111936/
  published_utc: '2026-10-19'
  scope_note: Product-specific vulnerability report for versions through 2.2.0; a malicious extension or catalog entry could request internal addresses. Check the installed version and vendor fix before determining exposure.
---

# Sigma File Manager

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Sigma+File+Manager). No exact NVD product CPE found for Sigma File Manager; do not import unrelated Sigma products.

## Application brief

[Sigma File Manager](https://github.com/aleksey-hoffman/sigma-file-manager) is an open-source file explorer for local drives and network locations. Its search indexes file metadata, and it can replace common Explorer actions on Windows. The current project describes file operations, clipboard history and command shortcuts, an extension marketplace, LAN file sharing, SMB access, and optional SSHFS/NFS access on Unix-like systems. Those capabilities mean it can both read sensitive local content and move it through configured network locations. The [first-party download table](https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/README.md) links Microsoft Store product `9N7W62ND0NF9` alongside separate Windows installers, portable builds, Linux packages, and experimental macOS DMGs. The Store entry is the chart identity reviewed here.

## Operating system support

The project publishes builds for **Windows, Linux, and macOS**. The Windows indicator below is limited to the Microsoft Store MSIX. Linux AppImage, Flatpak, and Snap launches can use different image paths and package identities; macOS DMG support is described as experimental and its executable path was not independently established. No Linux or macOS process or folder claim is promoted from the Windows Store evidence.

## Endpoint footprint

The project's [MSIX bundle configuration](https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/src-tauri/gen/windows/bundle.config.json) declares package identity `6609AlekseyHoffman.SigmaFileManager` and executable `sigma-file-manager.exe`. A [third-party Windows package inventory](https://forum.sordum.net/viewtopic.php?t=228345) independently records installed package family `6609AlekseyHoffman.SigmaFileManager_1.7.0.0_x64__3yjvzj1s1mye4`. The detection joins the executable with the version-independent `C:\Program Files\WindowsApps\6609AlekseyHoffman.SigmaFileManager_` prefix. This is a package-scope hunt, not a claim that every currently distributed version has the historical 1.7.0.0 suffix. Validate package family, signed identity, path, and version together on a real endpoint. A standalone filename also occurs in non-Store distribution channels.

The [project's portable build guidance](https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/README.md) describes an adjacent `sigma-file-manager-data` folder for portable local state. It is context for an analyst and is not a Store installation indicator. The Windows MSIX image path establishes installation or launch context; it does not show which files a user opened or copied.

The separately distributed macOS edition has no reviewed process and installed image path in this package-scoped brief.

## Network telemetry

The [feature inventory](https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/README.md) includes SMB network locations, optional LAN sharing and streaming, FTP access, and extension downloads; on Linux and macOS it also describes SSHFS/NFS. The [privacy statement](https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/PRIVACY_POLICY.md) says personal data is processed locally and network transfer is user-directed. No stable, product-exclusive destination has been verified for installation detection. Correlate outbound connections, SMB/FTP peers, and extension activity with `sigma-file-manager.exe`, destination ownership, user action, and the installed version rather than treating generic GitHub or LAN traffic as a Sigma indicator.

## Signing certificates

The project's [README](https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/README.md) credits **SignPath Foundation** for a certificate used on signed Windows installer releases. That statement does not establish the leaf signer, serial, thumbprint, or package signature for the Microsoft Store MSIX. The MSIX [bundle configuration](https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/src-tauri/gen/windows/bundle.config.json) contains a placeholder publisher and no committed signing PFX; the [Store workflow](https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/.github/workflows/msix.yml) injects publisher and signing values from protected build settings. Record the installed Store package publisher and verify its actual signature before adding a signer-only detection.

## Company and iconography

The repository identifies **Aleksey Hoffman** as the designer, developer, and maintainer. No incorporated publisher entity, company founding year, or country of origin is established from the reviewed product sources; the repository's creation date would describe a project, not a company. The official [icon files](https://github.com/aleksey-hoffman/sigma-file-manager/tree/main/src-tauri/icons) and [Microsoft Store entry](https://apps.microsoft.com/detail/9n7w62nd0nf9) provide product-specific iconography references. Confirm the legal contracting party independently for procurement.

## Analyst notes

Use the package family and image path to distinguish the reviewed Store build from a portable or signed NSIS installation. The project [security policy](https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/SECURITY.md) says fixes target the latest release; older releases do not receive backports. Version and extension inventory are material when investigating [CVE-2026-111936](https://nvd.nist.gov/vuln/detail/CVE-2026-111936). A file manager launch is an application presence lead, not evidence of unauthorized file access or exfiltration.

## TPRM intake considerations

**Potential risk.** Broad local file access, shell integration, network shares, LAN export, and extensions can place sensitive documents in additional processes or destinations. An extension catalog is also a software supply-chain surface. The recent extension download SSRF report makes version and update policy especially relevant. The project describes itself as maintained by one person; support capacity and service commitments need direct review.

**Questions and evidence to request.** Identify approved data types, file and network share permissions, LAN/FTP sharing controls, extension allowlisting and update sources, logging, auto-update behavior, package signer, vulnerability response process, and version retention. Ask whether portable and Store editions are both permitted, how extension provenance is verified, and how a device owner can disable sharing or remove credentials, index data, and extensions during offboarding. Confirm contract entity, support contact, and data processing claims for the version deployed.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-28 through 2026-12-28 UTC and mention this product explicitly; checked 2026-12-28T16:13:13Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-111936](https://nvd.nist.gov/vuln/detail/CVE-2026-111936) | 2026-10-19 | Sigma File Manager through 2.2.0 has SSRF in extension-download URL validation, allowing crafted extension requests to reach internal addresses. | 5.3 (v4.0, MEDIUM) |

## Threat intelligence and security research

[CVE-2026-111936 — Sigma File Manager SSRF via extension download commands](https://avd.aquasec.com/nvd/2026/cve-2026-111936/) (2026-10-19) describes a malicious extension or catalog entry directing a download to internal addresses. The record does not establish exploitation in this tenant, and the affected version range must be checked against the actual Store package. No separate six-month malware campaign report was verified for this product.

## Sources

- [Project repository, capabilities, Store link, platform distribution, and signing statement](https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/README.md) (First party)
- [Microsoft Store MSIX bundle configuration](https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/src-tauri/gen/windows/bundle.config.json) (First party)
- [Store packaging workflow](https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/.github/workflows/msix.yml) (First party)
- [Installed Windows package family inventory](https://forum.sordum.net/viewtopic.php?t=228345) (Third party)
- [Project privacy statement](https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/PRIVACY_POLICY.md) (First party)
- [Project security policy](https://github.com/aleksey-hoffman/sigma-file-manager/blob/main/SECURITY.md) (First party)
- [Official icon source](https://github.com/aleksey-hoffman/sigma-file-manager/tree/main/src-tauri/icons) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Sigma%20File%20Manager) (Third party)
- [NVD CVE-2026-111936](https://nvd.nist.gov/vuln/detail/CVE-2026-111936) (Third party)
- [Aqua Security vulnerability entry](https://avd.aquasec.com/nvd/2026/cve-2026-111936/) (Third party)
