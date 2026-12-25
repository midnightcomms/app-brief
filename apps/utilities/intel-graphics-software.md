---
title: Intel® Graphics Software
slug: intel-graphics-software
category: utilities
summary: Intel's Windows control application for graphics settings, driver updates, performance monitoring, and supported GPU tuning.
vendor: Intel Corporation
website: https://www.intel.com/content/www/us/en/products/details/discrete-gpus/arc/software/graphics-software.html
chart_aliases:
- source_type: windows
  source_id: 9P8K5G2MWW6Z
  name: Intel® Graphics Software
  identity_source: https://apps.microsoft.com/detail/9p8k5g2mww6z
  corroboration_source: https://community.intel.com/t/intel-graphics-software-26-32-2604-0-service-keeps-launching-intelgraphicssoftware-service-graphic/143933
  scope_note: A user-submitted Intel Community report binds the exact Store ID to AppUp.IntelArcSoftware_ and an installed service executable. Independent endpoint logs corroborate the service path and Intel signer. Driver-bundled copies may have a different path.
updated: '2026-12-25'
updated_utc: '2026-12-25T16:43:13Z'
supported_os:
- name: Windows
  scope: Intel Graphics Software on supported Windows 10 and 11 graphics systems; the guarded hunt covers the Microsoft Store AppUp.IntelArcSoftware package only.
  source: https://www.intel.com/content/www/us/en/support/articles/000100501/graphics.html
  source_party: first-party
indicators:
  binaries:
  - value: IntelGraphicsSoftware.Service.exe
    role: Background service executable observed in the exact Microsoft Store package family
    source: https://www.bleepingcomputer.com/forums/t/819392/post-infostealer-cleanup-concerns/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\AppUp.IntelArcSoftware_
    role: Version-independent Store package prefix observed with IntelGraphicsSoftware.Service.exe
    source: https://www.bleepingcomputer.com/forums/t/819392/post-infostealer-cleanup-concerns/
    source_party: third-party
  domains: []
  certificates: []
recent_research:
- title: Intel Graphics Advisory - 01513
  url: https://www.intel.com/content/www/us/en/security-center/advisory/intel-sa-01513.html
  published_utc: '2026-11-10'
  scope_note: Intel identifies vulnerabilities affecting some Intel Graphics Software versions; validate installed version and driver bundle.
windows_process_path_guard: true
---

# Intel® Graphics Software

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:intel:graphics_software:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Intel+Graphics+Software). The NVD dictionary has a versioned Intel Graphics Software application CPE. It is a product-family lead, not proof that the present Microsoft Store package or bundled libva component has the same affected version.

## Application brief

[Intel® Graphics Software](https://www.intel.com/content/www/us/en/products/details/discrete-gpus/arc/software/graphics-software.html) is Intel's Windows interface for graphics preferences, per-game settings, driver access, performance monitoring, and hardware-dependent tuning. [Intel's FAQ](https://www.intel.com/content/www/us/en/support/articles/000100501/graphics.html) distinguishes it from the older Arc Control and Graphics Command Center products and says it is delivered with supported graphics drivers. The ranked item is [Microsoft Store product 9P8K5G2MWW6Z](https://apps.microsoft.com/detail/9p8k5g2mww6z); the evidence below is for its MSIX package, not every driver-bundled edition.

## Operating system support

Intel lists **Windows 10 22H2 or later** and **Windows 11 22H2 or later** with compatible Xe or Arc graphics and a qualifying driver. No macOS or Linux edition of this Windows control application is claimed. The application and the underlying graphics driver are distinct inventory subjects.

## Endpoint footprint

A [2026 Intel Community case](https://community.intel.com/t/intel-graphics-software-26-32-2604-0-service-keeps-launching-intelgraphicssoftware-service-graphic/143933) submitted by a user pairs Store ID **9P8K5G2MWW6Z** with package `AppUp.IntelArcSoftware_26.32.2604.0_x64__8j3eq9eme6ctt` and says `IntelGraphicsSoftware.Service.exe` is present and running. A separate [endpoint inventory](https://www.bleepingcomputer.com/forums/t/819392/post-infostealer-cleanup-concerns/) records that service at `C:\Program Files\WindowsApps\appup.intelarcsoftware_26.32.2604.0_x64__8j3eq9eme6ctt\VFS\ProgramFilesX64\Intel\Intel Graphics Software\IntelGraphicsSoftware.Service.exe`. The guarded detector pairs the service image with the version-independent `AppUp.IntelArcSoftware_` package prefix. File-path matching on Windows is case-insensitive. The Intel Community report discusses repeated attempts to launch `IntelGraphicsSoftware.Service.Graphics.exe` **which it says is absent**; that absent name is excluded from indicators.

## Network telemetry

Intel's FAQ says an internet connection is required and describes driver updates and optional anonymous usage analytics, with an opt-out under Settings > Preferences > Analytics. Those functions may reach Intel or Store infrastructure, but the reviewed sources do not establish a fixed, app-specific hostname. A generic `intel.com` event is not installation proof. Pair network observations with package registration, process, version, and user action.

## Signing certificates

The independent [endpoint report](https://www.bleepingcomputer.com/forums/t/819392/post-infostealer-cleanup-concerns/) records **Intel Corporation** as the service executable's signer name. The user-submitted [Intel Community report](https://community.intel.com/t/intel-graphics-software-26-32-2604-0-service-keeps-launching-intelgraphicssoftware-service-graphic/143933) records MSIX manifest publisher `CN=EB51A5DA-0E72-4863-82E4-EA21C1F8DFE3`. That CN is a Store package identity and does not establish the installed EXE's leaf-certificate subject or fingerprint. Confirm both package and file signatures on the endpoint.

## Company and iconography

[Intel's history](https://www.intel.com/content/www/us/en/history/virtual-vault/articles/intels-founding.html) dates the company to **1968** in California, United States; Intel's [headquarters information](https://download.intel.com/newsroom/archive/2025/en-us-2023-06-08-intel-headquarters-images-photos-and-broll.pdf) places its global headquarters in Santa Clara. The [product page](https://www.intel.com/content/www/us/en/products/details/discrete-gpus/arc/software/graphics-software.html) and Store listing supply official iconography. A copied Intel logo or friendly name is not code-signing proof.

## Analyst notes

Intel's legitimate graphics service may run as a packaged background process without the UI open. The package-family guard reduces confusion with an OEM or direct driver installation under `C:\Program Files\Intel\Intel Graphics Software\`. Inspect service configuration, installed driver version, package registration, file signature, and image hash before treating a lookalike name as Intel software.

## TPRM intake considerations

**Potential risk.** Graphics tuning can change performance and stability; driver updates alter privileged graphics components. The app may collect optional usage analytics according to Intel. Store delivery and OEM driver bundles create multiple update channels. **Questions and evidence to request.** Confirm supported GPU/OS matrix, approved OEM versus Intel update channel, administrator rights needed for tuning or updates, analytics configuration, data handling, patch SLAs, driver rollback, signer verification, and how the organization inventories app and driver versions separately.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 2.** The publisher's linked advisories assign these CVE IDs in the 2026-06-25 through 2026-12-25 UTC publication window; checked 2026-12-25T16:29:28Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-57884](https://www.intel.com/content/www/us/en/security-center/advisory/intel-sa-01513.html) | 2026-11-10 | Uncontrolled search path for some Intel(R) Graphics Software before version 26.14.2303.1 within Ring 3: User Applications may allow an escalation of privilege. Unprivileged software adversary with an authenticated user combined with a high complexity attack may enable escalation of privilege. This result may potentially occur via local access when attack… [Vendor confirmation](https://www.intel.com/content/www/us/en/security-center/advisory/intel-sa-01513.html) | 5.4 (v4.0, MEDIUM) |
| [CVE-2026-33270](https://www.intel.com/content/www/us/en/security-center/advisory/intel-sa-01513.html) | 2026-11-10 | Improper input validation for some Intel(R) Graphics Software within Ring 3: User Applications may allow a denial of service. Unprivileged software adversary with an authenticated user combined with a low complexity attack may enable denial of service. This result may potentially occur via local access when attack requirements are not present without… [Vendor confirmation](https://www.intel.com/content/www/us/en/security-center/advisory/intel-sa-01513.html) | 6.8 (v4.0, MEDIUM) |

## Threat intelligence and security research

- [Intel Graphics Advisory - 01513](https://www.intel.com/content/www/us/en/security-center/advisory/intel-sa-01513.html) — Intel, 2026-11-10. Product-specific vulnerability and affected-version guidance.

## Sources

- [Intel Graphics Software product page](https://www.intel.com/content/www/us/en/products/details/discrete-gpus/arc/software/graphics-software.html) (First party; functions and icon)
- [Intel Graphics Software FAQ](https://www.intel.com/content/www/us/en/support/articles/000100501/graphics.html) (First party; OS requirements, delivery and analytics)
- [Microsoft Store item 9P8K5G2MWW6Z](https://apps.microsoft.com/detail/9p8k5g2mww6z) (Store metadata; exact ranked identity)
- [Intel Community installed MSIX report](https://community.intel.com/t/intel-graphics-software-26-32-2604-0-service-keeps-launching-intelgraphicssoftware-service-graphic/143933) (Third party, user-submitted; exact Store ID and package family)
- [Independent endpoint inventory](https://www.bleepingcomputer.com/forums/t/819392/post-infostealer-cleanup-concerns/) (Third party, user-submitted; service path and signer)
- [Intel advisory INTEL-SA-01513](https://www.intel.com/content/www/us/en/security-center/advisory/intel-sa-01513.html) (First party; CVEs and affected versions)
- [Intel founding history](https://www.intel.com/content/www/us/en/history/virtual-vault/articles/intels-founding.html) (First party)
- [Intel headquarters information](https://download.intel.com/newsroom/archive/2025/en-us-2023-06-08-intel-headquarters-images-photos-and-broll.pdf) (First party)
