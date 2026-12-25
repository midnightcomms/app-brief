---
title: WinDirStat
slug: windirstat
category: utilities
summary: Windows disk usage analyzer with treemaps, file discovery, and cleanup controls.
vendor: WinDirStat project
website: https://windirstat.net/
chart_aliases:
- source_type: windows
  source_id: 9PH1GL95P3WF
  name: WinDirStat
  identity_source: https://apps.microsoft.com/detail/9ph1gl95p3wf
  corroboration_source: https://windirstat.net/download
  scope_note: The official download page links exact Store ID. The Microsoft delivery catalog binds it to the
    WinDirStatTeam.WinDirStat family, and the publisher's MSIX build and manifest name WinDirStat.exe as the launch image.
    The hunt is package-family scoped; confirm the current installed version and signature.
updated: '2026-12-25'
updated_utc: '2026-12-25T16:27:54Z'
supported_os:
- name: Windows
  scope: Official WinDirStat Microsoft Store MSIX item 9PH1GL95P3WF and its WinDirStatTeam.WinDirStat package family.
  source: https://windirstat.net/download
  source_party: first-party
indicators:
  binaries:
  - value: WinDirStat.exe
    role: Official MSIX launch executable inside the WinDirStatTeam.WinDirStat Store package family
    source: https://github.com/windirstat/windirstat/blob/master/setup/store/Package.appxmanifest.template
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\WinDirStatTeam.WinDirStat_
    role: Version-independent Store package-family prefix; verify installed package full name and image path
    source: https://berrytool.com/msstore/?q=9PH1GL95P3WF
    source_party: third-party
  domains: []
  certificates: []
recent_research:
- title: 'Untracked Nightmares: The Threats Hiding Behind Commodity Infrastructure'
  url: https://unit42.paloaltonetworks.com/ppi-network-malware-campaign-analysis/
  published_utc: '2026-09-09'
  scope_note: Research discusses a trojanized WinDirStat lure; not the official Store package.
- title: 'OfferLoader: Fake Installers Can Deliver Several Malware Payloads'
  url: https://blog.gridinsoft.com/offerloader-fake-installers/
  published_utc: '2026-09-11'
  scope_note: Fake installer distribution; official Store package is separate.
windows_process_path_guard: true
---

# WinDirStat

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WinDirStat%20Microsoft%20Store). No exact NVD CPE was verified for official Store item 9PH1GL95P3WF; similarly named fake downloads and old project versions are distinct.

## Application brief

[WinDirStat](https://windirstat.net/) scans storage and visualizes directory usage with treemaps, largest-file lists, and cleanup actions. Its [official download page](https://windirstat.net/download) links the ranked [Microsoft Store item 9PH1GL95P3WF](https://apps.microsoft.com/detail/9ph1gl95p3wf). MSI, portable, and Store MSIX editions all use the project brand but have different installation paths and update channels.

## Operating system support

The reviewed chart item targets **Windows 10 version 1809 or later** for Store/MSIX, according to the [project README](https://github.com/windirstat/windirstat). Other installer builds support older Windows versions; no native Mac or Linux WinDirStat client is claimed.

## Endpoint footprint

The [official MSIX build script](https://github.com/windirstat/windirstat/blob/master/setup/store/build-store-msix.ps1) uses package identity `WinDirStatTeam.WinDirStat`, stages `WinDirStat.exe` at the package root, and packs each architecture into MSIX. Its [application manifest](https://github.com/windirstat/windirstat/blob/master/setup/store/Package.appxmanifest.template) declares `Executable="WinDirStat.exe"` and a Windows desktop target. An independent [Microsoft-delivery catalog view for exact Store ID 9PH1GL95P3WF](https://berrytool.com/msstore/?q=9PH1GL95P3WF) reports package family `WinDirStatTeam.WinDirStat_2386j6qhqh3n2` and the current MSIX bundle. The generated hunt pairs the executable with the version-independent `C:\Program Files\WindowsApps\WinDirStatTeam.WinDirStat_` package prefix. These sources establish package design and catalog identity, rather than a sampled endpoint; validate the actual installed package full name, image path, version, and signature before precise Store attribution. MSI and portable paths are excluded.

## Network telemetry

Disk scanning and treemap display operate on local or mounted storage; network shares can be selected for scanning. No stable runtime hostname unique to WinDirStat was verified. Store acquisition/update traffic and access to a network drive are different telemetry from the app contacting a vendor service.

## Signing certificates

The [project build script](https://github.com/windirstat/windirstat/blob/master/build.cmd) attempts to sign EXE and MSIX artifacts but explicitly continues if signing fails. The [MSIX build defaults](https://github.com/windirstat/windirstat/blob/master/setup/store/build-store-msix.ps1) include manifest publisher `CN=BACE0F4C-E0CC-4A1D-945E-61E8D6D94180`, a Store identity value, not a verified leaf certificate on an installed file. Verify the current package publisher and executable Authenticode chain; leaf subject and fingerprint are not established.

## Company and iconography

The [project history](https://windirstat.net/background.html) credits Bernhard Seifert with creating WinDirStat in **2003**, inspired by KDirStat, and names later maintainers. A [third-party history](https://www.chip.de/news/Mehr-Speicherplatz-ohne-neue-Festplatte-Dieses-Tool-kann-viel-Geld-sparen_185544534.html) places the project’s origin in **Germany**. This is a community software project, not a claim of a registered vendor corporation. The official site shows its multicolored treemap icon; lookalike sites can copy it.

## Analyst notes

Scanning sensitive local or remote storage may be routine administration; cleanup operations can delete files. Distinguish the authentic project from same-name downloads. A process named `WinDirStat.exe` without Store package path or trusted hash can be an imitator.

## TPRM intake considerations

**Potential risk.** WinDirStat can enumerate filenames, sizes, and directory structures across local and mapped drives and can launch cleanup actions. That metadata may reveal sensitive projects even without reading content. Lookalike distribution sites create a malware exposure.

**Questions and evidence to request.** Confirm approved source (official Store item or vendor release), package hash and signer, authorized scan roots, remote-share access, delete permissions, export or CSV storage, update channel, privacy of file inventories, incident response, and uninstall/offboarding procedures.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Untracked Nightmares: The Threats Hiding Behind Commodity Infrastructure](https://unit42.paloaltonetworks.com/ppi-network-malware-campaign-analysis/) — Palo Alto Unit 42, 2026-09-09. A reconstructed lure used a **trojanized WinDirStat download**; it does not implicate the official Store package.
- [OfferLoader: Fake Installers Can Deliver Several Malware Payloads](https://blog.gridinsoft.com/offerloader-fake-installers/) — GridinSoft, 2026-09-11. Discusses fake WinDirStat installer lures; verify source and hash before attribution.

## Sources

- [WinDirStat official site](https://windirstat.net/) (First party)
- [Official download page linked to exact Store item](https://windirstat.net/download) (First party)
- [Official build script with EXE and MSIX](https://github.com/windirstat/windirstat/blob/master/build.cmd) (First party)
- [Store MSIX build script](https://github.com/windirstat/windirstat/blob/master/setup/store/build-store-msix.ps1) (First party; package identity and staged executable)
- [Store MSIX manifest template](https://github.com/windirstat/windirstat/blob/master/setup/store/Package.appxmanifest.template) (First party; launch executable)
- [Microsoft delivery catalog for Store ID 9PH1GL95P3WF](https://berrytool.com/msstore/?q=9PH1GL95P3WF) (Third party; exact package family)
- [Official project history](https://windirstat.net/background.html) (First party)
- [German project origin report](https://www.chip.de/news/Mehr-Speicherplatz-ohne-neue-Festplatte-Dieses-Tool-kann-viel-Geld-sparen_185544534.html) (Third party)
- [Unit 42 fake WinDirStat lure analysis](https://unit42.paloaltonetworks.com/ppi-network-malware-campaign-analysis/) (Third party)
- [GridinSoft fake installer analysis](https://blog.gridinsoft.com/offerloader-fake-installers/) (Third party)
