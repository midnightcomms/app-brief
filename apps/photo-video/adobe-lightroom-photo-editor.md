---
title: 'Adobe Lightroom: Photo Editor'
slug: adobe-lightroom-photo-editor
category: photo-video
summary: Cloud-connected photo and video editor with nondestructive adjustments, AI tools, asset storage, and cross-device synchronization.
vendor: Adobe
website: https://www.adobe.com/products/photoshop-lightroom.html
updated: '2026-12-25'
updated_utc: '2026-12-25T16:40:36Z'
supported_os:
- name: macOS
  scope: Mac App Store application 1451544217 requires macOS 14 or later; the reviewed executable observation is an older version of this exact Store item.
  source: https://apps.apple.com/us/app/adobe-lightroom-photo-editor/id1451544217
  source_party: third-party
- name: Windows
  scope: Adobe Creative Cloud desktop distribution of Lightroom; separate installer and path from the Mac App Store package.
  source: https://helpx.adobe.com/lightroom/desktop/introduction/system-requirements.html
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: Lightroom.exe
    role: Windows Creative Cloud Lightroom desktop GUI, distinct from Lightroom Classic
    source: https://community.adobe.com/questions-680/lr-5-5-not-opening-on-win-10-924754
    source_party: first-party
  paths:
  - value: 'C:\Program Files\Adobe\Adobe Lightroom CC\'
    role: Windows Creative Cloud installation directory; not the Mac App Store build
    source: https://community.adobe.com/questions-680/lr-5-5-not-opening-on-win-10-924754
    source_party: first-party
  domains:
  - value: directstorage.adbephotos.com
    role: Lightroom sync endpoint published in Adobe enterprise network guidance; network activity alone does not establish installation
    source: https://helpx.adobe.com/business/enterprise/manage-services/configure-services/network-endpoints.html
    source_party: first-party
  - value: oz-prod-masters.s3.us-west-2.amazonaws.com
    role: Lightroom cloud asset sync endpoint published by Adobe; region and endpoint may change
    source: https://helpx.adobe.com/business/enterprise/manage-services/configure-services/network-endpoints.html
    source_party: first-party
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Adobe Lightroom
      role: Native Mac App Store process observed with App Item ID 1451544217 and bundle com.adobe.mas.lightroomCC in a macOS crash report
      source: https://community.adobe.com/questions-680/adobe-lightroom-quit-unexpectedly-error-code-922688
      source_party: third-party
    paths:
    - value: /Applications/Adobe Lightroom.app/Contents/MacOS/Adobe Lightroom
      role: Observed executable image of Mac App Store item 1451544217; user can relocate the bundle
      source: https://community.adobe.com/questions-680/adobe-lightroom-quit-unexpectedly-error-code-922688
      source_party: third-party
recent_research: []
---

# Adobe Lightroom: Photo Editor

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:adobe:lightroom:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Adobe%20Lightroom). Generic Adobe Lightroom CPE applies to the Lightroom Desktop product family. Exclude the separate Lightroom Classic edition CPE and its August 2026 advisories when assessing this Mac App Store product.

## Application brief

The [Mac App Store listing](https://apps.apple.com/us/app/adobe-lightroom-photo-editor/id1451544217) identifies item `1451544217`, seller Adobe Inc., and a macOS 14+ desktop app. Lightroom imports and organizes photos, makes nondestructive exposure and color changes, edits video, applies masking, denoise, and generative tools, and synchronizes assets and edits through an Adobe account. Users can select local or cloud storage. A paid subscription and Adobe ID may be needed for continued use and cross-device features. Those storage and identity dependencies matter more to enterprise exposure than a lone process launch. [Store description](https://apps.apple.com/us/app/adobe-lightroom-photo-editor/id1451544217) (third party); [Adobe system requirements](https://helpx.adobe.com/lightroom/desktop/introduction/system-requirements.html) (first party).

## Operating system support

- **macOS:** The exact chart package is the Mac App Store app. Apple currently lists macOS 14 or later. [App Store](https://apps.apple.com/us/app/adobe-lightroom-photo-editor/id1451544217) (third party).
- **Windows:** Adobe distributes the Lightroom desktop ecosystem through Creative Cloud. The Windows path below is for that distribution, not an inference from the Mac Store package. [Adobe requirements](https://helpx.adobe.com/lightroom/desktop/introduction/system-requirements.html) (first party).

## Endpoint footprint

A [macOS crash report](https://community.adobe.com/questions-680/adobe-lightroom-quit-unexpectedly-error-code-922688) posted by a user directly records `App Item ID: 1451544217`, bundle `com.adobe.mas.lightroomCC`, process `Adobe Lightroom`, and image `/Applications/Adobe Lightroom.app/Contents/MacOS/Adobe Lightroom`. It is version 5.0 from 2021, so verify current package layout on a managed Mac. The Store item identity ties this observed path to the exact chart application; the path is a presence lead, not proof of active cloud sync.

For Windows, an [Adobe community manager's instructions](https://community.adobe.com/questions-680/lr-5-5-not-opening-on-win-10-924754) identify `Lightroom.exe` in `C:\Program Files\Adobe\Adobe Lightroom CC\`. Do not combine this with `Lightroom Classic.exe` or the Classic catalog folder. The generated Windows hunts pair executable name with the reviewed directory to reduce collisions.

## Network telemetry

Adobe's [enterprise network endpoint list](https://helpx.adobe.com/business/enterprise/manage-services/configure-services/network-endpoints.html) names `directstorage.adbephotos.com` and `oz-prod-masters.s3.us-west-2.amazonaws.com` under Lightroom sync. These are cloud-service leads, not exclusive installation indicators: a web session or another Adobe client can produce related traffic. Join destination telemetry to the Lightroom process and Adobe account activity; distinguish asset upload/download from license checks and ordinary Adobe web use. Cloud object storage endpoints and regions may rotate.

## Signing certificates

The exact Mac App Store build's certificate subject, serial, and SHA-256 fingerprint were not independently verified. A [third-party inventory of the separate Creative Cloud Mac build](https://gist.github.com/zazencodes/fd5a90ae29f8f4a5ab962dac62311c2b) reports `Developer ID Application: Adobe Inc. (JQ525L2MZD)`, which is useful publisher context but cannot establish the Store package's signer. Adobe Inc. is the [Store seller](https://apps.apple.com/us/app/adobe-lightroom-photo-editor/id1451544217); validate a local package signature and Team ID before using signer as a gate.

## Company and iconography

Adobe was founded in **1982** in the **United States**. The Store seller is Adobe Inc.; the Lightroom icon and Adobe branding identify the listing visually but are not cryptographic evidence. Use the exact App Store item ID and bundle identity when resolving similar Lightroom mobile or Classic records. [Company history](https://www.wikidata.org/wiki/Q11463) (third party); [Store listing and icon](https://apps.apple.com/us/app/adobe-lightroom-photo-editor/id1451544217) (third party).

## Analyst notes

For application presence, correlate `Adobe Lightroom` with `com.adobe.mas.lightroomCC` and the reviewed image path; check Apple Store receipt or managed-software inventory for version. The KQL, Sigma, and LogScale templates are hunt starts. An Adobe sync hostname by itself is insufficient attribution. The Windows directory represents a different distribution, while similarly named Lightroom Classic CVEs and binaries are out of scope.

## TPRM intake considerations

**Potential risk.** Photos and videos may contain customer, employee, location, or unreleased product data. Confirm whether cloud sync, generative processing, public album sharing, and external collaborator access are permitted. Assess retention, regional storage, model-use terms, identity federation, account recovery, and export/deletion controls.

**Evidence to request.** Record the business owner, licensed plan, approved users, data classification, storage configuration, Adobe tenant and identity controls, update channel, incident notice terms, subprocessors, and offboarding procedure. Test whether a managed device can keep sensitive libraries local and whether sharing controls match policy.

## CVEs published in the past six months

**NVD count for mapped CPE: 11.** CVEs published from 2026-06-25 through 2026-12-25 UTC and associated with the mapped CPE family; checked 2026-12-25T16:29:28Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-48447](https://nvd.nist.gov/vuln/detail/CVE-2026-48447) | 2026-08-11 | Lightroom Classic is affected by an Incorrect Authorization vulnerability that could result in arbitrary code execution in the context of the current user. An attacker could exploit this vulnerability to execute arbitrary code. Exploit depends on conditions beyond the attacker's control. Exploitation of this issue requires user interaction in that a… | 7.7 (v3.1, HIGH) |
| [CVE-2026-48441](https://nvd.nist.gov/vuln/detail/CVE-2026-48441) | 2026-08-11 | Lightroom Classic is affected by an Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability that could lead to arbitrary file system read. An attacker could exploit this vulnerability to access sensitive files and directories outside the intended access scope. Exploitation of this issue requires user interaction in… | 8.6 (v3.1, HIGH) |
| [CVE-2026-48410](https://nvd.nist.gov/vuln/detail/CVE-2026-48410) | 2026-08-11 | Lightroom Classic is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-48409](https://nvd.nist.gov/vuln/detail/CVE-2026-48409) | 2026-08-11 | Lightroom Classic is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-48408](https://nvd.nist.gov/vuln/detail/CVE-2026-48408) | 2026-08-11 | Lightroom Classic is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-48407](https://nvd.nist.gov/vuln/detail/CVE-2026-48407) | 2026-08-11 | Lightroom Classic is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-48406](https://nvd.nist.gov/vuln/detail/CVE-2026-48406) | 2026-08-11 | Lightroom Classic is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-48405](https://nvd.nist.gov/vuln/detail/CVE-2026-48405) | 2026-08-11 | Lightroom Classic is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-48404](https://nvd.nist.gov/vuln/detail/CVE-2026-48404) | 2026-08-11 | Lightroom Classic is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |
| [CVE-2026-48397](https://nvd.nist.gov/vuln/detail/CVE-2026-48397) | 2026-08-11 | Lightroom Classic is affected by a Deserialization of Untrusted Data vulnerability that could result in arbitrary code execution in the context of the current user. An attacker could exploit this vulnerability to execute arbitrary code. Exploitation of this issue requires user interaction in that a victim must open a malicious file. Scope is changed. | 8.6 (v3.1, HIGH) |
| [CVE-2026-47940](https://nvd.nist.gov/vuln/detail/CVE-2026-47940) | 2026-08-11 | Lightroom Classic is affected by an Integer Overflow or Wraparound vulnerability that could result in arbitrary code execution in the context of the current user. Exploitation of this issue requires user interaction in that a victim must open a malicious file. | 7.8 (v3.1, HIGH) |

## Threat intelligence and security research

No six-month security or malware story was verified for this exact Mac App Store Lightroom product. The [August 2026 Classic advisory](https://www.adobe.com/trust/security/products/lightroom/apsb26-94.html) is relevant only as an identity exclusion, not a finding against this card.

## Sources

- [Adobe Lightroom Mac App Store item 1451544217](https://apps.apple.com/us/app/adobe-lightroom-photo-editor/id1451544217) (third party)
- [Exact Store item crash report and executable path](https://community.adobe.com/questions-680/adobe-lightroom-quit-unexpectedly-error-code-922688) (third-party user submission)
- [Adobe system requirements](https://helpx.adobe.com/lightroom/desktop/introduction/system-requirements.html) (first party)
- [Adobe Windows process and install directory](https://community.adobe.com/questions-680/lr-5-5-not-opening-on-win-10-924754) (first-party community manager)
- [Adobe Lightroom sync network endpoints](https://helpx.adobe.com/business/enterprise/manage-services/configure-services/network-endpoints.html) (first party)
- [Adobe Lightroom and Classic comparison](https://helpx.adobe.com/lightroom-classic/desktop/kb/lightroom-feature-comparison.html) (first party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Adobe%20Lightroom) (third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (first party)
