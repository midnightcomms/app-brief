---
title: HP Accessory Center
slug: hp-accessory-center
category: utilities
summary: HP client for pairing, configuring and updating supported Bluetooth and USB input accessories.
vendor: HP Inc.
website: https://support.hp.com/gb-en/document/ish_6353060-6336457-16
chart_aliases:
- source_type: windows
  source_id: 9P87FCQVTC59
  name: HP Accessory Center
  identity_source: https://www.microsoft.com/en-us/p/hp-accessory-center/9p87fcqvtc59
  corroboration_source: https://www.hp.com/us-en/shop/reviews/hp-460-multi-device-bluetooth-keyboard
  scope_note: Exact HP Accessory Center Microsoft Store Windows package AD2F1837.HPAccessoryCenter_v10z8vjag6ke6;
    macOS App Store client and device firmware are separate scope.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Windows 10 and 11 Store package; reviewed detector uses its specific package family.
  source: https://support.hp.com/gb-en/document/ish_6353060-6336457-16
  source_party: first-party
- name: macOS
  scope: Separate Mac App Store application supported by HP; native image and bundle identity not reviewed.
  source: https://support.hp.com/gb-en/document/ish_6353060-6336457-16
  source_party: first-party
indicators:
  binaries:
  - value: HPAccessoryCenter.exe
    role: Desktop Bridge startup image named in a product-family-specific manifest; require Store package path
    source: https://stackoverflow.com/questions/57461654/programatically-control-application-auto-start-c-c
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\AD2F1837.HPAccessoryCenter_*__v10z8vjag6ke6\HPAccessoryCenter\HPAccessoryCenter.exe
    role: Store family plus manifest-relative executable path; version-tolerant derived image guard
    source: https://stackoverflow.com/questions/57461654/programatically-control-application-auto-start-c-c
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# HP Accessory Center

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HP+Accessory+Center). NVD search did not establish an exact CPE for the reviewed HP Accessory Center product. Similar names and other editions are excluded.

## Application brief

[HP's product guide](https://support.hp.com/gb-en/document/ish_6353060-6336457-16) describes HP Accessory Center (HPAC) as a desktop client for supported HP Bluetooth and USB mice, keyboards and other accessories. It can pair devices, adjust button mappings and shortcuts, and expose device-specific settings and firmware workflows. HP says the Windows edition is delivered through Microsoft Store; an [HP product Q&A](https://www.hp.com/us-en/shop/reviews/hp-460-multi-device-bluetooth-keyboard) links directly to this exact Store ID. Hardware support varies by accessory model.

## Operating system support

HP documents **Windows 10/11 and macOS 10.13 or later**. The reviewed endpoint image here is the Windows Store package. The Mac App Store edition has a separate package identity that has not been resolved to a native process and path, so it has no detector in this brief.

## Endpoint footprint

The [catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P87FCQVTC59?market=US&languages=en-US) identifies Store family `AD2F1837.HPAccessoryCenter_v10z8vjag6ke6`. A [product-family-specific Desktop Bridge manifest excerpt](https://stackoverflow.com/questions/57461654/programatically-control-application-auto-start-c-c) names `AD2F1837.HPAccessoryCenter` and its startup executable `HPAccessoryCenter\HPAccessoryCenter.exe`; combining this relative image with the catalog family yields `C:\Program Files\WindowsApps\AD2F1837.HPAccessoryCenter_*__v10z8vjag6ke6\HPAccessoryCenter\HPAccessoryCenter.exe`. The excerpt is from 2019 and does not prove the latest package retained that layout. Verify a current installed package on a device before treating an absence as meaningful. Process name alone can be imitated.

The separately distributed macOS edition has no reviewed process and installed image path in this package-scoped brief.

## Network telemetry

Accessory setup may reach HP software, account or firmware endpoints, and pairing may occur over local Bluetooth or USB without a remote connection. The sources here do not establish a stable, product-specific hostname for this exact package. No standalone network indicator is generated. Correlate any update traffic with package image, device model and approved firmware release.

## Signing certificates

The [catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P87FCQVTC59?market=US&languages=en-US) lists an opaque package certificate CN (`ED346674-0FA1-4272-85CE-3187C9C86E26`). **HP Inc.** is the human-readable catalog publisher, but a current executable leaf certificate subject, issuer, serial, expiry and fingerprint were not established. Verify package and executable signatures on the installed Store build; do not treat the opaque CN as a human signer name.

## Company and iconography

The [HP announcement](https://www.hp.com/us-en/newsroom/press-releases/2015/hp-inc--ushers-in-new-era-of-innovation--empowers-everyone--ever.html) dates the public launch of **HP Inc.** as a separately listed company to **2015** in Palo Alto, California, United States, after separation from Hewlett-Packard Company. HP's predecessor dates to 1939; that should not be conflated with HP Inc.'s 2015 formation. The Store listing uses HP accessory branding; package family, device compatibility and signer provide stronger identity evidence than an icon.

## Analyst notes

Presence does not show which accessory was configured or whether firmware changed. Review package version, accessory model, connected device IDs, user and update events. The source for the executable is historical and should be rechecked on current deployments.

## TPRM intake considerations

**Potential risk.** The client can change input-device behavior and may install accessory firmware. An unauthorized or compromised update path could affect user input, hardware availability or device trust. Local accessory telemetry and account-linked support may also have privacy implications.

**Questions and evidence to request.** Determine supported models and firmware channels, whether firmware images are signed, what settings and telemetry are transmitted, whether cloud accounts are required, and how enterprise administrators can restrict or audit changes. Request security assurance, support lifecycle, incident notification, privacy/subprocessor terms and a current signer inventory for each OS edition.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:29:17Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month story was established as a compromise of this exact Store client. Reports about other HP software or OMEN products do not establish HPAC exposure.

## Sources

- [Exact Store listing](https://www.microsoft.com/en-us/p/hp-accessory-center/9p87fcqvtc59) (Store platform; ranked identity; reviewed 2026-12-28T16:28:38Z)
- [Exact Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P87FCQVTC59?market=US&languages=en-US) (Store platform; package family and publisher; reviewed 2026-12-28T16:28:38Z)
- [HP Accessory Center guide](https://support.hp.com/gb-en/document/ish_6353060-6336457-16) (First party; function, OS support and Store channel; reviewed 2026-12-28T16:28:38Z)
- [HP product Q&A](https://www.hp.com/us-en/shop/reviews/hp-460-multi-device-bluetooth-keyboard) (First party; exact Store ID; reviewed 2026-12-28T16:28:38Z)
- [Historical Desktop Bridge manifest excerpt](https://stackoverflow.com/questions/57461654/programatically-control-application-auto-start-c-c) (Third party; package identity and relative executable image; reviewed 2026-12-28T16:28:38Z)
- [HP Inc. launch announcement](https://www.hp.com/us-en/newsroom/press-releases/2015/hp-inc--ushers-in-new-era-of-innovation--empowers-everyone--ever.html) (First party; 2015 US company formation; reviewed 2026-12-28T16:28:38Z)
