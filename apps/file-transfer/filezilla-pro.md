---
title: FileZilla Pro - FTP and Cloud
slug: filezilla-pro
category: file-transfer
summary: Desktop client for FTP, SFTP, FTPS, WebDAV, and supported cloud storage transfers.
vendor: Business Follows Srl
website: https://filezillapro.com/
chart_aliases:
- source_type: macos
  source_id: '1298486723'
  name: FileZilla Pro - FTP and Cloud
  identity_source: https://apps.apple.com/ee/app/filezilla-pro-ftp-and-cloud/id1298486723
  corroboration_source: https://filezillapro.com/filezilla-pro/
  scope_note: Apple lookup names Business Follows srl and bundle org.filezilla-project.filezilla.sandbox for the exact Mac item. Vendor instructions name the Pro app image and bundle path; direct-download and Store packaging may differ, so confirm installed bundle ID.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 1298486723, bundle org.filezilla-project.filezilla.sandbox; verify current installed path and signer.
  source: https://itunes.apple.com/lookup?id=1298486723&country=us
  source_party: third-party
- name: Windows
  scope: Separate vendor FileZilla Pro release; Windows image/path not reviewed in this Mac Store card.
  source: https://filezillapro.com/filezilla-pro/
  source_party: first-party
- name: Linux
  scope: Separate vendor FileZilla Pro release; Linux image/path not reviewed in this Mac Store card.
  source: https://filezillapro.com/filezilla-pro/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: filezilla
      role: Vendor-documented native FileZilla Pro Mac executable; validate exact Store bundle ID
      source: https://filezillapro.com/docs/v3/getting-started/how-to-register-filezilla-pro-silently/
      source_party: first-party
    paths:
    - value: /Applications/FileZilla Pro.app/Contents/MacOS/filezilla
      role: Exact FileZilla Pro Mac image path documented by vendor for the desktop app
      source: https://filezillapro.com/docs/v3/getting-started/how-to-register-filezilla-pro-silently/
      source_party: first-party
recent_research: []
---

# FileZilla Pro - FTP and Cloud

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FileZilla+Pro). NVD search did not establish an exact CPE for the reviewed FileZilla Pro - FTP and Cloud product. Similar names and other editions are excluded.

## Application brief

[FileZilla Pro](https://filezillapro.com/filezilla-pro/) transfers files through FTP, FTPS, SFTP, WebDAV, and several cloud provider APIs. It can store connection profiles, queue transfers, and synchronize configuration. The vendor says it is sold through its website and the Mac App Store; [Apple lookup](https://itunes.apple.com/lookup?id=1298486723&country=us) identifies exact item `1298486723`, seller Business Follows srl, and bundle ID `org.filezilla-project.filezilla.sandbox`. The free FileZilla client and FileZilla Server are separate products.

## Operating system support

The [vendor product page](https://filezillapro.com/filezilla-pro/) offers FileZilla Pro for Windows, macOS, and Linux. This card's endpoint selectors are for the Mac client. The direct-download Mac edition and App Store sandboxed edition may differ in signing and data locations, while Windows and Linux paths are not verified here.

## Endpoint footprint

The [vendor's Mac registration guide](https://filezillapro.com/docs/v3/getting-started/how-to-register-filezilla-pro-silently/) explicitly names `/Applications/FileZilla Pro.app/Contents/MacOS/filezilla` and distinguishes the executable from its app bundle. The [Apple Store lookup](https://itunes.apple.com/lookup?id=1298486723&country=us) ties the charted product to a separate sandbox bundle ID. The vendor path is product-specific Mac evidence, but the guide does not identify the App Store receipt; confirm `org.filezilla-project.filezilla.sandbox` on an observed endpoint before attributing the hit to item `1298486723`. A generic `filezilla` process could also come from the free client.

## Network telemetry

Destination hosts depend on user-configured FTP/SFTP sites and cloud providers listed on the [vendor product page](https://filezillapro.com/filezilla-pro/). No single hostname proves FileZilla Pro installation. Correlate transfer volume, protocol, account, process, destination ownership, and whether the connection is permitted by policy.

## Signing certificates

The Mac App Store seller is **Business Follows srl**, but no installed Mac Team ID, Developer ID subject, or leaf fingerprint was sampled. Validate the installed bundle ID and code signature, especially when distinguishing Store from direct-download and free-client builds.

## Company and iconography

The [vendor reseller terms](https://filezillapro.com/resellers-terms-and-conditions/) identify Business Follows Srl in Rome, **Italy**, as owner of the FileZilla Pro trade name. A legal founding year was not established in this review. The vendor product page and Store item use the familiar red FileZilla mark; the shared brand does not distinguish Pro, free, and server editions.

## Analyst notes

FileZilla Pro can move large quantities of files to enterprise or personal cloud accounts. A `filezilla` process is a broad lead; inspect bundle ID, license channel, profile destination, account, transfer logs, and user workflow. An authorized backup or migration can resemble exfiltration by volume, while an unapproved cloud account can be a real data-loss path.

## TPRM intake considerations

**Potential risk.** Saved server credentials and cloud tokens may grant access to sensitive repositories. Transfer destinations and retention are largely user-controlled, and insecure FTP configurations may expose data.

**Questions and evidence to request.** Determine approved protocols and cloud providers, credential storage, MFA and key handling, transfer logging, encryption requirements, data residency, licensing, update channel, vulnerability response, app signing, and offboarding of saved connections and tokens.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:21:38Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware research story in the six-month review window was verified as applying specifically to the sandboxed FileZilla Pro Mac App Store item.

## Sources

- [Vendor product and OS support](https://filezillapro.com/filezilla-pro/) (First party; reviewed 2026-12-28 UTC)
- [Vendor Mac executable and app path](https://filezillapro.com/docs/v3/getting-started/how-to-register-filezilla-pro-silently/) (First party; reviewed 2026-12-28 UTC)
- [Apple lookup for exact Store ID, seller, and bundle](https://itunes.apple.com/lookup?id=1298486723&country=us) (Third party; reviewed 2026-12-28 UTC)
- [Vendor legal terms naming Business Follows in Italy](https://filezillapro.com/resellers-terms-and-conditions/) (First party; reviewed 2026-12-28 UTC)
