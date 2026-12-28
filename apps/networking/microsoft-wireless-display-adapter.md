---
title: Microsoft Wireless Display Adapter
slug: microsoft-wireless-display-adapter
category: networking
summary: Windows companion app for configuring and updating Microsoft Wireless Display Adapter receiver hardware.
vendor: Microsoft Corporation
website: https://support.microsoft.com/en-us/surface/accessories/surface-display-adapter/update-the-microsoft-wireless-display-adapter
chart_aliases:
- source_type: windows
  source_id: 9WZDNCRFJBB1
  name: Microsoft Wireless Display Adapter
  identity_source: https://www.microsoft.com/en-us/p/microsoft-wireless-display-adapter/9wzdncrfjbb1
  corroboration_source: https://learn.microsoft.com/en-us/answers/questions/5513537/microsoft-display-adapter-windows-ui-xaml-dll-cras
  scope_note: Microsoft's live Windows.Desktop catalog maps the Store ID to Microsoft.SurfaceWirelessDisplayAdapter_8wekyb3d8bbwe; a user-supplied Windows crash log shows WirelessDisplayAdapter.exe in this exact package family. Device firmware and Miracast casting are separate identities.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store companion app 9WZDNCRFJBB1 for supported Wireless Display Adapter hardware; Windows client process and package path reviewed here.
  source: https://support.microsoft.com/en-us/surface/accessories/surface-display-adapter/update-the-microsoft-wireless-display-adapter
  source_party: first-party
indicators:
  binaries:
  - value: WirelessDisplayAdapter.exe
    role: Main Store app process in a product-specific Windows crash log; pair with package root.
    source: https://learn.microsoft.com/en-us/answers/questions/5513537/microsoft-display-adapter-windows-ui-xaml-dll-cras
    source_party: third-party
  - value: WDADesktopService.exe
    role: Historical package desktop service reported in an independent installed-system log; current build presence unconfirmed.
    detect: false
    source: https://www.bleepingcomputer.com/forums/t/738058/possible-trojan-appearing-as-summary-account-pdf-in-appdata-folder/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.SurfaceWirelessDisplayAdapter_
    role: Version-independent prefix for the exact Store package observed with WirelessDisplayAdapter.exe.
    source: https://learn.microsoft.com/en-us/answers/questions/5513537/microsoft-display-adapter-windows-ui-xaml-dll-cras
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Microsoft Wireless Display Adapter

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Wireless+Display+Adapter). NVD keyword results identify the separate Microsoft Wireless Display Adapter receiver hardware and firmware, not this Windows management application. Do not transfer hardware CVEs to the Store app.

## Application brief

The [Microsoft Wireless Display Adapter app](https://support.microsoft.com/en-us/surface/accessories/surface-display-adapter/update-the-microsoft-wireless-display-adapter) is a Windows companion utility for connecting to and managing Microsoft display-receiver hardware, including firmware updates. The receiver enables Miracast screen casting, while the Store app supplies management controls. The exact chart item is [Microsoft Store product `9WZDNCRFJBB1`](https://apps.microsoft.com/detail/9wzdncrfjbb1), not the physical receiver or the Windows built-in wireless-display feature.

## Operating system support

The reviewed companion app is a **Windows** Store package. [Microsoft's support article](https://support.microsoft.com/en-us/surface/accessories/surface-display-adapter/update-the-microsoft-wireless-display-adapter) directs Windows users to install the Store utility to update the device. Other operating systems may cast to Miracast hardware, but that does not establish a native Mac or Linux build of this Microsoft management app.

## Endpoint footprint

Microsoft's live [Windows.Desktop catalog](https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9WZDNCRFJBB1?market=US&locale=en-US&deviceFamily=Windows.Desktop) maps Store ID `9WZDNCRFJBB1` to `Microsoft.SurfaceWirelessDisplayAdapter_8wekyb3d8bbwe`. A [user-supplied Windows Event Viewer crash log](https://learn.microsoft.com/en-us/answers/questions/5513537/microsoft-display-adapter-windows-ui-xaml-dll-cras) records `C:\Program Files\WindowsApps\Microsoft.SurfaceWirelessDisplayAdapter_4.232.137.0_x64__8wekyb3d8bbwe\WirelessDisplayAdapter.exe` and the package full name. An older [installed-system log](https://www.bleepingcomputer.com/forums/t/738058/possible-trojan-appearing-as-summary-account-pdf-in-appdata-folder/) also shows `Desktop\WDADesktopService.exe` within a prior package version; it is context only because current presence was not verified. Pair the main executable with the version-independent Store package prefix, and check actual package version and signer on the host.

## Network telemetry

The management app communicates with compatible receiver hardware for setup and firmware workflows, while the casting session can carry screen content over a local wireless connection. Microsoft [troubleshooting guidance](https://support.microsoft.com/en-us/surface/accessories/surface-display-adapter/troubleshooting-microsoft-wireless-display-adapter?os=windows-10) discusses adapter connection and Wi-Fi configuration. No stable Internet hostname exclusive to this Store app was established. Miracast or Wi-Fi traffic alone does not prove this companion app is installed or launched; correlate device identity with the verified package and process.

## Signing certificates

The Store item names **Microsoft Corporation** as publisher, but the reviewed sources did not expose the current `WirelessDisplayAdapter.exe` leaf signer subject, serial, or thumbprint. The package prefix is not signature verification. Inspect the installed MSIX publisher and executable's signature before adding a signer-based detection.

## Company and iconography

[Microsoft's corporate facts page](https://news.microsoft.com/facts-about-microsoft/) dates the company's founding to **1975** in the **United States** and incorporation to 1981. These are publisher facts, not the app or device release date. The [Store listing](https://apps.microsoft.com/detail/9wzdncrfjbb1) and [Microsoft support page](https://support.microsoft.com/en-us/surface/accessories/surface-display-adapter/update-the-microsoft-wireless-display-adapter) provide product-specific iconography and device imagery; a display or casting icon is not a unique endpoint signal.

## Analyst notes

Distinguish the installed **management app**, the **receiver hardware and firmware**, and an active **screen-casting session**. A crash log or `WirelessDisplayAdapter.exe` event only supports app execution at that time. Confirm a live receiver and current firmware separately. Other apps and operating-system features can use Miracast without this Store package.

## TPRM intake considerations

**Potential risk.** Wireless casting can expose on-screen business data to a nearby receiver and meeting-room display. Receiver setup and firmware management introduce hardware lifecycle, local-network, and update-process questions. Device firmware vulnerabilities should be reviewed as device risk, not automatically assigned to the Windows app.

**Questions and evidence to request.** Identify approved receivers and meeting rooms, casting authorization and PIN policies, network segmentation, physical access, firmware version and update ownership, screen-content handling, device disposal, and incident response. Confirm the Store app's deployment, current package version and signer, whether management settings are centrally controlled, and how devices are reset or removed at offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:37:14Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No report in the past six months was verified as a security finding against this exact **Windows Store companion app**. Historical receiver-firmware advisories and general Miracast research are distinct from the installed application.

## Sources

- [Microsoft Store product 9WZDNCRFJBB1 and current iconography](https://apps.microsoft.com/detail/9wzdncrfjbb1) (First party)
- [Microsoft live Windows.Desktop catalog package-family mapping](https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9WZDNCRFJBB1?market=US&locale=en-US&deviceFamily=Windows.Desktop) (First party; reviewed 2026-12-28 UTC)
- [Microsoft app and firmware-update purpose](https://support.microsoft.com/en-us/surface/accessories/surface-display-adapter/update-the-microsoft-wireless-display-adapter) (First party)
- [User-supplied Event Viewer path for the exact app package](https://learn.microsoft.com/en-us/answers/questions/5513537/microsoft-display-adapter-windows-ui-xaml-dll-cras) (Third party content on Microsoft platform)
- [Older installed service image and package path](https://www.bleepingcomputer.com/forums/t/738058/possible-trojan-appearing-as-summary-account-pdf-in-appdata-folder/) (Third party; context only)
- [Microsoft troubleshooting guidance](https://support.microsoft.com/en-us/surface/accessories/surface-display-adapter/troubleshooting-microsoft-wireless-display-adapter?os=windows-10) (First party)
- [Microsoft corporate facts](https://news.microsoft.com/facts-about-microsoft/) (First party)
- [NVD hardware and firmware CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20Wireless%20Display%20Adapter) (Third party; not app CPE)
- [Older receiver-firmware advisory](https://msrc.microsoft.com/update-guide/en-US/vulnerability/CVE-2021-43899) (First party; scope exclusion)
