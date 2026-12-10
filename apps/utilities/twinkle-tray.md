---
title: Twinkle Tray
slug: twinkle-tray
category: utilities
summary: Windows tray utility for monitor brightness, DDC/CI settings, schedules, and hotkeys.
vendor: Xander Frangos
website: https://twinkletray.com/
chart_aliases:
- source_type: windows
  source_id: 9PLJWWSV01LK
  name: 'Twinkle Tray: Brightness Slider'
  identity_source: https://www.microsoft.com/en-us/p/twinkle-tray-brightness-slider/9pljwwsv01lk
  corroboration_source: https://apps.microsoft.com/detail/9pljwwsv01lk
  scope_note: The Store adds a brightness subtitle to the Twinkle Tray product name; Store ID and package family identify the same application.
updated: '2026-12-10'
updated_utc: '2026-12-10T13:50:45Z'
supported_os:
- name: Windows
  scope: Exact Microsoft Store product 9PLJWWSV01LK plus separately distributed EXE and portable builds; path indicator is scoped to Store versions.
  source: https://github.com/xanderfrangos/twinkle-tray/blob/master/README.md
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: Twinkle Tray.exe
    role: Main executable observed inside exact Store package family
    source: https://www.freefixer.com/library/file/Twinkle%20Tray.exe-319199/
    source_party: third-party
  - value: Twinkle-Tray.exe
    role: Microsoft Store CLI alias from 1.17.1 onward, not an independent process name
    source: https://github.com/xanderfrangos/twinkle-tray/blob/master/README.md
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\38002AlexanderFrangos.TwinkleTray_
    role: Versioned Store family root observed on 1.15.4; publisher suffix m7qx9dzpwqaze
    source: https://www.freefixer.com/library/file/Twinkle%20Tray.exe-319199/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Twinkle Tray

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:twinkletray:twinkle_tray:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Twinkle+Tray). NVD lists Twinkle Tray CPE versions through 1.13.3 and beta builds. The historical CVE-2021-28119 applies through 1.13.3; current 1.17/1.18 release versions must not be inferred vulnerable from it.

## Application brief

Twinkle Tray puts brightness controls for external monitors in the Windows system tray. It uses DDC/CI and WMI to read or change monitor brightness, can normalize levels across displays, apply schedules, set hotkeys, and send other DDC/CI VCP settings such as contrast. The [developer's README](https://github.com/xanderfrangos/twinkle-tray/blob/master/README.md) links the exact [Microsoft Store ID 9PLJWWSV01LK](https://www.microsoft.com/store/productId/9PLJWWSV01LK), which is the reviewed chart identity, and separately offers website, GitHub, and package-manager distributions. The [build manifest](https://github.com/xanderfrangos/twinkle-tray/blob/master/package.json) identifies an Electron application, not a native OS display driver.

## Operating system support

The reviewed application supports Windows 10 and 11. Its [README](https://github.com/xanderfrangos/twinkle-tray/blob/master/README.md) and Electron build configuration define Windows Store, EXE, and portable artifacts. No first-party macOS or Linux product build was found; similarly named third-party forks or generic catalog tags should not be treated as this product.

## Endpoint footprint

The [developer's build configuration](https://github.com/xanderfrangos/twinkle-tray/blob/master/package.json) declares package identity `38002AlexanderFrangos.TwinkleTray` and product name `Twinkle Tray`. A product-specific [Store file sample](https://www.freefixer.com/library/file/Twinkle%20Tray.exe-319199/) locates `Twinkle Tray.exe` under `C:\Program Files\WindowsApps\38002AlexanderFrangos.TwinkleTray_1.15.4.0_x64__m7qx9dzpwqaze\app\`. The generated query guards the Store family prefix so another executable with the same generic name does not match as readily. An EXE installer uses a different [per-user Program Files root](https://github.com/xanderfrangos/twinkle-tray/blob/master/README.md), so it can be missed by the Store guard. The [developer wiki](https://github.com/xanderfrangos/twinkle-tray/wiki/Advanced-settings-parameters) distinguishes Store settings under `%LocalAppData%\Packages\38002AlexanderFrangos.TwinkleTray_m7qx9dzpwqaze\LocalCache\Roaming\twinkle-tray-appx\` from installer settings under `%AppData%\twinkle-tray\`. The `Twinkle-Tray.exe` Store alias is a command invocation from 1.17.1, not proof of a separate running binary.

## Network telemetry

Display control uses local DDC/CI and WMI. The app can check for updates, and its [current package manifest](https://github.com/xanderfrangos/twinkle-tray/blob/master/package.json) includes a Google Analytics Measurement Protocol dependency, but a dependency alone does not establish a destination, payload, or enabled behavior on a deployed build. The reviewed sources do not prove a product-exclusive FQDN or port. Separate local monitor-control activity from update and telemetry connections by process, package version, user settings, and actual destination.

## Signing certificates

The observed [Store executable sample](https://www.freefixer.com/library/file/Twinkle%20Tray.exe-319199/) for 1.15.4 reports `Twinkle Tray.exe` as **not individually signed**. The [AppX build manifest](https://github.com/xanderfrangos/twinkle-tray/blob/master/package.json) provides a publisher display name and package identity, which are not an Authenticode certificate for the executable. A current Store package or independent installer may differ; verify both the installed file and package signature before assigning trust.

## Company and iconography

The [source repository](https://github.com/xanderfrangos/twinkle-tray/blob/master/package.json) names **Xander Frangos** as the individual author, publisher display name, and trademark owner, with MIT licensing. Its [README](https://github.com/xanderfrangos/twinkle-tray/blob/master/README.md) carries a 2020 copyright. A separately incorporated company and country of origin were not verified. The first-party [icon source](https://github.com/xanderfrangos/twinkle-tray/blob/master/src/assets/logo.png) shows Twinkle Tray's purple circular monitor-control mark; the icon is branding, not a process identity check.

## Analyst notes

Correlate the Store family, `Twinkle Tray.exe`, settings root, version, and observed file/package signing. Brightness changes can be scheduled or caused by hotkeys and should not be treated as evidence of remote control. The historical [CVE-2021-28119](https://nvd.nist.gov/vuln/detail/CVE-2021-28119) concerns versions through 1.13.3 and falls outside the six-month CVE window. Track current releases separately from the old NVD CPE version list.

## TPRM intake considerations

**Potential risk.** The utility can change monitor power and picture settings, run at sign-in, and update itself. Display disruptions could affect accessibility, monitoring rooms, or shared workstations. Its Electron dependencies and optional usage telemetry need normal software inventory and privacy review; the Store and website installer are distinct distribution channels.

**Questions and evidence to request.** Record business owner, approved monitor models and DDC/CI settings, update channel, package source and hash, Store package/signature verification, startup behavior, permissions, telemetry settings and observed destinations, incident response owner, version floor, and rollback procedure. Test brightness schedules on shared devices before broad deployment.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-10 through 2026-12-10 UTC and associated with the mapped CPE family; checked 2026-12-10T13:50:45Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No six-month malware or security research was verified as specifically assessing current Twinkle Tray releases. The [2021 NVD RCE record](https://nvd.nist.gov/vuln/detail/CVE-2021-28119) is historical and is not a current-release finding.

## Sources

- [Developer README, capabilities, and exact Store ID](https://github.com/xanderfrangos/twinkle-tray/blob/master/README.md) (First party)
- [Developer build manifest, publisher, and package identity](https://github.com/xanderfrangos/twinkle-tray/blob/master/package.json) (First party)
- [Store file and signature observation for 1.15.4](https://www.freefixer.com/library/file/Twinkle%20Tray.exe-319199/) (Third party)
- [Developer wiki for Store and installer settings paths](https://github.com/xanderfrangos/twinkle-tray/wiki/Advanced-settings-parameters) (First party)
- [Developer icon source](https://github.com/xanderfrangos/twinkle-tray/blob/master/src/assets/logo.png) (First party)
- [NVD Twinkle Tray CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Twinkle+Tray) (Third party)
- [Historical NVD CVE-2021-28119](https://nvd.nist.gov/vuln/detail/CVE-2021-28119) (Third party)
