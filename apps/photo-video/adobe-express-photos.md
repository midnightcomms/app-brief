---
title: Adobe Express Photos
slug: adobe-express-photos
category: photo-video
summary: Windows photo and screenshot editor formerly branded Photoshop Express.
vendor: Adobe
website: https://www.adobe.com/express/photos
updated: '2026-12-07'
updated_utc: '2026-12-07T04:02:07Z'
supported_os:
- name: Windows
  scope: Microsoft Store product 9WZDNCRFJ27N; other distributions or client variants require separate
    evidence.
  source: https://www.microsoft.com/en-us/p/adobe-express-photos-formerly-photoshop-express/9wzdncrfj27n
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: PSExpressBroker.exe
    role: Product-scoped Windows Store executable
    source: https://forum.viry.cz/viewtopic.php?sid=317be2d4c9960411cc560294b3330847&t=160722
    source_party: third-party
  - value: ExpressPrtScBackgroundApp.exe
    role: Background component in same Store package
    source: https://forum.viry.cz/viewtopic.php?sid=317be2d4c9960411cc560294b3330847&t=160722
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\AdobeSystemsIncorporated.AdobePhotoshopExpress_
    role: Versioned Windows Store package root; verify family suffix
    source: https://forum.viry.cz/viewtopic.php?sid=317be2d4c9960411cc560294b3330847&t=160722
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
chart_aliases:
- source_type: windows
  source_id: 9WZDNCRFJ27N
  name: Adobe Express Photos (formerly Photoshop Express)
  identity_source: https://www.microsoft.com/en-us/p/adobe-express-photos-formerly-photoshop-express/9wzdncrfj27n
  corroboration_source: https://www.adobe.com/express/photos
  scope_note: The chart listing uses Adobe Express Photos (formerly Photoshop Express); this brief uses
    Adobe Express Photos for the same exact Store product ID. Endpoint indicators below are scoped to
    this package.
---

# Adobe Express Photos

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Adobe+Express+Photos). No CPE was verified for this exact Windows Store package; broader vendor or product records require affected-build matching.

## Application brief

Adobe Express Photos edits images and screenshots, with crop, annotation, background removal, and optional AI tools. Adobe confirms a native Windows Store app. Store ID 9WZDNCRFJ27N retains the AdobePhotoshopExpress package name after the rename; browser Adobe Express and full Photoshop are distinct. [Store identity](https://www.microsoft.com/en-us/p/adobe-express-photos-formerly-photoshop-express/9wzdncrfj27n) (third-party distributor metadata).

## Endpoint footprint

A 2026 FRST diagnostic shows PSExpressBroker.exe and ExpressPrtScBackgroundApp.exe under AdobeSystemsIncorporated.AdobePhotoshopExpress_6.2.0.0_x64__ynb6jyjzte8ga. They are broker and screenshot background components, not proof that the foreground editor ran or an image was uploaded. [Endpoint source](https://forum.viry.cz/viewtopic.php?sid=317be2d4c9960411cc560294b3330847&t=160722). Hunt for the exact executable only with path prefix C:\Program Files\WindowsApps\AdobeSystemsIncorporated.AdobePhotoshopExpress_; validate full package family, signer, and installed version before attributing an event.

## Operating system support

The reviewed identity is the Windows Store product [9WZDNCRFJ27N](https://www.microsoft.com/en-us/p/adobe-express-photos-formerly-photoshop-express/9wzdncrfj27n). This card does not infer a macOS or Linux native client from the same service or brand.

## Network telemetry

Adobe says local edits need not upload every image, while AI features and send-to-Express can use online services. No app-exclusive host was verified; distinguish local editing from cloud processing with account and process telemetry.

## Signing certificates

The Store publisher and package identity are known, but no current executable leaf certificate fingerprint or independently verified signer subject was established. Verify the installed AppX and PE signature before a signer policy.

## Company and iconography

Adobe was founded in the United States in 1982. Its current product page and Store listing show Express Photos iconography, while the package still uses PhotoshopExpress as a technical identity. [Product or company source](https://www.adobe.com/express/photos) (first party).

## Analyst notes

Installation, launch, account sign-in, and content use are separate observations. The guarded package executable supports the narrower endpoint-presence claim. Confirm registration, version, file signature, user context, and service logs before drawing behavioral conclusions.

## TPRM intake considerations

**Potential risk.** Screenshots and photos can capture confidential or regulated data. Optional AI and send-to-Express workflows can transfer images to hosted services. Enterprise bundling with Acrobat can change inventory unexpectedly.

**Questions and evidence to request.** Confirm screenshot policy, data classification, AI enablement, cloud terms, deployment scope, DLP, licensing, audit logs, and patch management.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:45:31Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month article was verified as specifically assessing this exact Windows Store package. Broader vendor, platform, and similarly named product stories need component and version matching before inclusion.

## Sources

- [Store listing](https://www.microsoft.com/en-us/p/adobe-express-photos-formerly-photoshop-express/9wzdncrfj27n) (Third party)
- [Microsoft package metadata](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRFJ27N?market=US&languages=en-US) (Third party)
- [Executable evidence](https://forum.viry.cz/viewtopic.php?sid=317be2d4c9960411cc560294b3330847&t=160722) (Third party)
- [Product or company source](https://www.adobe.com/express/photos) (First party)
- [NVD CPE lookup](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Adobe+Express+Photos) (Third party)
