---
title: Microsoft Clipchamp
slug: microsoft-clipchamp
category: multimedia
summary: Microsoft's browser-backed video editor for recording, timeline editing, captions, and exporting personal or work media.
vendor: Microsoft
website: https://support.microsoft.com/en-us/clipchamp
updated: '2026-12-07'
updated_utc: '2026-12-07T03:02:20Z'
supported_os:
- name: Windows
  scope: Native Microsoft Store desktop app 9P1J8S7CCWWT on Windows 10 and 11; the same editor is also accessible in a supported browser.
  source: https://support.microsoft.com/en-au/clipchamp/how-to-edit-a-video-in-clipchamp
  source_party: first-party
- name: macOS
  scope: Supported browser editor in Edge or Chrome; no native macOS binary is attributed to this Windows Store package.
  source: https://support.microsoft.com/en-au/clipchamp/how-to-edit-a-video-in-clipchamp
  source_party: first-party
- name: Linux
  scope: Supported browser editor in Edge or Chrome; no native Linux binary is attributed to this Windows Store package.
  source: https://support.microsoft.com/en-au/clipchamp/how-to-edit-a-video-in-clipchamp
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: Clipchamp.exe
    role: Main Windows desktop application observed in a Store-package crash report
    source: https://learn.microsoft.com/en-us/answers/questions/5336185/clipchamp-will-not-launch-repair-reset-to-no-luck
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Clipchamp.Clipchamp_
    role: Versioned Windows Store package root for the observed Clipchamp.exe, with package family yxz26nhyzhsrt
    source: https://learn.microsoft.com/en-us/answers/questions/5336185/clipchamp-will-not-launch-repair-reset-to-no-luck
    source_party: third-party
  domains:
  - value: app.clipchamp.com
    role: Official web editor host shared with browser sessions; context only and not proof of the Windows desktop package
    detect: false
    source: https://support.microsoft.com/en-au/clipchamp/how-to-edit-a-video-in-clipchamp
    source_party: first-party
  certificates: []
recent_research: []
---

# Microsoft Clipchamp

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Clipchamp). No exact NVD CPE was verified for the Clipchamp.Clipchamp Windows Store app; Microsoft 365, Edge WebView2, OneDrive, and Windows CVEs have separate product scope.

## Application brief

[Microsoft Clipchamp](https://support.microsoft.com/en-gb/clipchamp/windows-photos-app/create-films-with-a-video-editor) is the Windows video editor for combining clips, images, effects, text, music, screen and webcam recordings, and exports. The Store package [9P1J8S7CCWWT](https://www.microsoft.com/en-us/p/microsoft-clipchamp/9p1j8s7ccwwt) is a desktop entry point to an editor that also runs in Edge or Chrome at `app.clipchamp.com`. Microsoft [distinguishes personal from work and school accounts](https://support.microsoft.com/en-us/clipchamp/changes-to-accessing-clipchamp-through-its-windows-app); the signed-in account determines which project space opens. This is a media-processing and cloud-collaboration workflow, not just a local trim utility.

## Endpoint footprint

A [user-supplied Windows Application Error event on Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5336185/clipchamp-will-not-launch-repair-reset-to-no-luck) records `Clipchamp.exe` at `C:\Program Files\WindowsApps\Clipchamp.Clipchamp_3.1.10920.0_neutral__yxz26nhyzhsrt\Clipchamp.CLI\Clipchamp.exe`, with the same AppX package full name. The generated hunts require both `Clipchamp.exe` and the `Clipchamp.Clipchamp_` Store path prefix. Verify the full family suffix and installed version because the 2024 crash report establishes a layout, not the current build.

[Microsoft's storage guide](https://support.microsoft.com/en-us/clipchamp/why-does-clipchamp-store-temporary-files-on-my-computer) places desktop-app state under `C:\Users\<user>\AppData\Local\Packages\Clipchamp.Clipchamp_yxz26nhyzhsrt\`, including temporary media in `LocalState\EBWebView\Default\IndexedDB`. This is per-user project/cache data, not the process executable path; it is described here rather than emitted as a broad `C:\Users\` detector. A browser editor session on macOS or Linux has no reviewed product-specific executable path, so those OS entries are access modes and research gaps for endpoint hunting.

## Operating system support

Microsoft [supports the Windows 10 and 11 desktop app](https://support.microsoft.com/en-au/clipchamp/how-to-edit-a-video-in-clipchamp) and a browser editor on Windows, macOS, and Linux. The Mac and Linux browser modes do not imply installation of this Windows Store package; look for authorized account and browser activity separately. Clipchamp's Windows app is [updated through Microsoft Store](https://support.microsoft.com/en-us/clipchamp/make-sure-clipchamp-works-well-for-you).

## Network telemetry

For [work and school projects](https://support.microsoft.com/en-us/clipchamp/how-clipchamp-stores-and-processes-media-files-in-editing-projects), the editor processes core media operations on the client while OneDrive or SharePoint stores `.clipchamp` project files, Assets, and Exports. The app retrieves media into a local temporary cache while editing and can upload finished exports. Personal-account backup settings differ. `app.clipchamp.com` identifies the web entry point but is shared with browser use, so it is context only. The generated network hunt is process-and-path attributed and does not treat a Microsoft or Clipchamp hostname alone as proof of the Store app.

## Signing certificates

The [Store listing](https://www.microsoft.com/en-us/p/microsoft-clipchamp/9p1j8s7ccwwt) names Microsoft Corp. as the product publisher. Neither that listing nor the reviewed crash report establishes the installed `Clipchamp.exe` Authenticode subject, serial, or fingerprint. Confirm the package and executable signature on a managed endpoint before allowlisting; publisher metadata is a different claim from signer observation.

## Company and iconography

[Microsoft's company facts](https://news.microsoft.com/facts-about-microsoft/) place its founding in 1975 in the United States. A [Microsoft Australia impact report](https://news.microsoft.com/wp-content/uploads/prod/sites/66/2023/06/Australia_Impact-Summary-2023_FINAL.pdf) describes Clipchamp as a Brisbane-based company acquired in 2021; the product's Australian origin is distinct from current publisher Microsoft. The [Store listing](https://www.microsoft.com/en-us/p/microsoft-clipchamp/9p1j8s7ccwwt) and [Microsoft's Windows editor guide](https://support.microsoft.com/en-gb/clipchamp/windows-photos-app/create-films-with-a-video-editor) show the product icon; this catalog links to those authoritative references rather than copying artwork.

## Analyst notes

Installation, launching the editor, signing into a personal or work tenant, editing a project, and exporting it are separate events. Correlate package registration, `Clipchamp.exe` process and path, account context, project or `.clipchamp` files, local media cache, OneDrive/SharePoint audit logs, and export activity. The per-user cache can contain copies of sensitive video, audio, and images. Avoid treating browser traffic to `app.clipchamp.com` as a native-app indicator.

## TPRM intake considerations

**Potential risk.** Screen and webcam recording can capture confidential content, while project assets and exports can move to personal or enterprise cloud storage. Client-side media processing does not mean the workflow is wholly local; Microsoft documents OneDrive/SharePoint storage for work projects and temporary local copies.

**Questions and evidence to request.** Determine whether personal accounts are allowed, which tenant owns work projects, whether source media or exports may contain regulated data, storage region, retention, sharing and external collaboration settings, OneDrive/SharePoint access controls, recording permissions, AI feature and stock-media terms, incident notification, and administrative update policy. Confirm local cache cleanup and offboarding procedures. Review the exact Store package and signature before making an endpoint exception.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T02:50:35Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware research published in the past six months was verified as specifically discussing this Clipchamp Windows Store package. General Microsoft, OneDrive, or browser advisories are not assigned to it.

## Sources

- [Microsoft Clipchamp Windows editor overview](https://support.microsoft.com/en-gb/clipchamp/windows-photos-app/create-films-with-a-video-editor) (First party)
- [Microsoft Clipchamp OS and access modes](https://support.microsoft.com/en-au/clipchamp/how-to-edit-a-video-in-clipchamp) (First party)
- [Microsoft personal versus work account behavior](https://support.microsoft.com/en-us/clipchamp/changes-to-accessing-clipchamp-through-its-windows-app) (First party)
- [Microsoft local temporary storage and package family](https://support.microsoft.com/en-us/clipchamp/why-does-clipchamp-store-temporary-files-on-my-computer) (First party)
- [Microsoft work-project storage and processing](https://support.microsoft.com/en-us/clipchamp/how-clipchamp-stores-and-processes-media-files-in-editing-projects) (First party)
- [Microsoft Store identity](https://www.microsoft.com/en-us/p/microsoft-clipchamp/9p1j8s7ccwwt) (Third party; Store metadata)
- [Store executable and package crash observation](https://learn.microsoft.com/en-us/answers/questions/5336185/clipchamp-will-not-launch-repair-reset-to-no-luck) (Third party, user diagnostic)
- [Microsoft company facts](https://news.microsoft.com/facts-about-microsoft/) (First party)
- [Microsoft Australia Clipchamp acquisition context](https://news.microsoft.com/wp-content/uploads/prod/sites/66/2023/06/Australia_Impact-Summary-2023_FINAL.pdf) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Clipchamp) (Third party)
