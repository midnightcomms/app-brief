---
title: Thorium Reader
slug: thorium-reader
category: education
summary: Accessible desktop EPUB, PDF, audiobook, and Readium LCP reading application.
vendor: EDRLab
website: https://www.thoriumreader.com/
chart_aliases:
- source_type: windows
  source_id: 9NFZP1G7M2SC
  name: Thorium Reader
  identity_source: https://www.microsoft.com/fi-fi/p/thorium-reader/9nfzp1g7m2sc
  corroboration_source: https://github.com/edrlab/thorium-reader/issues/3378
  scope_note: First-party Thorium issue observes Thorium.exe inside EDRLab.ThoriumReader_ Store package;
    direct installer and AppImage are separate channels.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:37:14Z'
supported_os:
- name: Windows
  scope: Thorium Reader Desktop version 3; Windows Store and direct installer channels differ.
  source: https://www.thoriumreader.com/lt/legals/desktop/technical-spec/
  source_party: first-party
- name: macOS
  scope: Thorium Reader Desktop version 3, macOS Monterey or newer; no Mac image path verified here.
  source: https://www.thoriumreader.com/lt/legals/desktop/technical-spec/
  source_party: first-party
- name: Linux
  scope: Thorium Reader Desktop version 3 for supported Ubuntu, Fedora and Debian releases; no Linux image
    path verified here.
  source: https://www.thoriumreader.com/lt/legals/desktop/technical-spec/
  source_party: first-party
indicators:
  binaries:
  - value: Thorium.exe
    role: Windows Store Thorium Reader executable under app subfolder
    source: https://github.com/edrlab/thorium-reader/issues/3378
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\EDRLab.ThoriumReader_
    role: Windows Store package prefix observed with app\Thorium.exe
    source: https://github.com/edrlab/thorium-reader/issues/3378
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
---

# Thorium Reader

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Thorium%20Reader). No exact NVD CPE was established for Thorium Reader and the reviewed package/edition; adjacent products and components are excluded.

## Application brief

[Thorium Reader](https://www.thoriumreader.com/lt/legals/desktop/technical-spec/) is EDRLab's desktop library and reader for EPUB, PDF, DAISY and audiobook packages, including publications protected by Readium LCP. Users can import files or access OPDS/catalog sources; reading position, bookmarks, and annotations are local product data. The Windows chart product is Store ID **9NFZP1G7M2SC**.

## Endpoint footprint

A [first-party issue in the Thorium repository](https://github.com/edrlab/thorium-reader/issues/3378) records Store `C:\Program Files\WindowsApps\EDRLab.ThoriumReader_3.3.0.0_x64__r3hax6t39xm4t\app\Thorium.exe` as a second-instance argument alongside a conventional `C:\Users\...\AppData\Local\Programs\Thorium\Thorium.exe`. The package prefix distinguishes the Store build. The [vendor installation guide](https://support.thoriumreader.com/hc/en-us/articles/26682852032796-Getting-started-Desktop) also distinguishes Store from direct Windows, macOS and Linux downloads. macOS and Linux process/path observations remain open.

## Operating system support

**Windows**: Thorium Reader Desktop version 3; Windows Store and direct installer channels differ.; **macOS**: Thorium Reader Desktop version 3, macOS Monterey or newer; no Mac image path verified here.; **Linux**: Thorium Reader Desktop version 3 for supported Ubuntu, Fedora and Debian releases; no Linux image path verified here.

## Network telemetry

Thorium can query user-selected online catalogs, download publications, and validate Readium LCP licenses. Destinations depend on the catalog, library, and license provider. No single vendor domain is sufficient to prove this Store client is installed. Investigate guarded `Thorium.exe` events with the configured OPDS source, publication, and user.

## Signing certificates

The Store publisher is **EDRLab**, an association. The first-party issue establishes package/path but does not provide an executable signing certificate. Verify the package signature and executable signer on a current Store install before an allowlist.

## Company and iconography

[EDRLab governance](https://members.edrlab.org/governance/) states that the nonprofit laboratory was created in **2015** and is based in **Paris, France**. Its [legal information](https://www.edrlab.org/legal-information/) identifies the French association. The vendor site and Microsoft Store listing provide the current blue Thorium brand/icon references.

## Analyst notes

Avoid conflating `EDRLab.ThoriumReader_` Store execution with the direct NSIS installer or Linux AppImage. Match package identity, image path, version, signature, and whether a catalog or licensed book is involved.

## TPRM intake considerations

**Potential risk.** Imported books and PDFs can contain untrusted content; library credentials, reading history, annotations, and accessibility settings may be sensitive. LCP licensing and catalog downloads add third-party data flows. **Intake evidence.** Request supported formats, parser and dependency update policy, LCP/key handling, OPDS server ownership, personal-data retention, classroom/library account model, accessibility commitments, incident response, and local-data removal.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:36:56Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No report published in the reviewed six-month window was verified as specific to this product and package. Broader vendor, platform, or unrelated same-name coverage is excluded.

## Sources

- [Thorium technical specification](https://www.thoriumreader.com/lt/legals/desktop/technical-spec/) (First Party)
- [Thorium getting started](https://support.thoriumreader.com/hc/en-us/articles/26682852032796-Getting-started-Desktop) (First Party)
- [Thorium Store path issue](https://github.com/edrlab/thorium-reader/issues/3378) (First Party)
- [EDRLab governance](https://members.edrlab.org/governance/) (First Party)
- [Thorium Reader chart identity](https://www.microsoft.com/fi-fi/p/thorium-reader/9nfzp1g7m2sc) (Third party; exact Store/App Store product ID)
