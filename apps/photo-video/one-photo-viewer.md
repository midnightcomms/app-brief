---
title: One Photo Viewer
slug: one-photo-viewer
category: photo-video
summary: Windows image viewer and light editor for local photos, slideshows, format conversion, crop, rotation, color changes, and printing.
vendor: Elliptic Phenomena
website: https://onephotoviewer.com/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:43:48Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Free Microsoft Store product 9PM6W4F0XW3H on Windows 10/11, plus a separately installed legacy version for Windows 7/8 and optionally 10/11; Pro is a different Store product.
  source: https://onephotoviewer.com/download/
  source_party: first-party
indicators:
  binaries:
  - value: One Photo Viewer.exe
    role: Main executable observed in the developer's legacy installer channel; the exact Store package executable name remains to be confirmed
    source: https://www.advanceduninstaller.com/One-Photo-Viewer-32a069b21755eabe428a8700576493f5-application.htm
    source_party: third-party
  - value: Uninstall OPV.exe
    role: Legacy installer uninstaller, not an application presence process
    source: https://www.advanceduninstaller.com/One-Photo-Viewer-32a069b21755eabe428a8700576493f5-application.htm
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\48914EllipticPhenomena.OnePhotoViewer_
    role: Free Microsoft Store package family observed in independent Windows software inventories; version and architecture vary
    source: https://www.bleepingcomputer.com/forums/t/805014/not-sure-what-has-happened/
    source_party: third-party
    detect: false
  - value: C:\Program Files\One Photo Viewer\
    role: Legacy direct-installer directory observed with the main executable; this is separate from the Store package
    source: https://www.advanceduninstaller.com/One-Photo-Viewer-32a069b21755eabe428a8700576493f5-application.htm
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
chart_aliases:
- source_type: windows
  source_id: 9PM6W4F0XW3H
  name: One Photo Viewer
  identity_source: https://www.microsoft.com/en-us/p/one-photo-viewer/9pm6w4f0xw3h
  corroboration_source: https://onephotoviewer.com/download/
  scope_note: The developer explicitly links the free Store item and a separate Windows 7/8 legacy installer for the same One Photo Viewer product. The reviewed process/path is from the conventional installer; the current free Store package executable remains unmeasured. The Pro edition is a different product and is excluded.
---

# One Photo Viewer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=One%20Photo%20Viewer). Exact-name NVD CPE and CVE keyword searches returned zero records on 2026-12-29. Other platform, web, and similarly named products are excluded; this is not evidence of no vulnerabilities.

## Application brief

[One Photo Viewer](https://onephotoviewer.com/) displays local images in a configurable, low-chrome window. It supports folder navigation, slideshows, printing, crop, resize, rotation, color changes, clipboard operations, GIF creation, and conversion to common formats. RAW, HEIC, WebP, and AVIF handling may depend on separately installed Windows codecs; the viewer's presence does not prove those extensions are installed. The free edition is advertised without ads; a separate Pro edition adds a toolbar and thumbnail panel. The [developer's download page](https://onephotoviewer.com/download/) links the free Microsoft Store product **9PM6W4F0XW3H** and a separate legacy installer.

## Operating system support

- **Windows 10/11:** The developer recommends the [Microsoft Store edition](https://onephotoviewer.com/download/) for these systems. Independent [software inventory](https://www.bleepingcomputer.com/forums/t/805014/not-sure-what-has-happened/) observes the free package family `48914EllipticPhenomena.OnePhotoViewer_` in `WindowsApps`.
- **Windows 7/8:** The developer maintains a legacy installer, also usable on Windows 10/11, from the same [download page](https://onephotoviewer.com/download/). This installer uses a conventional Program Files directory and may have different signing and update behavior. No macOS or Linux desktop edition was established.

## Endpoint footprint

A [third-party installed-program analysis](https://www.advanceduninstaller.com/One-Photo-Viewer-32a069b21755eabe428a8700576493f5-application.htm) identifies `One Photo Viewer.exe` and `Uninstall OPV.exe` under `C:\Program Files\One Photo Viewer\` for the legacy installer. The [developer's administrator guidance](https://onephotoviewer.com/how-to/) independently names `One Photo Viewer.exe` in that folder. An unrelated [Windows diagnostic inventory](https://www.bleepingcomputer.com/forums/t/805014/not-sure-what-has-happened/) records the Store package under `C:\Program Files\WindowsApps\48914EllipticPhenomena.OnePhotoViewer_1.18.1.0_neutral__8w313s78tpvfc`; an earlier [inventory](https://www.bleepingcomputer.com/forums/t/783589/sick-to-death-of-windows/page-2) shows the same family at version 1.17.2.0. The generated Windows process hunt uses the observed legacy executable and its installation directory. The Store path is directly observed, but the Store build's executable name remains unverified, so no Store-specific process detection is asserted. The Pro package uses a distinct `OnePhotoViewerPro_` family and is excluded.

## Network telemetry

The [developer privacy policy](https://onephotoviewer.com/policy/) says the app does not collect or send personal information and accesses images chosen by the user. Store delivery, codec installation, and visits to the developer website may still generate network traffic from other processes. No app-exclusive network destination was verified, and this card creates no domain-only detection. Local file opens, image edits, and saved output are more relevant telemetry for use than remote hostnames.

## Signing certificates

The Store lists **Elliptic Phenomena** as publisher. The legacy install analysis attributes the application to **Jonas Selling**; the [developer release notes](https://onephotoviewer.com/download/) say a 2021 legacy installer was signed and that a 2025 version lacked a digital signature before a follow-up fix. Those are release and channel observations, not a current Store certificate sample. No current leaf signer, serial, or fingerprint was validated, so signer detections remain disabled.

## Company and iconography

The Store and independent inventory identify **Elliptic Phenomena** as the package publisher; third-party installer records name **Jonas Selling** as developer. The project uses a simple photo-viewing logo and interface screenshots on its [official site](https://onephotoviewer.com/). A corporate founding year and country of incorporation for Elliptic Phenomena were not established. The project has published [release notes dating to 2018](https://onephotoviewer.com/download/), but product history is not a company founding date. Verify Store ID, package family, and installed signature rather than relying on a generic image-viewer icon.

## Analyst notes

The free Store package, paid Pro Store package, and legacy installer are related products with different packaging. Only the **free Store ID 9PM6W4F0XW3H** is the chart identity. The developer links the Store item and legacy download for the same product. The process-plus-path hunt covers the observed legacy binary only; capture a current Store package file inventory to confirm its main executable. A WindowsApps folder alone indicates package installation, not that photos were opened or changed.

## TPRM intake considerations

**Potential risk.** The application processes local images that may contain personal information, protected documents, location metadata, or sensitive screenshots. User-initiated conversion and save operations can create additional copies. Codec extensions and the legacy installer introduce separate update and signing paths.

**Questions and evidence to request.** Identify who needs the viewer, allowed image sources and output locations, supported codecs, handling of EXIF and GPS metadata, default file associations, whether Pro is approved, Store versus legacy deployment policy, version update mechanism, signer verification, crash-log handling, and the privacy/data-processing claims for the exact deployed build.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:43:48Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware or security research story was verified as specifically discussing **One Photo Viewer by Elliptic Phenomena**. Generic “photo viewer” malware reports and download-site safety badges are insufficient for this product attribution.

## Sources

- [Developer overview, features, and screenshots](https://onephotoviewer.com/) (First party)
- [Developer download page and exact free Store link](https://onephotoviewer.com/download/) (First party)
- [Developer admin guidance for legacy executable](https://onephotoviewer.com/how-to/) (First party)
- [Store package family in Windows software inventory](https://www.bleepingcomputer.com/forums/t/805014/not-sure-what-has-happened/) (Third party)
- [Legacy installer executable and folder inventory](https://www.advanceduninstaller.com/One-Photo-Viewer-32a069b21755eabe428a8700576493f5-application.htm) (Third party)
- [Developer privacy policy](https://onephotoviewer.com/policy/) (First party)
- [NVD CPE query](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=One%20Photo%20Viewer) (Third party)
