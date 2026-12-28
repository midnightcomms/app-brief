---
title: Xtreme Download Manager (XDM)
slug: xtreme-download-manager
category: download-managers
summary: Desktop download accelerator with segmented transfers and browser integration; ranked package is legacy
  Windows Store XDM 8.
vendor: Subhra Das Gupta / Team XDM
website: https://xtremedownloadmanager.com/about/
chart_aliases:
- source_type: windows
  source_id: 9N5JJZW4QZBR
  name: Xtreme Download Manager - XDM
  identity_source: https://www.microsoft.com/en-us/p/xtreme-download-manager-xdm/9n5jjzw4qzbr
  corroboration_source: https://apps.microsoft.com/detail/9n5jjzw4qzbr
  scope_note: Exact XDM 8 Microsoft Store package 56617subhra74.XtremeDownloadManager-XDM_k8tk4t3m207x0; current
    XDM 9 direct installers are distinct and must not satisfy this chart identity.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Exact Microsoft Store XDM 8 package; Windows XDM 9 direct installer is separately packaged.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9N5JJZW4QZBR?market=US&languages=en-US
  source_party: third-party
- name: macOS
  scope: Current XDM 9 native build; no macOS endpoint indicator is reviewed in this Store 8 brief.
  source: https://xtremedownloadmanager.com/about/
  source_party: first-party
- name: Linux
  scope: Current XDM 9 native build; no Linux endpoint indicator is reviewed in this Store 8 brief.
  source: https://xtremedownloadmanager.com/about/
  source_party: first-party
indicators:
  binaries:
  - value: xdm-app.exe
    role: Exact XDM 8 Store image observed under product package family; require package path
    source: https://processchecker.com/file/xdm-app.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\56617subhra74.XtremeDownloadManager-XDM_*__k8tk4t3m207x0\XDM.Wpf.UI\xdm-app.exe
    role: Version-tolerant Store image pattern based on multiple observed 8.0.97–8.0.111 x86 package paths
    source: https://processchecker.com/file/xdm-app.exe.html
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Xtreme Download Manager (XDM)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Xtreme+Download+Manager+%28XDM%29). NVD search did not establish an exact CPE for the reviewed Xtreme Download Manager (XDM) product. Similar names and other editions are excluded.

## Application brief

[Team XDM](https://xtremedownloadmanager.com/about/) describes a free, open-source desktop manager for segmented downloads, resume, video retrieval and browser integration. The ranked Store edition is older than current direct releases. The [publisher's release page](https://github.com/subhra74/xdm-experimental-binaries/releases) explicitly directs Windows users of XDM 8 to this exact Store ID. Browser extensions and retrieved files are separate execution and trust surfaces.

## Operating system support

The exact ranked package is **Windows Store XDM 8**. The current XDM family has **Windows, macOS and Linux** XDM 9 builds, but those editions use other package identities and are not covered by the Store detector. The publisher's [migration note](https://xtremedownloadmanager.com/guide/update-and-migrate/) distinguishes the releases.

## Endpoint footprint

The [catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9N5JJZW4QZBR?market=US&languages=en-US) identifies family `56617subhra74.XtremeDownloadManager-XDM_k8tk4t3m207x0`. A [third-party file inventory](https://processchecker.com/file/xdm-app.exe.html) lists `xdm-app.exe` within `C:\Program Files\WindowsApps\56617subhra74.XtremeDownloadManager-XDM_8.0.97.0_x86__k8tk4t3m207x0\XDM.Wpf.UI\xdm-app.exe` and the same relative image at Store versions 8.0.98, 8.0.99, 8.0.110 and 8.0.111. This directly supports the guarded package-specific wildcard. The process also appears in direct installs, so its name alone is insufficient. The publisher's current XDM 9 binaries and `%LOCALAPPDATA%\xdm-app` data root are context for migration, not Store 8 selectors.

The separate macOS XDM 9 package has no reviewed executable or bundle path in this Store 8 card; do not apply the Windows image selector to it.

## Network telemetry

Download destinations are chosen by the user or browser integration; proxy, media and update traffic can vary widely. No fixed XDM publisher domain is necessary for a local Store presence lead. Review browser extension identity, local listener configuration, initiating URL, downloaded file, proxy and transfer volume instead of relying on a generic hostname.

## Signing certificates

The [catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9N5JJZW4QZBR?market=US&languages=en-US) reports an opaque Store package certificate CN (`CE459F77-0688-4F4F-B36F-5657C1A1A02C`) and publisher display **Subhra Das Gupta**. No current `xdm-app.exe` code-signing subject or leaf-certificate fingerprint was verified. The current direct installer may have a different signing state; validate the exact installed Store package before defining a signer allowlist.

## Company and iconography

The [upstream project](https://xtremedownloadmanager.com/about/) says XDM is operated by Team XDM; the [source repository](https://github.com/subhra74/xdm) describes a download accelerator since **2013**. The Store names **Subhra Das Gupta** rather than an incorporated company. His [SourceForge developer profile](https://sourceforge.net/u/subhra74/profile/) lists **India** as location; no company incorporation year or jurisdiction was found. XDM's download-arrow branding appears on the Store and project sites; package family is the stronger endpoint identity.

## Analyst notes

Presence does not establish what was downloaded or whether a browser extension was active. Check package version, process image, browser integration, download history and Mark-of-the-Web on retrieved files. The vendor notes Store XDM 8 is legacy; plan migration separately from this chart identity.

## TPRM intake considerations

**Potential risk.** The app can retrieve executable files and media from user-selected destinations, intercept browser downloads and use proxies. Unreviewed extensions or downloaded payloads can introduce code and data-handling risk. Legacy Store 8 receives a different maintenance cadence from current XDM 9.

**Questions and evidence to request.** Ask whether Store 8 is still supported, how release and security fixes are delivered, which browser extensions are required, whether remote downloads are logged, and how proxy credentials are stored. Request code-signing/provenance evidence, vulnerability disclosure process, privacy terms, incident contact and a migration plan to supported builds.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:36:59Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month story was established as a compromise of this exact Store package. Malicious files downloaded through XDM are independent payloads and do not by themselves indicate the manager is compromised.

## Sources

- [Exact Store listing](https://www.microsoft.com/en-us/p/xtreme-download-manager-xdm/9n5jjzw4qzbr) (Store platform; ranked identity and branding; reviewed 2026-12-28T16:36:33Z)
- [Exact catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9N5JJZW4QZBR?market=US&languages=en-US) (Store platform; package family and publisher; reviewed 2026-12-28T16:36:33Z)
- [Publisher release page](https://github.com/subhra74/xdm-experimental-binaries/releases) (First party; exact Store ID; reviewed 2026-12-28T16:36:33Z)
- [Product-specific Store image inventory](https://processchecker.com/file/xdm-app.exe.html) (Third party; exact `xdm-app.exe` package paths; reviewed 2026-12-28T16:36:33Z)
- [XDM product overview](https://xtremedownloadmanager.com/about/) (First party; purpose and supported current OSes; reviewed 2026-12-28T16:36:33Z)
- [XDM 8 to 9 migration guide](https://xtremedownloadmanager.com/guide/update-and-migrate/) (First party; channel and version differences; reviewed 2026-12-28T16:36:33Z)
- [Developer profile](https://sourceforge.net/u/subhra74/profile/) (First party profile hosted by SourceForge; India location; reviewed 2026-12-28T16:36:33Z)
