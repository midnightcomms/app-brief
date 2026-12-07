---
title: NVIDIA Control Panel
slug: nvidia-control-panel
category: graphics
summary: Windows Store hardware-support app for NVIDIA GPU display, color, video, and 3D driver settings.
vendor: NVIDIA Corp.
website: https://nvidia.custhelp.com/app/answers/detail/a_id/4733/kw/error%202
updated: '2026-12-07'
updated_utc: '2026-12-07T03:02:20Z'
supported_os:
- name: Windows
  scope: Microsoft Store hardware-support app 9NF8H0H7WMLT for compatible NVIDIA Windows drivers; the legacy driver-bundled Control Panel uses a different installation path.
  source: https://nvidia.custhelp.com/app/answers/detail/a_id/4733/kw/error%202
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: nvcplui.exe
    role: Main Control Panel UI executable in the NVIDIA Store AppX package; the filename also occurs in legacy driver installs
    source: https://www.jhouseconsulting.com/2024/07/14/restoring-the-nvidia-control-panel-and-tools-after-the-appx-package-change-2903
    source_party: third-party
  - value: NvGpuUtilization.exe
    role: Additional executable seen inside the same AppX package; not a reliable standalone presence signal
    detect: false
    source: https://www.jhouseconsulting.com/2024/07/14/restoring-the-nvidia-control-panel-and-tools-after-the-appx-package-change-2903
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\NVIDIACorp.NVIDIAControlPanel_
    role: Versioned Store package root observed with nvcplui.exe; confirm the full 56jybvy8sckqj family
    source: https://www.jhouseconsulting.com/2024/07/14/restoring-the-nvidia-control-panel-and-tools-after-the-appx-package-change-2903
    source_party: third-party
  - value: C:\Program Files\NVIDIA Corporation\Control Panel Client\
    role: Legacy driver-bundled Control Panel directory; contextual and outside the Store package
    detect: false
    source: https://www.jhouseconsulting.com/2024/07/14/restoring-the-nvidia-control-panel-and-tools-after-the-appx-package-change-2903
    source_party: third-party
  domains: []
  certificates: []
recent_research:
- title: 'DSA-2026-293: Security Update for Dell Client Platform for Multiple NVIDIA GPU Display Driver Vulnerabilities'
  url: https://www.dell.com/support/kbdoc/en-us/000501832/dsa-2026-293
  published_utc: '2026-10-05'
  scope_note: Dell names some OEM driver-and-Control-Panel bundles; the listed driver CVEs cannot be assigned to this Store AppX in isolation.
---

# NVIDIA Control Panel

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NVIDIA+Control+Panel). NVD has NVIDIA GPU driver and older Display Control Panel identities, but neither establishes the independently installed NVIDIACorp.NVIDIAControlPanel Store package or its version. Do not transfer driver CVEs to this AppX without affected-component evidence.

## Application brief

[NVIDIA's DCH support article](https://nvidia.custhelp.com/app/answers/detail/a_id/4733/kw/error%202) identifies the separate Microsoft Store Control Panel package and links [Store ID 9NF8H0H7WMLT](https://www.microsoft.com/en-us/p/nvidia-control-panel/9nf8h0h7wmlt). The UI manages settings exposed by compatible NVIDIA Windows display drivers, including 3D program profiles and display options. It is a hardware-support app coupled to a driver stack; its presence alone does not identify the GPU model, active driver, or settings in force. NVIDIA [announced in May 2026](https://www.nvidia.com/en-in/geforce/news/007-first-light-geforce-game-ready-driver/) that GeForce Game Ready and Studio features had moved to the newer NVIDIA app, while RTX PRO features still required Control Panel support. Existing Control Panel installations and Store downloads remained available, but NVIDIA said it would stop adding GeForce features and fixes to the classic UI.

## Endpoint footprint

A [virtual-desktop deployment analysis](https://www.jhouseconsulting.com/2024/07/14/restoring-the-nvidia-control-panel-and-tools-after-the-appx-package-change-2903) records `nvcplui.exe` and `NvGpuUtilization.exe` under `C:\Program Files\WindowsApps\NVIDIACorp.NVIDIAControlPanel_8.1.963.0_x64__56jybvy8sckqj\`. NVIDIA's [enterprise support article](https://enterprise-support.nvidia.com/s/article/The-NVIDIA-Control-Panel-app-is-not-installed) independently names the `NVIDIACorp.NVIDIAControlPanel` AppX package. The generated process hunt is guarded by the version-independent package path prefix; verify the installed family suffix and full process image path before attributing a hit to this Store card. `NvGpuUtilization.exe` is listed as a package component but is excluded from standalone detection because launch behavior was not established.

The older `C:\Program Files\NVIDIA Corporation\Control Panel Client\nvcplui.exe` belongs to a [driver-bundled layout](https://www.jhouseconsulting.com/2024/07/14/restoring-the-nvidia-control-panel-and-tools-after-the-appx-package-change-2903), so it is context only. DriverStore DLLs and NVIDIA services are separate components; a driver installation does not prove the Store UI is registered for a user.

## Operating system support

This brief covers the [Windows Store app](https://nvidia.custhelp.com/app/answers/detail/a_id/4733/kw/error%202). NVIDIA provides GPU tools for other platforms, but this AppX package and `nvcplui.exe` path are Windows-specific. Confirm driver compatibility and the user's package registration with `Get-AppxPackage -Name NVIDIACorp.NVIDIAControlPanel` as [NVIDIA documents](https://enterprise-support.nvidia.com/s/article/The-NVIDIA-Control-Panel-app-is-not-installed).

## Network telemetry

Store acquisition, driver updates, and NVIDIA account or application services may generate network traffic, but the reviewed sources do not identify a destination unique to the Control Panel UI. Hunt for network events attributed to the guarded `nvcplui.exe` path, and separate them from Microsoft Store delivery, NVIDIA app traffic, and graphics-driver telemetry. No domain-only detector is emitted.

## Signing certificates

The [Store listing](https://www.microsoft.com/en-us/p/nvidia-control-panel/9nf8h0h7wmlt) names **NVIDIA Corp.** as publisher. The reviewed package-path reports do not provide an Authenticode signer subject, certificate serial, or fingerprint for `nvcplui.exe`; a Store publisher name is not a measured signature. Inspect the installed binary and package signature before using signer trust as an allowlist condition.

## Company and iconography

[NVIDIA's corporate timeline](https://www.nvidia.com/en-us/about-nvidia/corporate-timeline/) dates the company to 5 April 1993, and its [investor FAQ](https://investor.nvidia.com/investor-resources/faqs/default.aspx?sh_print=yes) says it was incorporated in California, United States. The [Store listing](https://www.microsoft.com/en-us/p/nvidia-control-panel/9nf8h0h7wmlt) is the product-icon reference; the NVIDIA corporate eye mark is a company identity and should not be used as proof of a particular installed Store package. Check whether procurement and support come from NVIDIA, an OEM, or a managed GPU environment.

## Analyst notes

Treat `nvcplui.exe` as a versioned, path-dependent presence lead. Correlate package registration, file hash, verified signature, parent process, GPU model, driver version, and user session. A Control Panel launch or package registration says nothing about a specific 3D setting being changed. [Dell's October 2026 advisory](https://www.dell.com/support/kbdoc/en-us/000501832/dsa-2026-293) lists some OEM graphics-driver packages together with the Control Panel application; the driver version in that advisory is not the AppX version and cannot be used as the Store app's CVE count.

## TPRM intake considerations

**Potential risk.** Local display settings can affect application rendering, GPU allocation, and support workflows. The package depends on the compatible driver and Store distribution channel, and NVIDIA's stated retirement of GeForce Control Panel features changes expected support and update cadence. The UI is not by itself a remote management service.

**Questions and evidence to request.** Record approved GPU/driver models, the DCH versus legacy package route, OEM image source, Store access policy, who may alter GPU profiles, support ownership, patch responsibility for driver and AppX separately, application inventory evidence, and signer validation. Review whether RTX PRO features still require this UI and how settings are restored after a driver refresh. Treat data flows of NVIDIA app and driver telemetry as separate assessments.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T02:50:35Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [DSA-2026-293: Security Update for Dell Client Platform for Multiple NVIDIA GPU Display Driver Vulnerabilities](https://www.dell.com/support/kbdoc/en-us/000501832/dsa-2026-293) (Third party, 2026-10-05). Dell includes OEM bundles labeled as a driver and Control Panel application; its listed CVEs are for the graphics-driver family and do not prove a flaw in this exact Store AppX.

## Sources

- [NVIDIA DCH Control Panel Store guidance](https://nvidia.custhelp.com/app/answers/detail/a_id/4733/kw/error%202) (First party)
- [NVIDIA enterprise AppX package guidance](https://enterprise-support.nvidia.com/s/article/The-NVIDIA-Control-Panel-app-is-not-installed) (First party)
- [NVIDIA feature migration and support statement](https://www.nvidia.com/en-in/geforce/news/007-first-light-geforce-game-ready-driver/) (First party)
- [Microsoft Store identity](https://www.microsoft.com/en-us/p/nvidia-control-panel/9nf8h0h7wmlt) (Third party; Store metadata)
- [Store package executable and path analysis](https://www.jhouseconsulting.com/2024/07/14/restoring-the-nvidia-control-panel-and-tools-after-the-appx-package-change-2903) (Third party)
- [NVIDIA founding timeline](https://www.nvidia.com/en-us/about-nvidia/corporate-timeline/) (First party)
- [NVIDIA incorporation FAQ](https://investor.nvidia.com/investor-resources/faqs/default.aspx?sh_print=yes) (First party)
- [Dell driver-bundle security advisory](https://www.dell.com/support/kbdoc/en-us/000501832/dsa-2026-293) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NVIDIA+Control+Panel) (Third party)
