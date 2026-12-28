---
title: OMEN Gaming Hub
slug: omen-gaming-hub
category: gaming
summary: HP utility for OMEN gaming hardware settings, performance monitoring, device lighting, profiles and game
  management.
vendor: HP Inc.
website: https://support.hp.com/gb-en/document/ish_3912817-3737596-16
chart_aliases:
- source_type: windows
  source_id: 9NQDW009T0T5
  name: OMEN Gaming Hub
  identity_source: https://www.microsoft.com/en-us/p/omen-gaming-hub/9nqdw009t0t5
  corroboration_source: https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao/ji-qiu-guang-ying-jing6MAX-de-bi-zhi/td-p/1064584
  scope_note: Exact Microsoft Store OMENCommandCenter Windows family AD2F1837.OMENCommandCenter_v10z8vjag6ke6; helper
    SDK, drivers and hardware services are separate components.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Windows 10 and 11; reviewed Microsoft Store package image for OMEN Gaming Hub.
  source: https://support.hp.com/gb-en/document/ish_3912817-3737596-16
  source_party: first-party
indicators:
  binaries:
  - value: HP.Omen.OmenCommandCenter.exe
    role: Historically observed Store package primary image; require package path
    source: https://h30434.www3.hp.com/t5/Gaming-Desktops/Omen-Command-Center-no-longer-comes-up-on-desktop/td-p/7254275
    source_party: third-party
  - value: OmenCommandCenterBackground.exe
    role: Historically observed Store background image; require package path
    source: https://h30434.www3.hp.com/t5/Gaming-Desktops/HP-Omen-Command-Centre-will-not-launch/m-p/7096997
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\AD2F1837.OMENCommandCenter_*__v10z8vjag6ke6\win32\HP.Omen.OmenCommandCenter.exe
    role: Primary Store image from HP community event log; version-tolerant historical path
    source: https://h30434.www3.hp.com/t5/Gaming-Desktops/Omen-Command-Center-no-longer-comes-up-on-desktop/td-p/7254275
    source_party: third-party
  - value: C:\Program Files\WindowsApps\AD2F1837.OMENCommandCenter_*__v10z8vjag6ke6\win32\OmenCommandCenterBackground.exe
    role: Background Store image from HP community event log; version-tolerant historical path
    source: https://h30434.www3.hp.com/t5/Gaming-Desktops/HP-Omen-Command-Centre-will-not-launch/m-p/7096997
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# OMEN Gaming Hub

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:hp:omen_gaming_hub:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OMEN+Gaming+Hub). NVD names the OMEN Gaming Hub application family; verify edition, installed package, and affected version before CVE attribution.

## Application brief

[HP's OMEN guide](https://support.hp.com/gb-en/document/ish_3912817-3737596-16) describes a gaming management client for performance profiles, system vitals, game library, network prioritization, lighting, mouse macros and model-dependent tuning. HP says it can run on Windows 10/11 PCs, while capabilities depend on associated OMEN hardware and installed drivers. An [HP community support page](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao/ji-qiu-guang-ying-jing6MAX-de-bi-zhi/td-p/1064584) links the exact Store ID.

## Operating system support

The reviewed native client is **Windows 10/11**. HP does not establish a macOS or Linux OMEN Gaming Hub endpoint in the referenced product guide. The supporting SDK and hardware services should be inventoried separately when deployed.

## Endpoint footprint

The [catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NQDW009T0T5?market=US&languages=en-US) identifies the exact package family. Product-scoped event logs posted to HP's support forum show `HP.Omen.OmenCommandCenter.exe` at `C:\Program Files\WindowsApps\AD2F1837.OMENCommandCenter_9.2.6.0_x64__v10z8vjag6ke6\win32\HP.Omen.OmenCommandCenter.exe` and [`OmenCommandCenterBackground.exe`](https://h30434.www3.hp.com/t5/Gaming-Desktops/HP-Omen-Command-Centre-will-not-launch/m-p/7096997) in the same Store family at version 7.5.1.0. Those historical images support version-tolerant package guards. The latest catalog package is substantially newer; verify whether both images still exist before assuming the historical path layout applies. OMEN SDK services and drivers outside WindowsApps are related but do not satisfy this Store selector.

## Network telemetry

Account sign-in, game catalogs, deals, update checks and online integrations may contact HP or partner services. The reviewed sources do not establish a stable, exact hostname uniquely attributable to the Store image. No standalone domain detector is generated. Correlate any service traffic with the package image, account and hardware model.

## Signing certificates

The [Store catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NQDW009T0T5?market=US&languages=en-US) supplies opaque package publisher CN `ED346674-0FA1-4272-85CE-3187C9C86E26` and human-readable publisher **HP Inc.**; these are not an observed current executable leaf certificate. Verify signer subject, issuer, chain and fingerprint for the installed package and each SDK/driver component independently.

## Company and iconography

The [HP Inc. announcement](https://www.hp.com/us-en/newsroom/press-releases/2015/hp-inc--ushers-in-new-era-of-innovation--empowers-everyone--ever.html) places HP Inc.'s independent public launch in **2015** at Palo Alto, California, United States, following separation from Hewlett-Packard Company. Its predecessor's 1939 origin is a different corporate milestone. OMEN's diamond branding and gaming-themed icon appear in the Store listing, but package family and signer are stronger identity markers than the icon.

## Analyst notes

The process lead establishes package presence only. Performance and overclock controls can affect system stability and firmware-adjacent settings, so validate model, installed SDK, version and administrative policy before interpreting activity. The observed image paths are historical and need current-device sampling for an exclusion.

## TPRM intake considerations

**Potential risk.** Hardware tuning, network prioritization, firmware interaction and game/service sign-in create operational and data-handling questions. Optional deals and integrations can add third-party traffic on enterprise endpoints.

**Questions and evidence to request.** Determine which components install beyond the Store app, which settings can change without administrator approval, what telemetry leaves the device, and how drivers/SDKs are signed and updated. Request model-specific support, vulnerability-response process, data retention, subprocessors, incident notice and an enterprise disablement or management guide.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-28 through 2026-12-28 UTC and associated with the mapped CPE family; checked 2026-12-28T16:30:12Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No six-month report was established as a compromise of the exact Store package. OMEN hardware or HP driver coverage does not automatically apply to this client.

## Sources

- [Exact Store listing](https://www.microsoft.com/en-us/p/omen-gaming-hub/9nqdw009t0t5) (Store platform; ranked identity; reviewed 2026-12-28T16:29:23Z)
- [Exact catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NQDW009T0T5?market=US&languages=en-US) (Store platform; package family and publisher; reviewed 2026-12-28T16:29:23Z)
- [HP OMEN guide](https://support.hp.com/gb-en/document/ish_3912817-3737596-16) (First party; features and OS support; reviewed 2026-12-28T16:29:23Z)
- [HP community Store link](https://h30471.www3.hp.com/t5/bi-ji-ben-dian-nao/ji-qiu-guang-ying-jing6MAX-de-bi-zhi/td-p/1064584) (First party hosted support forum; exact Store ID; reviewed 2026-12-28T16:29:23Z)
- [HP community primary image event log](https://h30434.www3.hp.com/t5/Gaming-Desktops/Omen-Command-Center-no-longer-comes-up-on-desktop/td-p/7254275) (Third-party user evidence; exact package process/path; reviewed 2026-12-28T16:29:23Z)
- [HP community background image event log](https://h30434.www3.hp.com/t5/Gaming-Desktops/HP-Omen-Command-Centre-will-not-launch/m-p/7096997) (Third-party user evidence; exact package process/path; reviewed 2026-12-28T16:29:23Z)
- [HP Inc. launch announcement](https://www.hp.com/us-en/newsroom/press-releases/2015/hp-inc--ushers-in-new-era-of-innovation--empowers-everyone--ever.html) (First party; publisher formation and US origin; reviewed 2026-12-28T16:29:23Z)
