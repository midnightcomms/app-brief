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
    and WindowsCamera.exe crash process; full image path needs current verification.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:43:20Z'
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
  - value: C:\Program Files\WindowsApps\Microsoft.WindowsCamera_
    role: Known Store package prefix; exact executable path not shown by the same report
    source: https://learn.microsoft.com/en-us/answers/questions/5942765/windows-camera-app-crashes-immediately-with-mfcore
    source_party: third-party
    detect: false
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

A [2026 Microsoft Q&A case](https://learn.microsoft.com/en-us/answers/questions/5942765/windows-camera-app-crashes-immediately-with-mfcore) (Third party user and moderator data) links Store item `9WZDNCRFJBBG` with package name `Microsoft.WindowsCamera_` and reports a crash in `WindowsCamera.exe`. This is product-specific process evidence. The case does not expose the full executable path for the same crash, so the package prefix is contextual (`detect: false`) until verified on an endpoint. Identify the installed package, version, process path, and signature before attributing a running process.

## Network telemetry

Local capture can function without a remote service. Media save locations, feedback, Store updates, and optional account features can produce unrelated Microsoft traffic; no unique runtime hostname was verified. Do not use a generic Microsoft destination as proof of Camera installation.

## Signing certificates

The Store publisher is Microsoft, but the sourced process report does not include a leaf Authenticode subject or certificate fingerprint for `WindowsCamera.exe`. Verify package publisher and executable signature locally.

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
- [2026 Microsoft Q&A package and process observation](https://learn.microsoft.com/en-us/answers/questions/5942765/windows-camera-app-crashes-immediately-with-mfcore) (Third party; user report, moderator response)
- [Microsoft founding history](https://news.microsoft.com/about/) (First party)
