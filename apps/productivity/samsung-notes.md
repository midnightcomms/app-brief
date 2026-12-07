---
title: Samsung Notes
slug: samsung-notes
category: productivity
summary: Samsung note-taking client for typed, handwritten, and annotated notes synchronized with a Samsung
  account.
vendor: Samsung Electronics Co., Ltd.
website: https://www.samsung.com/us/support/answer/ANS10001469/
chart_aliases:
- source_type: windows
  source_id: 9NBLGGH43VHV
  name: Samsung Notes
  identity_source: https://www.microsoft.com/nl-be/p/samsung-notes/9nblggh43vhv
  corroboration_source: https://github.com/Chrisch3n/Lanch_SNotes_Frida
  scope_note: The exact Store ID and package family are tied by Samsung Knox metadata; historical 4.1/4.3
    observations place SamsungNotes.exe in that family. Supported hardware and current package version
    need confirmation.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:37:14Z'
supported_os:
- name: Windows
  scope: Galaxy Book Windows client and Microsoft Store product 9NBLGGH43VHV; availability on other PC
    brands can be restricted.
  source: https://www.samsung.com/us/support/answer/ANS10001469/
  source_party: first-party
indicators:
  binaries:
  - value: SamsungNotes.exe
    role: Windows Store Samsung Notes main executable inside the SamsungNotes package
    source: https://github.com/Chrisch3n/Lanch_SNotes_Frida
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\SAMSUNGELECTRONICSCoLtd.SamsungNotes_
    role: Version-independent Windows Store package prefix; observed 4.3.242.0 build
    source: https://github.com/Chrisch3n/Lanch_SNotes_Frida
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
---

# Samsung Notes

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Samsung%20Notes). No exact NVD CPE was established for Samsung Notes and the reviewed package/edition; adjacent products and components are excluded.

## Application brief

Samsung Notes captures typed notes, pen input, sketches, and document annotations. Samsung describes sync through a Samsung account and Samsung Cloud, with optional OneNote integration. This card identifies the Windows Galaxy Book/Store client **9NBLGGH43VHV**. A mobile Samsung Notes installation is a different device footprint.

## Endpoint footprint

A [third-party product-specific launch script](https://github.com/Chrisch3n/Lanch_SNotes_Frida) records `SamsungNotes.exe` at `C:\Program Files\WindowsApps\SAMSUNGELECTRONICSCoLtd.SamsungNotes_4.3.242.0_x64__wyx1vj98g3asy\SamsungNotes.exe`; a [separate process inventory](https://www.processchecker.com/file/SamsungNotes.exe.html) records version 4.1.35.0 under the same package family. The stable selector is the package prefix plus executable. The script attempts to bypass Samsung's supported-hardware checks; its presence here is evidence of path only, not an endorsed installation method. Confirm current Appx family and package signature on the endpoint.

## Operating system support

**Windows**: Galaxy Book Windows client and Microsoft Store product 9NBLGGH43VHV; availability on other PC brands can be restricted.

## Network telemetry

Samsung documents account-based synchronization and optional OneNote synchronization. No fixed hostname was verified as exclusive to this Windows process. Correlate guarded `SamsungNotes.exe` network events with sign-in, sync setting, destination ownership, and cloud account; generic Samsung or Microsoft traffic is not installation proof.

## Signing certificates

The [Samsung Knox package-metadata example](https://bxoxsxs.github.io/docs.samsungknox.com/docs.samsungknox.com/admin/knox-manage/kbas/kba-742-how-to-add-a-windows-app-as-a-control-app/) binds Store ID **9NBLGGH43VHV** to package family `SAMSUNGELECTRONICSCoLtd.SamsungNotes_wyx1vj98g3asy` and package publisher name `CN=14C847C8-791E-46EB-9C0D-7CADAF31C930`. That GUID-form package publisher field is **not** an observed leaf executable certificate or a human signer name. The Store publisher is Samsung Electronics; verify the installed Appx and file signature before certificate policy.

## Company and iconography

[Samsung investor relations](https://www.samsung.com/global/ir/ir-resources/faq/) dates Samsung Electronics to **1969**; its [corporate report](https://images.samsung.com/is/content/samsung/p5/global/ir/docs/2019_Business_Report.pdf) places headquarters in **Suwon, South Korea**. Use the [Samsung support page](https://www.samsung.com/us/support/answer/ANS10001469/) and Store listing to compare the current Notes icon and publisher name. Do not infer that a Samsung-branded file is this signed package.

## Analyst notes

Require Store ID, package family, installed version, `SamsungNotes.exe` path, signer, and account owner together. Do not transfer the Windows observation to Android, or treat a device's Samsung account alone as proof that Notes was run.

## TPRM intake considerations

**Potential risk.** Notes can contain handwritten meeting records, screenshots, attachments, and potentially regulated information; synchronization may move them into Samsung Cloud or OneNote. **Intake evidence.** Determine data classes, retention, deletion/export, Samsung account ownership and MFA, hardware restrictions, cloud region and subprocessors, OneNote connector controls, administrator deployment, and offboarding for departed users.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:36:56Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No report published in the reviewed six-month window was verified as specific to this product and package. Broader vendor, platform, or unrelated same-name coverage is excluded.

## Sources

- [Samsung Notes Windows support](https://www.samsung.com/us/support/answer/ANS10001469/) (First Party)
- [Samsung Notes synchronization](https://www.samsung.com/us/support/answer/ANS10001384/) (First Party)
- [Samsung Notes observed Store path](https://github.com/Chrisch3n/Lanch_SNotes_Frida) (Third Party)
- [Samsung Knox Store metadata example](https://bxoxsxs.github.io/docs.samsungknox.com/docs.samsungknox.com/admin/knox-manage/kbas/kba-742-how-to-add-a-windows-app-as-a-control-app/) (First Party Mirror)
- [Samsung Notes chart identity](https://www.microsoft.com/nl-be/p/samsung-notes/9nblggh43vhv) (Third party; exact Store/App Store product ID)
