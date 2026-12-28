---
title: Polaris Office
slug: polaris-office
category: productivity
summary: Cross-platform office suite for editing documents, spreadsheets, presentations, and PDFs with optional cloud sync.
vendor: Polaris Office Corp.
website: https://polarisoffice.com/en/download
chart_aliases:
- source_type: macos
  source_id: '1098211970'
  name: Polaris Office - Docs & PDF
  identity_source: https://apps.apple.com/lv/app/polaris-office-docs-pdf/id1098211970
  corroboration_source: https://foxdata.com/en/app-marketing-analytics/1098211970/as/MT/polaris-office-docs-pdf/
  scope_note: Apple's Mac-software catalog maps this exact ID to bundle com.infraware.polarisofficeService. An independent app analysis identifies the Polaris Office binary and a separate Mac application inventory names the matching bundle path; the precise Contents/MacOS leaf and current signer are unsampled.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: macOS
  scope: Exact ranked Mac App Store item 1098211970, bundle com.infraware.polarisofficeService; observed path and binary name from independent product-specific sources.
  source: https://itunes.apple.com/lookup?id=1098211970&country=us
  source_party: third-party
- name: Windows
  scope: Publisher advertises a separate PC application; no Windows endpoint selector is asserted for this Mac chart review.
  source: https://polarisoffice.com/en/download
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Polaris Office
      role: Main Mac binary name in an independent analysis; pair with the product bundle and verify the observed image on endpoint.
      source: https://desktopinsights.com/apps/polaris-office?platform=macos
      source_party: third-party
    paths:
    - value: /Applications/Polaris Office.app
      role: Product-specific Mac bundle path reported by an independent application inventory; user-local installations can differ.
      source: https://www.doinno.com/mac/app-library/polaris-office/
      source_party: third-party
recent_research: []
---

# Polaris Office

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Polaris+Office). NVD returned legacy Polaris Office 2017, Polaris ML Report, and versions 9.102.66/9.103.83.44230; none is established as the sampled Mac App Store bundle com.infraware.polarisofficeService version 9.0.86. Android-only CVE-2026-109106 is excluded.

## Application brief

[Polaris Office](https://polarisoffice.com/en/download) is a document suite that opens and edits Word, Excel, PowerPoint, PDF, and other office formats. It has installed Windows and Mac products, while the web edition runs without a local install. The [Mac App Store item `1098211970`](https://itunes.apple.com/lookup?id=1098211970&country=us) is the exact ranked product and Apple identifies its bundle as `com.infraware.polarisofficeService`. Local files and connected Polaris Drive or other sync services have different data routes; a local process hit does not establish cloud upload.

## Operating system support

The publisher lists **macOS and Windows** desktop downloads. This chart card covers only the **macOS** App Store package. [Apple's catalog](https://itunes.apple.com/lookup?id=1098211970&country=us) classifies it as `mac-software` and gives macOS 11.0 as the minimum for this listing. The web and mobile editions are separate environments and are not evidence for a desktop endpoint selector. No Linux desktop release was verified.

## Endpoint footprint

An [independent Mac binary analysis](https://desktopinsights.com/apps/polaris-office?platform=macos) identifies `Polaris Office` as the analyzed binary for Mac version 9.0.86. A separate [application inventory](https://www.doinno.com/mac/app-library/polaris-office/) reports `/Applications/Polaris Office.app` and the `com.infraware.polarisofficeService` container. [App metadata for the exact ID](https://foxdata.com/en/app-marketing-analytics/1098211970/as/MT/polaris-office-docs-pdf/) corroborates that bundle ID. Correlate process and bundle path, then verify the running image's exact `Contents/MacOS` leaf and bundle ID. `~/Library/Containers/com.infraware.polarisofficeService` and application-support data can remain after removal, so data folders alone do not prove current presence.

## Network telemetry

The [publisher's product descriptions](https://polarisoffice.com/en/download) distinguish installed software, Polaris Drive, and web use. A Mac client may authenticate and sync documents when those features are enabled; local editing can occur without that workflow. No stable domain exclusive to the Mac App Store binary was validated for a presence rule. A visit to `polarisoffice.com` or general cloud traffic should not be counted as an installed app.

## Signing certificates

The [independent Mac analysis](https://desktopinsights.com/apps/polaris-office?platform=macos) reports a signed, notarized app with hardened runtime and Apple Mac OS Application Signing. It does not publish a verified developer Team ID or leaf certificate fingerprint for the exact chart package. Apple's seller is **Polaris Office Corp.**; that seller label must not be substituted for the on-disk signing certificate. Capture the code signature of the deployed binary before creating a signer detection.

## Company and iconography

[S&P Global Market Intelligence company data](https://stockanalysis.com/quote/kosdaq/041020/company/) describes **Polaris Office Corp.** as founded in **1997** and based in **Seoul, South Korea**. It says the company was formerly Infraware and renamed Polaris Office Corp. in March 2021. This is the company's founding date, not the launch date of the Mac app. The [Mac App Store listing](https://apps.apple.com/us/app/polaris-office-docs-pdf/id1098211970) and [publisher download page](https://polarisoffice.com/en/download) show the current app icon and branding; use the bundle and signature for technical attribution.

## Analyst notes

Office documents and PDFs can contain attacker-controlled content. Investigate document origin, file hash, child processes, network upload, extensions, and installed version before treating a Polaris Office process as benign or malicious. `Polaris Office` is a brand shared across platforms; the Mac bundle ID and path are needed to disambiguate this chart SKU.

## TPRM intake considerations

**Potential risk.** The application can process confidential documents and may sync them to Polaris Drive or other cloud storage. File parsing, document conversion, account tokens, sharing links, and third-party integrations can affect data residency and exposure.

**Questions and evidence to request.** Confirm allowed document classifications, whether cloud sync and AI features are enabled, hosting locations and retention, encryption and key management, SSO/MFA support, external sharing controls, subprocess and extension behavior, update channel and patch SLA, vulnerability disclosure process, and offboarding of cached documents and credentials. Request a signed package sample and current privacy/security documentation for the exact edition deployed.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:41:57Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No research published in the past six months was verified as describing malware or exploitation of this exact Mac App Store product. The [Android path traversal report](https://nvd.nist.gov/vuln/detail/CVE-2026-109106) is relevant vendor context but does not establish a Mac exposure.

## Sources

- [Apple lookup for exact Mac App Store ID, bundle ID, and mac-software classification](https://itunes.apple.com/lookup?id=1098211970&country=us) (Third party platform catalog)
- [Publisher's desktop and web product descriptions](https://polarisoffice.com/en/download) (First party)
- [Independent Mac binary and signing analysis](https://desktopinsights.com/apps/polaris-office?platform=macos) (Third party)
- [Independent Mac bundle and data-path inventory](https://www.doinno.com/mac/app-library/polaris-office/) (Third party)
- [Exact App Store ID and bundle metadata](https://foxdata.com/en/app-marketing-analytics/1098211970/as/MT/polaris-office-docs-pdf/) (Third party)
- [S&P Global Market Intelligence publisher profile](https://stockanalysis.com/quote/kosdaq/041020/company/) (Third party)
- [NVD Polaris Office CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Polaris%20Office) (Third party)
- [NVD CVE-2026-109106, Android scope](https://nvd.nist.gov/vuln/detail/CVE-2026-109106) (Third party)
