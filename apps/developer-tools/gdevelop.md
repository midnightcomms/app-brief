---
title: GDevelop
slug: gdevelop
category: developer-tools
summary: Open-source visual game development editor with local projects, cloud storage, asset downloads, and desktop export tooling.
vendor: GDevelop Ltd
website: https://gdevelop.io/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:32:36Z'
supported_os:
- name: Windows
  scope: Desktop editor, including Microsoft Store item 9NGS8QR5D9PL; the documented executable is from the publisher's Windows desktop build, while Store installation path and version remain unmeasured.
  source: https://www.microsoft.com/en-us/p/gdevelop/9ngs8qr5d9pl
  source_party: third-party
- name: macOS
  scope: Publisher-supported desktop editor; this brief has no reviewed macOS executable or bundle path.
  source: https://wiki.gdevelop.io/gdevelop5/getting_started/batch-install-gdevelop-company-university/
  source_party: first-party
- name: Linux
  scope: Publisher-supported AppImage or Flatpak editor; this brief has no reviewed Linux process or package path.
  source: https://wiki.gdevelop.io/gdevelop5/getting_started/batch-install-gdevelop-company-university/
  source_party: first-party
indicators:
  binaries:
  - value: GDevelop.exe
    role: Windows editor executable documented by the publisher for local desktop builds
    source: https://github.com/4ian/GDevelop/blob/master/newIDE/README.md
    source_party: first-party
  paths:
  - value: C:\Users\UserName\AppData\Local\Programs\GDevelop\
    role: Observed per-user direct-installer folder in a historical Windows build; not verified for the Microsoft Store package
    source: https://www.advanceduninstaller.com/GDevelop-5-5_5_242-20042d3fbc0702314078e528e64558da-application.htm
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research:
- title: GDevelop through 5.6.284 Cookie Leak via LocalFileDownloader Resource URLs
  url: https://www.vulncheck.com/advisories/gdevelop-through-5.6.284-cookie-leak-via-localfiledownloader-resource-urls
  published_utc: '2026-10-19'
  scope_note: VulnCheck CNA advisory for crafted desktop project resource URLs; the listed affected range ends at 5.6.284 and does not establish the version installed from Store item 9NGS8QR5D9PL.
---

# GDevelop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GDevelop). No exact GDevelop desktop CPE was returned; the product-specific CVE is recorded from a direct CNA advisory instead.

## Application brief

[GDevelop](https://gdevelop.io/) is a visual game creation IDE for 2D and 3D projects. It combines an event editor, assets and extensions, debugging, previews, cloud project features, and exports to web, mobile, and desktop packages. The reviewed chart identity is [Microsoft Store item 9NGS8QR5D9PL](https://www.microsoft.com/en-us/p/gdevelop/9ngs8qr5d9pl), which names **GDevelop game engine** as its publisher. The [publisher's terms](https://gdevelop.io/page/terms-and-conditions) explicitly include an official application distributed through Microsoft Store, corroborating that the Store listing is the GDevelop product rather than a similarly named game built with the engine. Validate the installed package version and executable path when using this as a Store-edition presence lead.

## Operating system support

The [publisher's deployment guide](https://wiki.gdevelop.io/gdevelop5/getting_started/batch-install-gdevelop-company-university/) covers Windows, macOS, and Linux desktop editors. It distinguishes Windows installation, the macOS Applications bundle, and Linux AppImage or Flatpak distribution. The Windows process indicator below does not establish those other platforms' executable names, so no macOS or Linux hunt is generated from this card.

## Endpoint footprint

The publisher's [desktop IDE README](https://github.com/4ian/GDevelop/blob/master/newIDE/README.md) invokes `GDevelop.exe` for Windows command-line export. A [third-party inventory of a direct installer](https://www.advanceduninstaller.com/GDevelop-5-5_5_242-20042d3fbc0702314078e528e64558da-application.htm) observes `GDevelop.exe` under a per-user `AppData\Local\Programs\GDevelop` directory. That folder is recorded for investigation context only: the exact Store item may install through a different package path. Investigate the image path, Store package family, code signature, and version before attributing a process to the ranked Store edition.

The macOS edition has a separate installation channel. A current Mac executable image and path were not established in this review, so the generated endpoint detections do not assert macOS presence.

## Network telemetry

The [publisher's deployment guidance](https://wiki.gdevelop.io/gdevelop5/getting_started/batch-install-gdevelop-company-university/) says examples, tutorials, cloud saves, and export services require network access. Endpoint traffic can also reflect assets and extensions supplied by the creator. No single hostname was established as a stable, exclusive installation indicator. Review process-linked DNS and connections in the context of the signed editor and project workflow, particularly when opening untrusted project files.

## Signing certificates

The publisher's [Windows build pipeline](https://github.com/4ian/GDevelop/blob/master/appveyor.yml) describes signing the NSIS installer while leaving the Store APPX to Store signing. A [third-party inventory](https://addremoveprograms.com/application/gdevelop/) reports **GDevelop Ltd** as signer for an October 2026 direct-installer build. That observation does not prove the Store package or installed editor carries the same leaf certificate. No serial or fingerprint was verified; inspect the local binary and package signatures before a signer-based exception.

## Company and iconography

[UK Companies House](https://find-and-update.company-information.service.gov.uk/company/13354928) records **GDevelop Ltd** as incorporated in the **United Kingdom on 23 April 2021**. The software project predates that company; the founding year here is the legal entity's incorporation year, not the first GDevelop release. The publisher's [website](https://gdevelop.io/) uses a purple stylized G mark; icon similarity alone is insufficient to identify an installed binary.

## Analyst notes

GDevelop is a legitimate editor that can import third-party projects, extensions, images, scripts, and remote resources. `GDevelop.exe` is a product-family Windows presence lead. Compare its path and signature with the installed channel, then check project provenance and version. A game exported by GDevelop is a distinct application and should not be counted as the editor.

## TPRM intake considerations

**Potential risk.** Local projects can contain proprietary artwork, code, credentials, and links to remote resources. Cloud project features and export services transfer selected data to the publisher. Project files and extensions may bring untrusted content into the desktop editor; [CVE-2026-112303](https://www.vulncheck.com/advisories/gdevelop-through-5.6.284-cookie-leak-via-localfiledownloader-resource-urls) describes a historical cookie disclosure through crafted resource URLs.

**Questions and evidence to request.** Confirm approved project sources, extension governance, whether cloud storage and build/export services are enabled, tenant and data location, retention and deletion, SSO/MFA options, update channel and patch SLA, installed version and signature, and procedures for offboarding cloud projects and local caches. Test the Store package version against the advisory's affected range.

## CVEs published in the past six months

**CNA advisory CVEs: at least 1.** The linked CNA advisories assign these CVE IDs in the 2026-06-29 through 2026-12-29 UTC publication window; checked 2026-12-29T23:32:00Z. NVD indexed 1 of 1 at review time. Scores and fixed versions come from the linked CNA advisories. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-112303](https://www.vulncheck.com/advisories/gdevelop-through-5.6.284-cookie-leak-via-localfiledownloader-resource-urls) | 2026-10-19 | A crafted project resource URL can disclose the gd_resource cloud cookie to an attacker-controlled host in desktop versions through 5.6.284. [CNA advisory](https://www.vulncheck.com/advisories/gdevelop-through-5.6.284-cookie-leak-via-localfiledownloader-resource-urls) | 5.3 (v4.0, MEDIUM) |

## Threat intelligence and security research

- [GDevelop through 5.6.284 Cookie Leak via LocalFileDownloader Resource URLs](https://www.vulncheck.com/advisories/gdevelop-through-5.6.284-cookie-leak-via-localfiledownloader-resource-urls) (VulnCheck, 2026-10-19). A crafted desktop project can send a cloud-resource cookie to an attacker-controlled URL in affected builds. The Store package's installed version was not observed in this review.

## Sources

- [GDevelop product site](https://gdevelop.io/) (First party; capabilities and branding)
- [GDevelop terms](https://gdevelop.io/page/terms-and-conditions) (First party; official application distribution)
- [GDevelop deployment guide](https://wiki.gdevelop.io/gdevelop5/getting_started/batch-install-gdevelop-company-university/) (First party; desktop OS support and network use)
- [GDevelop IDE README](https://github.com/4ian/GDevelop/blob/master/newIDE/README.md) (First party; Windows executable)
- [GDevelop Windows build pipeline](https://github.com/4ian/GDevelop/blob/master/appveyor.yml) (First party; signing channel context)
- [Microsoft Store item 9NGS8QR5D9PL](https://www.microsoft.com/en-us/p/gdevelop/9ngs8qr5d9pl) (Third party; exact chart identity)
- [Windows direct-install inventory](https://www.advanceduninstaller.com/GDevelop-5-5_5_242-20042d3fbc0702314078e528e64558da-application.htm) (Third party; historical folder)
- [Signer inventory](https://addremoveprograms.com/application/gdevelop/) (Third party; direct-installer signer observation)
- [UK Companies House record 13354928](https://find-and-update.company-information.service.gov.uk/company/13354928) (Third party; entity year and country)
- [VulnCheck CVE-2026-112303 advisory](https://www.vulncheck.com/advisories/gdevelop-through-5.6.284-cookie-leak-via-localfiledownloader-resource-urls) (Third party; CVE scope and score)
