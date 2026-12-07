---
title: Lenovo Commercial Vantage
slug: lenovo-commercial-vantage
category: utilities
summary: Enterprise Lenovo PC management client for updates, hardware settings, device health, and support workflows.
vendor: Lenovo
website: https://docs.lenovocdrt.com/guides/lcv/
updated: '2026-12-07'
updated_utc: '2026-12-07T02:50:15Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Enterprise Commercial Vantage Microsoft Store package 9NR5B8GVVM13 on supported Lenovo PCs; consumer Vantage is separate.
  source: https://docs.lenovocdrt.com/guides/lcv/
  source_party: first-party
indicators:
  binaries:
  - value: CommercialVantage.exe
    role: Enterprise Store executable seen inside E046963F.LenovoSettingsforEnterprise package versions
    source: https://www.processchecker.com/file/CommercialVantage.exe.html
    source_party: third-party
  - value: SUMessageBox.exe
    role: Lenovo System Update add-in executable documented by Lenovo; context only because it is not the Store app entry point
    source: https://docs.lenovocdrt.com/guides/lcv/commercial_vantage_faq/
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\E046963F.LenovoSettingsforEnterprise_
    role: Version-independent prefix of observed Commercial Vantage Store package executable paths
    source: https://www.processchecker.com/file/CommercialVantage.exe.html
    source_party: third-party
  domains: []
  certificates: []
recent_research:
- title: Lenovo Vantage Vulnerabilities
  url: https://support.lenovo.com/us/en/product_security/LEN-223723
  published_utc: '2026-08-11'
  scope_note: Publisher advisory names Commercial Vantage in CVE-2026-15994 and its VantageCoreAddin component in CVE-2026-12036; version scope differs from consumer Vantage.
---

# Lenovo Commercial Vantage

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:lenovo:commercial_vantage:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Lenovo%20Commercial%20Vantage). Commercial Vantage is the enterprise edition; do not merge its package identity or fixed version with consumer Lenovo Vantage. CVE-2026-12036 concerns the shared VantageCoreAddin component.

## Application brief

[Lenovo Commercial Vantage](https://docs.lenovocdrt.com/guides/lcv/) is Lenovo's enterprise Windows PC companion for device settings, updates, health, and support. Its management features can invoke privileged services or add-ins, so its user-interface process is not the whole execution footprint. The Store product **9NR5B8GVVM13** is the enterprise edition; the consumer `E046963F.LenovoCompanion` package and its fixed-version thresholds are separate.

## Endpoint footprint

A [third-party process inventory](https://www.processchecker.com/file/CommercialVantage.exe.html) records `CommercialVantage.exe` under `C:\Program Files\WindowsApps\E046963F.LenovoSettingsforEnterprise_10.2310.28.0_x64__k1h2ywk1493x8\LenovoVantage\`. The generated selector uses the stable package prefix and requires process-path correlation. Confirm package family, version, architecture, and Lenovo signature on the endpoint. [Lenovo's FAQ](https://docs.lenovocdrt.com/guides/lcv/commercial_vantage_faq/) separately documents a `SUMessageBox.exe` System Update add-in under `%ProgramData%\Lenovo\Vantage\Addins\LenovoSystemUpdateAddin\`; it is context, excluded from the main process hunt. Do not confuse `CommercialVantage.exe` with the consumer `LenovoVantage.exe`.

## Operating system support

The reviewed [Commercial Vantage deployment documentation](https://docs.lenovocdrt.com/guides/lcv/) covers Windows PCs. No macOS or Linux client is claimed for this Store package; Lenovo fleet tools on other platforms would need their own product identities.

## Network telemetry

No stable Commercial Vantage-specific destination was independently verified for this profile. Update, warranty, and diagnostic operations may contact Lenovo infrastructure through the app, add-ins, or services. Investigate `DeviceNetworkEvents` and proxy telemetry with the package process, update task, and service identity before treating a Lenovo domain as app presence. A support website or download host alone is insufficient.

## Signing certificates

The package and Store publisher are **Lenovo**, but a current leaf Authenticode subject, issuer, serial, and fingerprint for `CommercialVantage.exe` were not verified. Review the installed MSIX/AppX signature and each privileged add-in or service signature separately; publisher display names do not validate executable trust.

## Company and iconography

[Lenovo's history](https://www.lenovo.com/us/en/about/who-we-are/history/) places its founding in **1984** in **Beijing, China**. The [Commercial Vantage documentation](https://docs.lenovocdrt.com/guides/lcv/) and [Store listing](https://www.microsoft.com/de-at/p/lenovo-commercial-vantage/9nr5b8gvvm13) are current references for Lenovo branding and the Commercial Vantage icon. Intake should identify the Lenovo contracting entity, reseller, support provider, and actual enterprise deployment route.

## Analyst notes

Correlate Store ID **9NR5B8GVVM13**, package family `E046963F.LenovoSettingsforEnterprise_k1h2ywk1493x8`, observed process path, installed add-in versions, Lenovo PC model, and signature. The August advisory fixes Commercial Vantage at a different version from consumer Vantage; inspect the component version for VantageCoreAddin.

## TPRM intake considerations

**Potential risk.** The app can influence drivers, firmware, hardware configuration, and update state. Privileged update add-ins create local escalation and supply-chain exposure if vulnerable or replaced. Device diagnostics may disclose identifiers and operational data.

**Questions and evidence to request.** Inventory supported models, app and add-in versions, service privileges, update approval and rollback, firmware signing, telemetry types, retention, data region, subprocessors, incident notification, and administrator policy controls. Validate remediation of CVE-2026-15994 and CVE-2026-12036 against the actual installed enterprise edition and add-in.

## CVEs published in the past six months

**NVD count for mapped CPE: 2.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-15994](https://nvd.nist.gov/vuln/detail/CVE-2026-15994) | 2026-08-13 | Improper link following in Commercial Vantage could let a local authenticated user execute code with elevated privileges; Commercial Vantage fixed version 20.2026.20.0. | 7.3 (v4.0, HIGH) |
| [CVE-2026-12036](https://nvd.nist.gov/vuln/detail/CVE-2026-12036) | 2026-08-13 | Improper link following in VantageCoreAddin used by Commercial Vantage could let a local authenticated user delete arbitrary files with elevated privileges; fixed add-in version 1.1.0.51. | 6.9 (v4.0, MEDIUM) |

## Threat intelligence and security research

- [Lenovo Vantage Vulnerabilities](https://support.lenovo.com/us/en/product_security/LEN-223723) — Lenovo, 2026-08-11 (First party). The advisory covers local link-following flaws in Commercial Vantage and VantageCoreAddin, with product-specific fixed versions.

## Sources

- [Lenovo Commercial Vantage guide](https://docs.lenovocdrt.com/guides/lcv/) (First party)
- [Commercial Vantage FAQ and add-ins](https://docs.lenovocdrt.com/guides/lcv/commercial_vantage_faq/) (First party)
- [Commercial Vantage Store listing](https://www.microsoft.com/de-at/p/lenovo-commercial-vantage/9nr5b8gvvm13) (Third party; Store metadata)
- [CommercialVantage.exe package-path inventory](https://www.processchecker.com/file/CommercialVantage.exe.html) (Third party)
- [Lenovo Vantage security advisory](https://support.lenovo.com/us/en/product_security/LEN-223723) (First party)
- [Lenovo company history](https://www.lenovo.com/us/en/about/who-we-are/history/) (First party)
