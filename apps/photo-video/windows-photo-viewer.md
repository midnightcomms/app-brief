---
title: Windows Photo Viewer
slug: windows-photo-viewer
category: photo-video
summary: Microsoft Store photo viewer package for opening and editing image files on Windows.
vendor: Microsoft
website: https://techcommunity.microsoft.com/blog/Windows-ITPro-blog/coming-to-windows-11-an-updated-photos-experience/4564903
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Windows Store item 9WZDNCRFJBH4, associated with Microsoft.Windows.Photos and the updated Photo Viewer experience; new OneDrive Photos is a separate package.
  source: https://www.microsoft.com/bg-bg/p/windows-photo-viewer/9wzdncrfjbh4
  source_party: first-party
indicators:
  binaries:
  - value: Photos.exe
    role: Photo viewer process in observed Microsoft.Windows.Photos Store builds
    source: https://feex.it/wiki/process/photos.exe/
    source_party: third-party
  - value: Microsoft.Photos.exe
    role: Older Microsoft.Windows.Photos process name; historical context only
    source: https://learn.microsoft.com/en-us/answers/questions/1024928/photos-app-crashes
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.Windows.Photos_
    role: Version-independent package prefix for the ranked Store product
    source: https://www.digitalcitizen.life/start-photos-app-windows-10/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
windows_process_path_guard: true
---

# Windows Photo Viewer

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20Photos). NVD returns older Microsoft Photos CPE versions, but no current mapping to the reworked Microsoft.Windows.Photos Store Viewer was verified.

## Application brief

The ranked [Microsoft Store item 9WZDNCRFJBH4](https://www.microsoft.com/bg-bg/p/windows-photo-viewer/9wzdncrfjbh4) is listed as **Windows Photo Viewer**. Microsoft's [October 2026 IT Pro description](https://techcommunity.microsoft.com/blog/Windows-ITPro-blog/coming-to-windows-11-an-updated-photos-experience/4564903) says the updated native viewer opens individual images from File Explorer and is part of the broader Photos transition. The [Windows Experience Blog](https://blogs.windows.com/windowsexperience/2026/10/15/meet-the-new-photos-app-on-windows-11/) describes new Gallery, Editor, and Viewer experiences. This card follows the Store identity and `Microsoft.Windows.Photos` package, not similarly named classic Windows Photo Viewer DLLs or the newer `Microsoft.OneDrive.Photos` gallery package.

## Operating system support

The reviewed Store item targets **Windows**. Features and packaging vary by Windows build and staged rollout. No macOS or Linux version of this Microsoft Store product is claimed.

## Endpoint footprint

[Feex's 2026 process review](https://feex.it/wiki/process/photos.exe/) associates `Photos.exe` with `C:\Program Files\WindowsApps\Microsoft.Windows.Photos_*\Photos.exe`. [Digital Citizen](https://www.digitalcitizen.life/start-photos-app-windows-10/) independently identifies the versioned `Microsoft.Windows.Photos_` package directory. Older [Microsoft Q&A crash logs](https://learn.microsoft.com/en-us/answers/questions/1024928/photos-app-crashes) show `Microsoft.Photos.exe`, which is retained as historical context rather than a current detection. Confirm package family and installed version because the 2026 rollout introduced separate Viewer and Gallery experiences.

## Network telemetry

Local image viewing may generate no application-specific network traffic. Cloud library import, sharing, and Store updates can contact Microsoft or third-party services, but no destination unique to this Viewer package was verified. Do not infer a viewed image or cloud sync from generic Microsoft traffic.

## Signing certificates

The Store identity is Microsoft-published, but a current leaf signing certificate for `Photos.exe` was not established by the reviewed sources. Verify its package and executable signature on an endpoint before allowlisting.

## Company and iconography

[Microsoft](https://news.microsoft.com/facts-about-microsoft/) was founded in **1975** in the **United States**. The [Store listing](https://www.microsoft.com/bg-bg/p/windows-photo-viewer/9wzdncrfjbh4) shows current Viewer branding; the October 2026 transition changed the visual presentation, so icon comparison is not a stable presence indicator.

## Analyst notes

Photo viewing is routine user activity. Corroborate a `Photos.exe` hit with the `Microsoft.Windows.Photos_` package prefix and package inventory. The legacy `Microsoft.Photos.exe` and the separate new gallery package require their own version checks; a process name by itself does not prove which image was opened.

## TPRM intake considerations

**Potential risk.** Local images may contain personal data, credentials, screenshots, and customer records. Cloud-library features can connect user and organizational accounts, so photo access and sharing should follow data-handling policy.

**Questions and evidence to request.** Confirm deployment channel, app version, cloud-library integrations, account controls, local-cache retention, DLP and sharing policy, Store update cadence, package signing checks, and incident handling for sensitive image exports.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:06:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story for this Store Viewer package was verified in the six-month window. Research about photo-themed phishing lures or other Microsoft Photos packages is not assigned to this card.

## Sources

- [Microsoft Store Windows Photo Viewer](https://www.microsoft.com/bg-bg/p/windows-photo-viewer/9wzdncrfjbh4) (First party; exact ranked identity)
- [Microsoft IT Pro updated Photos experience](https://techcommunity.microsoft.com/blog/Windows-ITPro-blog/coming-to-windows-11-an-updated-photos-experience/4564903) (First party; product scope)
- [Windows Experience Blog](https://blogs.windows.com/windowsexperience/2026/10/15/meet-the-new-photos-app-on-windows-11/) (First party; updated experience)
- [Feex Photos.exe review](https://feex.it/wiki/process/photos.exe/) (Third party; 2026 process/path observation)
- [Digital Citizen package location](https://www.digitalcitizen.life/start-photos-app-windows-10/) (Third party; package directory)
