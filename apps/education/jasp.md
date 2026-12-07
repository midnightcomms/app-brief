---
title: JASP
slug: jasp
category: education
summary: Open-source desktop statistical analysis workbench for frequentist and Bayesian methods.
vendor: JASP
website: https://jasp-stats.org/
chart_aliases:
- source_type: windows
  source_id: 9P08CWG12JNL
  name: JASP
  identity_source: https://www.microsoft.com/hr-hr/p/jasp/9p08cwg12jnl
  corroboration_source: https://github.com/nanple/jasp-bridge
  scope_note: Vendor maintainer links the exact Store ID; a third-party locally tested integration records
    JASPDesktop.exe in 45842JASP.JASP_ 0.99.10. Conventional installers are excluded.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:37:14Z'
supported_os:
- name: Windows
  scope: JASP desktop, including the Microsoft Store package 9P08CWG12JNL; detected path below applies
    to Store 0.99.10.
  source: https://jasp-stats.org/download/
  source_party: first-party
- name: macOS
  scope: Native desktop distribution; no product-specific Mac executable path verified in this review.
  source: https://jasp-stats.org/download/
  source_party: first-party
- name: Linux
  scope: Native desktop distribution; no product-specific Linux executable path verified in this review.
  source: https://jasp-stats.org/download/
  source_party: first-party
indicators:
  binaries:
  - value: JASPDesktop.exe
    role: Microsoft Store JASP 0.99.10 executable; distinguish from traditional JASP.exe installer
    source: https://github.com/nanple/jasp-bridge
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\45842JASP.JASP_
    role: Windows Store package prefix observed with JASPDesktop.exe
    source: https://github.com/nanple/jasp-bridge
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
---

# JASP

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=JASP). No exact NVD CPE was established for JASP and the reviewed package/edition; adjacent products and components are excluded.

## Application brief

[JASP](https://jasp-stats.org/about/) is a graphical statistical workbench offering frequentist and Bayesian analyses, plots, and reproducible project files. It supports desktop Windows, macOS, and Linux. Its [download page](https://jasp-stats.org/download/) recommends Microsoft Store or MSIX on Windows; this card tracks Store product **9P08CWG12JNL** and separates it from the traditional installer.

## Endpoint footprint

A [third-party JASP integration project](https://github.com/nanple/jasp-bridge) records its tested Store build as `C:\Program Files\WindowsApps\45842JASP.JASP_0.99.10.0_x64__wz6q9dg667qsj\JASPDesktop.exe`, and explains that it locates Store JASP through `Get-AppxPackage`. Its traditional-install example is `C:\Program Files\JASP\JASP.exe`, a separate deployment channel. A [JASP maintainer issue](https://github.com/jasp-stats/jasp-issues/issues/2524) points to Store ID **9P08CWG12JNL**. The 0.99.10 path is version-specific; validate a current Appx identity. Mac and Linux are supported but their process and path names were not verified here.

## Operating system support

**Windows**: JASP desktop, including the Microsoft Store package 9P08CWG12JNL; detected path below applies to Store 0.99.10.; **macOS**: Native desktop distribution; no product-specific Mac executable path verified in this review.; **Linux**: Native desktop distribution; no product-specific Linux executable path verified in this review.

## Network telemetry

The desktop application can analyze local datasets; modules, updates, help, and any integrated external features can cause network access. No fixed network destination was established as unique to the Store package. Correlate `JASPDesktop.exe` network events with the guarded Store path and user action before treating them as product traffic.

## Signing certificates

The Store lists **JASP** as publisher. Neither the vendor download documentation nor the observed third-party path establishes the current executable's certificate subject, serial, or fingerprint. Check the installed MSIX and `JASPDesktop.exe` signatures before signer policy.

## Company and iconography

The [University of Amsterdam research account](https://pure.uva.nl/ws/files/174234290/Thesis.pdf) dates JASP development to **2012** in **Amsterdam, Netherlands**. This is a project-origin fact, not a legal company incorporation date. The [JASP about page](https://jasp-stats.org/about/) identifies the university team and is the reference for current project identity and iconography. Contracting or support may involve a distinct entity.

## Analyst notes

Associate the Store ID with `45842JASP.JASP` and `JASPDesktop.exe` together. A conventional JASP installation uses a different directory/name, and a `.jasp` data file alone is not proof of running JASP.

## TPRM intake considerations

**Potential risk.** Statistical datasets may contain research participants, health data, or employee records. Modules and extensions may change code and network exposure. **Intake evidence.** Identify data classification and consent, local versus cloud/AI processing, module provenance, reproducibility/version controls, project-file retention, patch channel, signed-package validation, support owner, and export/deletion procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:36:56Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No report published in the reviewed six-month window was verified as specific to this product and package. Broader vendor, platform, or unrelated same-name coverage is excluded.

## Sources

- [JASP download and OS support](https://jasp-stats.org/download/) (First Party)
- [JASP project goals](https://jasp-stats.org/about/) (First Party)
- [JASP Store path observation](https://github.com/nanple/jasp-bridge) (Third Party)
- [Maintainer Store link](https://github.com/jasp-stats/jasp-issues/issues/2524) (First Party)
- [University project origin](https://pure.uva.nl/ws/files/174234290/Thesis.pdf) (Third Party)
- [JASP chart identity](https://www.microsoft.com/hr-hr/p/jasp/9p08cwg12jnl) (Third party; exact Store/App Store product ID)
