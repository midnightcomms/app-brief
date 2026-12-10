---
title: Wintoys
slug: wintoys
category: utilities
summary: Windows system-management utility for installed apps, services, repairs, cleanup, and operating-system settings.
vendor: Bogdan Pătrăucean
website: https://bogdan-patraucean.github.io/about/wintoys/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Microsoft Store MSIX package 11413PtruceanBogdan.Wintoys, product ID 9P8LTPGCBZXD; Windows 10 build 19044.1706 or later and Windows 11.
  source: https://bogdan-patraucean.github.io/about/wintoys/offline.html
  source_party: first-party
indicators:
  binaries:
  - value: Wintoys.exe
    role: Product-named Windows executable observed by a third-party file-reputation service; corroborate with the MSIX package identity and actual signature.
    source: https://threatinfo.net/files/Wintoys.exe-ac92c166d174cb76dc1d819fefe2b1e4
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\11413PtruceanBogdan.Wintoys_
    role: Version-independent WindowsApps package prefix for the developer's Store MSIX; the installed version and architecture vary.
    source: https://bogdan-patraucean.github.io/about/wintoys/offline.html
    source_party: first-party
  domains: []
  certificates: []
recent_research:
- title: Scammers are setting up fake websites to download Windows applications in latest operation
  url: https://www.neowin.net/reports/scammers-are-setting-up-fake-websites-to-download-windows-applications-in-latest-operation/
  published_utc: '2026-07-27'
  scope_note: Neowin reported a site impersonating Wintoys; the reported download link pointed to the genuine Store listing at the time. This is impersonation coverage, not evidence that the official package was compromised.
windows_process_path_guard: true
---

# Wintoys

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Wintoys). NVD exact product and developer-name searches returned no CPE for the Wintoys Microsoft Store MSIX package.

## Application brief

[Wintoys](https://bogdan-patraucean.github.io/about/wintoys/) is a Windows settings and maintenance utility by independent developer Bogdan Pătrăucean. Its interface groups installed-app and startup management, Windows services, cleanup, repair tools, performance settings, privacy controls, and system information. These functions can change operating-system configuration and remove software or files, so the app has a more privileged operational role than a passive dashboard. The [developer's MSIX installation guide](https://bogdan-patraucean.github.io/about/wintoys/offline.html) names the package `11413PtruceanBogdan.Wintoys` and links Store product **9P8LTPGCBZXD**. The guide's version is an example; detections should match the stable package prefix rather than a fixed release number.

## Operating system support

The reviewed application is for **Windows 10 and Windows 11**. The developer's offline guide sets a minimum Windows 10 build of 19044.1706 and describes x64 and ARM packages. No macOS or Linux build of this product is asserted.

## Endpoint footprint

The developer documents an MSIX filename `11413PtruceanBogdan.Wintoys_2.4.12.0_x64__ankwhmsh70gj6.msix`; an independent [FRST inventory](https://www.bleepingcomputer.com/forums/t/816135/frst-logs/page-4) also observes `C:\Program Files\WindowsApps\11413PtruceanBogdan.Wintoys_2.4.12.0_x64__ankwhmsh70gj6`. A [third-party file record](https://threatinfo.net/files/Wintoys.exe-ac92c166d174cb76dc1d819fefe2b1e4) identifies a `Wintoys.exe` PE with Wintoys product metadata under WindowsApps. That record does not establish a certificate or prove that its particular hash is from the legitimate Store package. Use the **process name and package prefix together**, then check the package family and signer on the endpoint. The developer's [changelog](https://bogdan-patraucean.github.io/about/wintoys/changelog.html) also describes a `wintoys` execution alias; an alias name alone is not a process image.

## Network telemetry

The developer's [privacy policy](https://bogdan-patraucean.github.io/about/wintoys/privacy.html) says network access is used for network statistics, DISM repair, system updates, and optional error reporting, with crashes logged locally and optionally sent through Azure Application Insights. No stable product-exclusive destination was verified. Microsoft repair and update traffic should not be attributed to Wintoys without process and action context. Local settings changes can occur without an Internet connection.

## Signing certificates

The Store and developer pages identify **Bogdan Pătrăucean** as publisher, but the reviewed sources do not provide a sampled current certificate subject, serial, or fingerprint for `Wintoys.exe`. The product-named PE record supplies file metadata, not Authenticode proof. Capture the signature and MSIX publisher from a known-good installed package before using signer-only hunting logic.

## Company and iconography

Wintoys is attributed to independent developer **Bogdan Pătrăucean**, whose [public GitHub profile](https://github.com/bogdan-patraucean) lists Cluj-Napoca, **Romania**. His [professional profile](https://ro.linkedin.com/in/bogdan-patraucean) dates the Wintoys project to **April 2023**; this is a project start, not a company-incorporation date. The [developer site](https://bogdan-patraucean.github.io/about/wintoys/) shows the current product interface and a Romania/EU mark. The developer [changelog](https://bogdan-patraucean.github.io/about/wintoys/changelog.html) notes a logo redesign, so icon matching is version-dependent and weaker than package identity.

## Analyst notes

Wintoys can legitimately change services, startup entries, privacy settings, performance settings, and installed applications. A process hit is an application-presence lead, not malicious activity. Review the actual WindowsApps package, elevation state, changed settings, and user intent. The [July 2026 Neowin report](https://www.neowin.net/reports/scammers-are-setting-up-fake-websites-to-download-windows-applications-in-latest-operation/) covered an unaffiliated Wintoys-themed website; a lookalike domain is not a network indicator for the legitimate product.

## TPRM intake considerations

**Potential risk.** The utility can alter security-relevant Windows settings and services and can remove applications or files. Optional diagnostic reporting and third-party Microsoft repair/update flows create data-transfer questions. A single-developer project also creates continuity and support dependencies.

**Questions and evidence to request.**

- Confirm which Windows builds and package architectures are approved, how MSIX updates are obtained, and how the package signature is verified.
- Document allowed settings and repair features, required elevation, change approval, rollback, and audit logging for managed endpoints.
- Ask whether optional error reporting is enabled, what diagnostic fields leave the device, where they are retained, and who can access them.
- Review vulnerability disclosure, incident notification, support continuity, and removal procedures for a configuration-changing tool.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:24:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Scammers are setting up fake websites to download Windows applications in latest operation](https://www.neowin.net/reports/scammers-are-setting-up-fake-websites-to-download-windows-applications-in-latest-operation/) (2026-07-27; third party). Wintoys branding was impersonated by an unaffiliated site; the report did not establish compromise of the official MSIX.

## Sources

- [Wintoys product site](https://bogdan-patraucean.github.io/about/wintoys/) (First party; features and iconography; reviewed 2026-12-10 UTC)
- [Wintoys offline installation guide](https://bogdan-patraucean.github.io/about/wintoys/offline.html) (First party; exact Store ID, package identity, OS and architecture scope; reviewed 2026-12-10 UTC)
- [Wintoys privacy policy](https://bogdan-patraucean.github.io/about/wintoys/privacy.html) (First party; network use and optional diagnostic reporting; reviewed 2026-12-10 UTC)
- [FRST Wintoys package observation](https://www.bleepingcomputer.com/forums/t/816135/frst-logs/page-4) (Third party; versioned WindowsApps path; reviewed 2026-12-10 UTC)
- [Wintoys executable file record](https://threatinfo.net/files/Wintoys.exe-ac92c166d174cb76dc1d819fefe2b1e4) (Third party; sample-level PE name and product metadata; reviewed 2026-12-10 UTC)
- [Bogdan Pătrăucean GitHub profile](https://github.com/bogdan-patraucean) (First party; developer country; reviewed 2026-12-10 UTC)
- [Wintoys project start on LinkedIn](https://ro.linkedin.com/in/bogdan-patraucean) (First party personal profile; project year; reviewed 2026-12-10 UTC)
- [Neowin impersonation investigation](https://www.neowin.net/reports/scammers-are-setting-up-fake-websites-to-download-windows-applications-in-latest-operation/) (Third party; six-month threat-research scope; reviewed 2026-12-10 UTC)
