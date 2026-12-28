---
title: Movies & TV
slug: movies-and-tv
category: media
summary: Microsoft Windows app for playing local videos and viewing compatible film or TV content associated with a Microsoft account.
vendor: Microsoft Corporation
website: https://apps.microsoft.com/detail/9wzdncrfj3p2
chart_aliases:
- source_type: windows
  source_id: 9WZDNCRFJ3P2
  name: Movies & TV
  identity_source: https://www.microsoft.com/en-mt/p/movies-tv/9wzdncrfj3p2
  corroboration_source: https://www.file.net/process/video.ui.exe.html
  scope_note: The independent process inventory maps Video.UI.exe in package Microsoft.ZuneVideo to this exact Store ID; historical versioned paths require current endpoint confirmation.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store product 9WZDNCRFJ3P2, package family Microsoft.ZuneVideo; Windows media-app versions and feature availability vary.
  source: https://apps.microsoft.com/detail/9wzdncrfj3p2
  source_party: first-party
indicators:
  binaries:
  - value: Video.UI.exe
    role: Movies & TV main process observed inside the Microsoft.ZuneVideo Windows Store package.
    source: https://www.file.net/process/video.ui.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.ZuneVideo_
    role: Version-independent package prefix for observed Store-installed Video.UI.exe images; verify present package version.
    source: https://www.file.net/process/video.ui.exe.html
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Movies & TV

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Movies+and+TV). NVD search did not establish an exact CPE for the reviewed Movies & TV product. Similar names and other editions are excluded.

## Application brief

[Movies & TV](https://apps.microsoft.com/detail/9wzdncrfj3p2) is a Microsoft Store media app for opening compatible local video files and viewing supported film or television content. Microsoft has also used **Films & TV** and **Zune Video** names for parts of this product line. That naming history explains the `Microsoft.ZuneVideo` package family and `Video.UI.exe` image in endpoint data; it does not make every media-related Windows process the same app. The exact chart item is Store product `9WZDNCRFJ3P2`.

## Operating system support

The reviewed application is a **Windows** Store package. No native macOS or Linux build is asserted for this Store identity. Windows media capabilities can depend on installed codecs, account entitlements, DRM components, and operating-system version; those dependencies should be inventoried separately from this package.

## Endpoint footprint

An [independent process inventory](https://www.file.net/process/video.ui.exe.html) documents `Video.UI.exe` under `C:\Program Files\WindowsApps\Microsoft.ZuneVideo_3.6.15361.0_x64__8wekyb3d8bbwe\` and explicitly maps package `Microsoft.ZuneVideo_8wekyb3d8bbwe` to Microsoft Store ID `9WZDNCRFJ3P2`. Other listed versions preserve the same package family. The catalog therefore pairs the image name with the version-independent WindowsApps prefix. The reported path is historical, and a generic `Video.UI.exe` or stale package folder does not prove a current, authorized installation. Confirm live package identity, version, executable path, and signer on the endpoint.

## Network telemetry

Local video playback may be offline. Account-linked content, Store licensing, artwork, updates, or DRM may contact Microsoft services, but the reviewed sources did not establish a stable destination exclusive to this app. Microsoft Store or `microsoft.com` DNS alone is not a Movies & TV installation signal. If network activity matters, correlate the destination and time with `Video.UI.exe`, the package family, account context, and the video or service being accessed.

## Signing certificates

The publisher of the Store item is **Microsoft Corporation**, but no current `Video.UI.exe` leaf certificate subject, serial, or thumbprint was verified from the reviewed public sources. A Microsoft publisher label or WindowsApps path is not cryptographic proof. Check the installed MSIX publisher and file signature before using signing as an independent detection condition.

## Company and iconography

[Microsoft's corporate facts page](https://news.microsoft.com/facts-about-microsoft/) says the company was founded in **1975** in the **United States** and incorporated in 1981. These are publisher dates, not the launch date of Movies & TV. The [Store listing](https://apps.microsoft.com/detail/9wzdncrfj3p2) supplies the current product name and iconography reference. Older Zune and Films & TV graphics may reflect related historical branding; use package identity for endpoint matching.

## Analyst notes

The WindowsApps package family provides stronger attribution than the filename alone. Distinguish app installation, process execution, local playback, and account-backed content access in a hunt. A process event is a presence lead, not evidence of suspicious media content or exfiltration. Validate the installed edition and active media format before linking a codec or Windows platform advisory to this app.

## TPRM intake considerations

**Potential risk.** Video and subtitle parsing can expose the endpoint to malformed files, while purchased or streamed content may involve account, licensing, telemetry, and DRM data flows. Windows platform components and codecs can change the attack surface independently of the Store app.

**Questions and evidence to request.** Confirm the business reason for the app, permitted media sources and content classes, package version and update owner, Store deployment policy, account and purchase controls, media caching, codec inventory, logging, signing verification, and support lifecycle. Determine whether enterprise data can be opened or exported through the app and how account access, cached content, and local settings are removed at offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:23:42Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security, malware, or threat-intelligence report was verified as specifically discussing this **Movies & TV / Microsoft.ZuneVideo** Store product. General Windows media-decoder or Zune-era research is not automatically a finding against the reviewed build.

## Sources

- [Microsoft Store product 9WZDNCRFJ3P2 and current iconography](https://apps.microsoft.com/detail/9wzdncrfj3p2) (First party)
- [Independent process, Store package path, and exact product-ID mapping](https://www.file.net/process/video.ui.exe.html) (Third party)
- [Microsoft corporate founding and location facts](https://news.microsoft.com/facts-about-microsoft/) (First party)
- [NVD product CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20Movies%20TV) (Third party)
