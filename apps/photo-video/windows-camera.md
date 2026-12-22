---
title: Windows Camera
slug: windows-camera
category: photo-video
summary: Microsoft camera capture app for photos and video using connected Windows imaging devices.
vendor: Microsoft
website: https://apps.microsoft.com/detail/9wzdncrfjbbg
chart_aliases:
- source_type: windows
  source_id: 9WZDNCRFJBBG
  name: Windows Camera
  identity_source: https://apps.microsoft.com/detail/9wzdncrfjbbg
  corroboration_source: https://learn.microsoft.com/en-us/answers/questions/5942765/windows-camera-app-crashes-immediately-with-mfcore
  scope_note: The 2026 Microsoft Q&A report names exact Store item 9WZDNCRFJBBG, Microsoft.WindowsCamera_ package,
    and WindowsCamera.exe process. A third-party 5.42.3006.0 file inventory independently observes that image
    under the same WindowsApps package-family prefix. The current version and signature require endpoint review.
updated: '2026-12-22'
updated_utc: '2026-12-22T20:11:08Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store Windows Camera item 9WZDNCRFJBBG, Windows 10/11 desktop package.
  source: https://apps.microsoft.com/detail/9wzdncrfjbbg
  source_party: third-party
indicators:
  binaries:
  - value: WindowsCamera.exe
    role: Windows Camera main process in 2026 Store crash report
    source: https://learn.microsoft.com/en-us/answers/questions/5942765/windows-camera-app-crashes-immediately-with-mfcore
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.WindowsCamera_*__8wekyb3d8bbwe\
    role: Versioned Store package-family pattern from catalog identity and an observed 5.42.3006.0 WindowsCamera.exe path; confirm installed version
    source: https://www.freefixer.com/library/file/WindowsCamera.exe-197314/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Windows Camera

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20Windows%20Camera%20app). No exact NVD CPE was verified for Microsoft.WindowsCamera Store item 9WZDNCRFJBBG; generic Windows or device-driver CVEs are excluded.

## Application brief

[Windows Camera](https://apps.microsoft.com/detail/9wzdncrfjbbg) is Microsoft’s desktop capture interface for taking still photographs and video with attached or integrated cameras. The Store package is separate from camera drivers, Windows Hello, Teams, webcam utilities, and mobile phone camera applications.

## Operating system support

The ranked app is a **Windows** desktop Store package. Hardware support and capture formats depend on the camera, driver, and Windows version; this card does not cover macOS or Linux camera apps.

## Endpoint footprint

A [2026 Microsoft Q&A case](https://learn.microsoft.com/en-us/answers/questions/5942765/windows-camera-app-crashes-immediately-with-mfcore) (Third-party user and moderator data) links Store item `9WZDNCRFJBBG` with package name `Microsoft.WindowsCamera_` and reports the `WindowsCamera.exe` process. The [exact Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRFJBBG?market=US&languages=en-US) (First-party Store metadata) identifies package family `Microsoft.WindowsCamera_8wekyb3d8bbwe`. An independent [5.42.3006.0 file inventory](https://www.freefixer.com/library/file/WindowsCamera.exe-197314/) (Third party) observes `WindowsCamera.exe` under `C:\Program Files\WindowsApps\Microsoft.WindowsCamera_5.42.3006.0_x64__8wekyb3d8bbwe\`. Together these support a process and versioned package-family path search. The query requires both values; it is a presence lead across that Store family, not proof of the current release or camera use. Identify the actual installed package, version, full image path, and signature before attribution. Sources reviewed 2026-12-22 20:13 UTC.

## Network telemetry

Local capture can function without a remote service. Media save locations, feedback, Store updates, and optional account features can produce unrelated Microsoft traffic; no unique runtime hostname was verified. Do not use a generic Microsoft destination as proof of Camera installation.

## Signing certificates

The [Store catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRFJBBG?market=US&languages=en-US) names publisher identity `CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US`. This is package metadata, not an observed leaf certificate on the endpoint. The [older file sample](https://www.freefixer.com/library/file/WindowsCamera.exe-197314/) reports that its `WindowsCamera.exe` had no embedded signature; that does not settle the current file's signature or MSIX catalog signature. No current leaf certificate fingerprint is established. Verify the installed package publisher and executable signature locally.

## Company and iconography

[Microsoft’s history](https://news.microsoft.com/about/) gives **1975**, **United States** for founding (First party). The [Store listing](https://apps.microsoft.com/detail/9wzdncrfjbbg) displays the current camera-lens icon; iconography is not process or signer evidence.

## Analyst notes

Camera execution can indicate an interactive capture session, but presence alone does not prove a webcam was used. Correlate device permission grants, sensor events, user session, media writes, and process lineage. Be careful with privacy-sensitive collection of captured content.

## TPRM intake considerations

**Potential risk.** The app can access camera and microphone streams and store sensitive images or video on the endpoint. The main control surface is Windows privacy permission and media retention.

**Questions and evidence to request.** Confirm camera and microphone permission policy, capture storage path and encryption, retention and deletion, device access auditing, Store update channel, telemetry or feedback settings, image signature, and incident response for unexpected capture.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware research story specific to this Store package was verified in the six-month window. A [July 2026 support case](https://learn.microsoft.com/en-us/answers/questions/5942765/windows-camera-app-crashes-immediately-with-mfcore) describes crashes after an update; this is reliability context, not a confirmed security vulnerability.

## Sources

- [Windows Camera Store item](https://apps.microsoft.com/detail/9wzdncrfjbbg) (Third party; platform metadata)
- [Exact Store catalog package family and publisher identity](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRFJBBG?market=US&languages=en-US) (First-party Microsoft Store metadata; reviewed 2026-12-22 20:13 UTC)
- [2026 Microsoft Q&A package and process observation](https://learn.microsoft.com/en-us/answers/questions/5942765/windows-camera-app-crashes-immediately-with-mfcore) (Third party; user report, moderator response)
- [Versioned WindowsCamera.exe file inventory](https://www.freefixer.com/library/file/WindowsCamera.exe-197314/) (Third party; 5.42.3006.0 image path and unsigned-file claim)
- [Microsoft founding history](https://news.microsoft.com/about/) (First party)
