---
title: Shapr3D
slug: shapr3d
category: engineering
summary: Parametric 3D CAD client for product design, technical drawings, visualization, and cross-device collaboration.
vendor: Shapr3D
website: https://www.shapr3d.com/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:35:55Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store desktop item 9N4K9QFV4XFC, package family Shapr3D.Shapr3D_j403pzjkqtqbj; this brief's detector is scoped to that package.
  source: https://support.shapr3d.com/hc/en-us/articles/7859320619292-Download-Shapr3D
  source_party: first-party
- name: macOS
  scope: Official Mac application; its executable and bundle path are not asserted by this Windows Store detector.
  source: https://support.shapr3d.com/hc/en-us/articles/7859320619292-Download-Shapr3D
  source_party: first-party
- name: iPadOS
  scope: Official tablet client; outside this desktop endpoint footprint.
  source: https://support.shapr3d.com/hc/en-us/articles/7859320619292-Download-Shapr3D
  source_party: first-party
- name: visionOS
  scope: Official spatial client; outside this desktop endpoint footprint.
  source: https://support.shapr3d.com/hc/en-us/articles/7859320619292-Download-Shapr3D
  source_party: first-party
indicators:
  binaries:
  - value: Shapr3D.exe
    role: Main image in a versioned Windows Store package; require the exact publisher-family path guard.
    source: https://www.processchecker.com/file/Shapr3D.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Shapr3D.Shapr3D_*__j403pzjkqtqbj\Shapr3D.exe
    role: Version-tolerant selector for the observed Store executable, scoped to package publisher ID j403pzjkqtqbj.
    source: https://www.processchecker.com/file/Shapr3D.exe.html
    source_party: third-party
  - value: C:\Program Files\WindowsApps\Shapr3D.Shapr3D_5.70.2597.0_x64__j403pzjkqtqbj\Shapr3D.exe
    role: Older full executable observation; context only because version and architecture change.
    source: https://www.processchecker.com/file/Shapr3D.exe.html
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# Shapr3D

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Shapr3D). The reviewed exact-name NVD search returned no current Shapr3D application CPE; similarly named products or dependencies are excluded.

## Application brief

[Shapr3D](https://www.shapr3d.com/) is a CAD workspace for sketching, solid modeling, design history, visualization, 2D drawings, and exchange with manufacturing workflows through formats such as STEP and STL. Its product design files may encode confidential dimensions, assemblies, materials, and customer intellectual property. The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9N4K9QFV4XFC?market=US&languages=en-US) identifies Windows Store item **9N4K9QFV4XFC** and package family `Shapr3D.Shapr3D_j403pzjkqtqbj`.

## Operating system support

The [vendor download guide](https://support.shapr3d.com/hc/en-us/articles/7859320619292-Download-Shapr3D) lists Windows, macOS, iPadOS, and visionOS. Only the Windows Store package has process and path evidence in this card. A synced design on another device is not evidence that this Windows client is installed.

## Endpoint footprint

An [independent process inventory](https://www.processchecker.com/file/Shapr3D.exe.html) records `C:\Program Files\WindowsApps\Shapr3D.Shapr3D_5.70.2597.0_x64__j403pzjkqtqbj\Shapr3D.exe`. The package prefix and publisher ID match the current Store catalog. A [Shapr3D community support thread](https://discourse.shapr3d.com/t/where-are-the-program-files-located/24312) also confirms the Windows Store distribution stores the executable in WindowsApps. The generated hunt requires the image name plus the package-family path, with only the version/architecture segment variable. Inspect installed package full name and file version before attributing a hit; a vendor-downloaded build may have a different layout.

The macOS edition has a separate installation channel. A current Mac executable image and path were not established in this review, so the generated endpoint detections do not assert macOS presence.

## Network telemetry

Shapr3D supports account sign-in and cross-device project access, but no app-exclusive destination suitable for a presence rule was verified. Product websites, review links, or shared identity services are not installation proof. Pair any outbound traffic with the guarded process, account session, and project-sync activity.

## Signing certificates

The Microsoft catalog names **Shapr3D** as publisher; the process inventory identifies a package publisher ID. Neither is a sampled signing certificate. Record a current Authenticode signer subject, chain, and fingerprint from a managed Store installation before creating a signer detection.

## Company and iconography

[EBRD's Shapr3D investment profile](https://www.ebrd.com/home/work-with-us/projects/psd/53930.html) records a **2014** founding in **Hungary**. The vendor's [company history](https://www.shapr3d.com/content-library/brief-history-of-shapr3d) places its early development in Budapest. The product's stylized geometric blue mark appears on its official website and Store listing; artwork is useful for analyst orientation only.

## Analyst notes

Shapr3D can be legitimate on engineering and design endpoints. A process hit identifies a running packaged client, not the design that was opened, who owns it, or whether a share link was created. Review package/version, user, file access, collaboration settings, exports, and expected design role.

## TPRM intake considerations

**Potential risk.** CAD projects may expose regulated designs, prototypes, customer specifications, or manufacturing geometry. Cloud synchronization, exports, and shared reviews can move those assets beyond local access controls.

**Questions and evidence to request.** Clarify account ownership, SSO/MFA, project sharing and revocation, cloud storage region, encryption, deletion/export, subprocessors, license and offboarding process, supported update channel, incident notice, and controls over unmanaged devices. Determine which projects may be uploaded and whether designs can be downloaded from review links.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:28:12Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware or security story was verified as specifically assessing this Windows Store client.

## Sources

- [Microsoft catalog for 9N4K9QFV4XFC](https://displaycatalog.mp.microsoft.com/v7.0/products/9N4K9QFV4XFC?market=US&languages=en-US) (Third-party platform; exact Windows Store identity and package family; GET reviewed 2026-12-29 UTC)
- [Shapr3D download guide](https://support.shapr3d.com/hc/en-us/articles/7859320619292-Download-Shapr3D) (First party; supported OS and Store channel; GET reviewed 2026-12-29 UTC)
- [Versioned Shapr3D process inventory](https://www.processchecker.com/file/Shapr3D.exe.html) (Third party; full Store executable path; GET reviewed 2026-12-29 UTC)
- [Windows Store path support discussion](https://discourse.shapr3d.com/t/where-are-the-program-files-located/24312) (Third-party user observation on vendor forum; WindowsApps location; GET reviewed 2026-12-29 UTC)
- [Shapr3D company history](https://www.shapr3d.com/content-library/brief-history-of-shapr3d) (First party; Budapest and product history; GET reviewed 2026-12-29 UTC)
- [EBRD investment profile](https://www.ebrd.com/home/work-with-us/projects/psd/53930.html) (Third party; 2014 founding and country; GET reviewed 2026-12-29 UTC)
