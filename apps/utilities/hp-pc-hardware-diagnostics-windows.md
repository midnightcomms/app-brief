---
title: HP PC Hardware Diagnostics Windows
slug: hp-pc-hardware-diagnostics-windows
category: utilities
summary: HP Windows hardware testing utility for storage, memory, battery, and other device diagnostics.
vendor: HP Inc.
website: https://support.hp.com/us-en/help/hp-pc-hardware-diagnostics
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store desktop product 9P4PNDG7L782 and separately distributed HP SoftPaq Windows builds; endpoint path is specific to observed Store packages.
  source: https://www.microsoft.com/en-us/p/hp-pc-hardware-diagnostics-windows/9p4pndg7l782
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: HpHwDiag.exe
    role: Main executable observed in the exact HP PC Hardware Diagnostics Windows Store package family
    source: https://www.bleepingcomputer.com/forums/t/806701/looking-for-a-system-checkup-after-having-un-aexe-on-laptop/page-2
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\AD2F1837.HPPCHardwareDiagnosticsWindows_
    role: Versioned Microsoft Store package root observed with HpHwDiag.exe; verify publisher suffix v10z8vjag6ke6
    source: https://www.bleepingcomputer.com/forums/t/819861/obsessive-creep-may-very-well-be-spying-on-my-online-activities-right-now/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# HP PC Hardware Diagnostics Windows

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:hp:pc_hardware_diagnostics:-:*:*:*:*:windows:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HP+PC+Hardware+Diagnostics+Windows). NVD identifies the Windows PC Hardware Diagnostics product; its listed CPE records are an unspecified version and version 2.2.0.0. Store package versions and HP SoftPaq builds require their own version assessment.

## Application brief

HP PC Hardware Diagnostics Windows runs tests inside Windows to assess hardware failures. HP's [support page](https://support.hp.com/us-en/help/hp-pc-hardware-diagnostics) describes component tests plus selected driver checks and updates. A [2026 HP SoftPaq release](https://support.hp.com/soar-attachment/447/col128013-ob-370435-1-ob-370435-1_sp174968_releasedoc.html) describes a 3.3.3.0 desktop build for supported HP consumer and business devices, including battery and storage diagnostics. The exact chart identity is [Microsoft Store product 9P4PNDG7L782](https://www.microsoft.com/en-us/p/hp-pc-hardware-diagnostics-windows/9p4pndg7l782), published by HP Inc. The Store package, SoftPaq installer, and separate UEFI diagnostics environment must not be treated as identical footprints.

## Operating system support

The reviewed application targets Windows 10 and 11 on supported HP computers. The [HP SoftPaq release notes](https://support.hp.com/soar-attachment/447/col128013-ob-370435-1-ob-370435-1_sp174968_releasedoc.html) list supported models and Windows releases; the Store entry is a Windows desktop package. HP PC Hardware Diagnostics UEFI runs outside Windows and is a separate product. No native macOS or Linux build of this Windows application was established.

## Endpoint footprint

A [Windows crash report](https://www.bleepingcomputer.com/forums/t/806701/looking-for-a-system-checkup-after-having-un-aexe-on-laptop/page-2) places `HpHwDiag.exe` inside the versioned `AD2F1837.HPPCHardwareDiagnosticsWindows_*__v10z8vjag6ke6` Microsoft Store family. A separate [3.3.3.0 endpoint inventory](https://www.bleepingcomputer.com/forums/t/819861/obsessive-creep-may-very-well-be-spying-on-my-online-activities-right-now/) independently records that package family under `C:\Program Files\WindowsApps\`. The exact [Microsoft catalog entry](https://displaycatalog.mp.microsoft.com/v7.0/products/9P4PNDG7L782?market=US&languages=en-US) supports the product identity. The generated process query guards the Store path prefix; HP SoftPaq installations and future Store packaging may use other roots. The [2026 SoftPaq](https://support.hp.com/soar-attachment/447/col128013-ob-370435-1-ob-370435-1_sp174968_releasedoc.html) identifies installer `sp174968.exe`, which is a version-specific delivery artifact rather than an enduring application process.

## Network telemetry

The core hardware tests run on the endpoint. HP describes optional driver checks, updates, and support workflows on the [diagnostics page](https://support.hp.com/us-en/help/hp-pc-hardware-diagnostics), but the reviewed evidence does not establish a product-exclusive FQDN or fixed connection destination. HP's separate [support detection tool privacy page](https://support.hp.com/us-en/document/ish_12798874-12798974-16) lists device, serial, configuration, and diagnostic data collected by **HP Support Solutions Framework**; it is not proof that this Diagnostics Windows package always transmits the same fields. Correlate any outbound traffic with the signed process, installed package, user action, and destination before attributing it to this application.

## Signing certificates

A [product-specific executable sample](https://www.freefixer.com/library/file/HpHwDiag.exe-300624/) records a valid Authenticode signature with subject **HP Inc.** and issuer **DigiCert SHA2 High Assurance Code Signing CA** for `HpHwDiag.exe` version 1.6.4.0. This historical leaf does not establish the signature chain or certificate serial for the 2026 Store package. Validate the installed file and package publisher at collection time.

## Company and iconography

[HP Inc.](https://www.hp.com/us-en/newsroom/press-releases/2015/hp-inc--ushers-in-new-era-of-innovation--empowers-everyone--ever.html) became an independent United States company in 2015 after the Hewlett-Packard split; its history reaches back to the original 1939 company. The diagnostics app is an HP PC support product, not HPE's enterprise server software. The current blue HP mark and diagnostic user interface are shown on the [official Store listing](https://www.microsoft.com/en-us/p/hp-pc-hardware-diagnostics-windows/9p4pndg7l782); the mark alone does not authenticate a process or installer.

## Analyst notes

Hunt with `HpHwDiag.exe`, the exact WindowsApps family, package version, and verified signer. Do not infer active hardware testing from package presence alone. HP OEM images may have the app preinstalled, and WindowsApps is versioned and access controlled. Compare observed tests or driver changes with user support activity and device health events. Historical [HP security bulletins](https://support.hp.com/ph-en/document/ish_8128401-8128440-16/hspbhf03848) affect older versions but fall outside the current six-month CVE window.

## TPRM intake considerations

**Potential risk.** Diagnostics may reveal hardware identifiers and fault details to support personnel; update and driver-check features can change device state. Hardware stress tests can disrupt business workloads. Local privilege or driver access should be reviewed against endpoint policy, particularly on shared or managed devices. Older product versions have had elevation and buffer overflow vulnerabilities, so package age matters.

**Questions and evidence to request.** Record business owner, supported HP model set, approved Store or SoftPaq distribution channel, tested version and signature, automatic update behavior, diagnostics/driver permissions, whether support data leaves the endpoint, data retention and support access, test windows, and removal/rollback procedure. Ask for the deployed build's exact package family and any observed network destinations.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-10 through 2026-12-10 UTC and associated with the mapped CPE family; checked 2026-12-10T13:49:30Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No security or malware research published within the six-month review window was verified as specifically assessing this Windows diagnostics application. The [2023 HP bulletin](https://support.hp.com/ph-en/document/ish_8128401-8128440-16/hspbhf03848) is relevant historical context, outside that window; it should not be represented as a current finding.

## Sources

- [Exact Microsoft Store product](https://displaycatalog.mp.microsoft.com/v7.0/products/9P4PNDG7L782?market=US&languages=en-US) (First party)
- [HP diagnostics product page](https://support.hp.com/us-en/help/hp-pc-hardware-diagnostics) (First party)
- [HP 2026 3.3.3.0 SoftPaq release](https://support.hp.com/soar-attachment/447/col128013-ob-370435-1-ob-370435-1_sp174968_releasedoc.html) (First party)
- [Exact Store family endpoint inventory](https://www.bleepingcomputer.com/forums/t/819861/obsessive-creep-may-very-well-be-spying-on-my-online-activities-right-now/) (Third party)
- [HpHwDiag.exe crash-path observation](https://www.bleepingcomputer.com/forums/t/806701/looking-for-a-system-checkup-after-having-un-aexe-on-laptop/page-2) (Third party)
- [Product-specific executable signer sample](https://www.freefixer.com/library/file/HpHwDiag.exe-300624/) (Third party)
- [HP Inc. founding entity announcement](https://www.hp.com/us-en/newsroom/press-releases/2015/hp-inc--ushers-in-new-era-of-innovation--empowers-everyone--ever.html) (First party)
- [Historical HP security bulletin](https://support.hp.com/ph-en/document/ish_8128401-8128440-16/hspbhf03848) (First party)
- [NVD exact product CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HP+PC+Hardware+Diagnostics+Windows) (Third party)
