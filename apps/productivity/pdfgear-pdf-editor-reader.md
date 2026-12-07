---
title: 'PDFgear: PDF Editor & Reader'
slug: pdfgear-pdf-editor-reader
category: productivity
summary: Mac PDF editor for text, page, form, OCR, conversion, signatures, and optional AI document assistance.
vendor: PDF GEAR TECH PTE. LTD.
website: https://www.pdfgear.com/pdfgear-for-mac/
updated: '2026-12-07'
updated_utc: '2026-12-07T02:56:02Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 6469021132; main image was observed in an App Store build 2.9 crash report from October 2024.
  source: https://apps.apple.com/us/app/pdfgear-pdf-editor-reader/id6469021132
  source_party: third-party
- name: Windows
  scope: Separate vendor Windows edition. Its executables and install paths were not reviewed for this Mac Store card.
  source: https://www.pdfgear.com/pdfgear-for-windows/index.htm
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: PDFgear
      role: Main process observed for Mac App Store item 6469021132, build 2.9; check current versions before using as a strict allow rule
      source: https://www.reddit.com/r/PDFgear/comments/1gb9vqn/pdfgear_keeps_crashing/
      source_party: third-party
    paths:
    - value: /Applications/PDFgear.app/Contents/MacOS/PDFgear
      role: Main app image in exact Mac App Store item 6469021132; other install roots are possible
      source: https://www.reddit.com/r/PDFgear/comments/1gb9vqn/pdfgear_keeps_crashing/
      source_party: third-party
recent_research:
- title: 'BeCtrl: policy lures, borrowed apps'
  url: https://rogueauthority.org/bectrl-policy-lures-borrowed-apps
  published_utc: '2026-11-13'
  scope_note: Windows DLL sideloading used a validly signed PDFgear RegExt.exe helper with malicious CommonLib.dll; it does not describe the Mac App Store package or establish a PDFgear vulnerability.
- title: Lotuslite V2 talks to port 53 without speaking DNS
  url: https://stateless-re.github.io/2026/lotuslite-v2-pro1/
  published_utc: '2026-11-22'
  scope_note: Windows malware research analyzes a fake PDFgear CommonLib.dll loaded by a signed helper; the macOS app, its signature, and its network traffic are outside scope.
---

# PDFgear: PDF Editor & Reader

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PDFgear). No exact NVD CPE was established for the PDF GEAR TECH macOS client. PDF-XChange Editor is a separate product; do not import its CVEs by name similarity.

## Application brief

The [Mac App Store item 6469021132](https://apps.apple.com/us/app/pdfgear-pdf-editor-reader/id6469021132) is a Mac-only distribution of PDFgear by PDF GEAR TECH PTE. LTD. It opens and edits PDF text and images, annotates pages, fills forms, performs OCR and file conversion, reorganizes and compresses pages, and supports local signatures. [PDFgear's Mac feature page](https://www.pdfgear.com/pdfgear-for-mac/) also describes a built-in AI assistant that can summarize and answer questions about an open document. The distinction matters for intake: normal local document editing and AI-assisted analysis have different data-flow questions. The Store page currently specifies macOS 12 or later. [Store listing](https://apps.apple.com/us/app/pdfgear-pdf-editor-reader/id6469021132) (third party); [Mac features](https://www.pdfgear.com/pdfgear-for-mac/) (first party).

## Operating system support

- **macOS:** Exact Store item `6469021132`, with reviewed app image and bundle identifier from a build 2.9 crash report. The listing says macOS 12 or later. [App Store](https://apps.apple.com/us/app/pdfgear-pdf-editor-reader/id6469021132) (third party); [crash report](https://www.reddit.com/r/PDFgear/comments/1gb9vqn/pdfgear_keeps_crashing/) (third party).
- **Windows:** Vendor offers a separate desktop edition. Its process, package path, and signer are not attributed to this Mac Store build. [PDFgear for Windows](https://www.pdfgear.com/pdfgear-for-windows/index.htm) (first party).

The separately listed mobile PDF Gear app is outside the desktop chart item. [Developer's App Store catalog](https://apps.apple.com/us/developer/pdf-gear-tech-pte-ltd/id1700412852) (third party).

## Endpoint footprint

An [October 2024 crash report](https://www.reddit.com/r/PDFgear/comments/1gb9vqn/pdfgear_keeps_crashing/) (third party) contains **App Item ID `6469021132`**, bundle identifier `com.pdfeditor.pdfeditormac`, process `PDFgear`, and image `/Applications/PDFgear.app/Contents/MacOS/PDFgear` in one record. That ties the observed process and path to this exact Store item rather than a namesake PDF tool. It describes version 2.9; verify the current bundle, image, and package receipt on a managed Mac before turning the path into a blocking control. `/Applications` is the observed location, not the only possible installation root. No Windows binary is included in this Mac profile's detection inventory.

## Network telemetry

No app-specific service hostname was independently verified. The [vendor privacy notice](https://www.pdfgear.com/privacy/) (first party) says that, after explicit in-app consent to AI features, PDF content, entered chat text, and limited metadata **may be sent** to Microsoft Azure OpenAI Service. The notice also describes usage analytics and international processing; it does not supply a stable endpoint hostname for a reliable product-specific network hunt. Attribute traffic to the observed process and confirm the feature in use before concluding that document content left the Mac. A request to `pdfgear.com` can also be an ordinary website visit and is not a presence detector.

## Signing certificates

The [same crash report](https://www.reddit.com/r/PDFgear/comments/1gb9vqn/pdfgear_keeps_crashing/) records macOS `codeSigningTeamID` **`HFJS6TAVDF`** for Store build 2.9. It does not show a leaf certificate subject, serial, expiry, or fingerprint, so this card does not publish a certificate allow rule. The [App Store](https://apps.apple.com/us/app/pdfgear-pdf-editor-reader/id6469021132) identifies the seller as PDF GEAR TECH PTE. LTD.; seller metadata and historical Team ID should be reconciled against the current installed code signature before allowlisting. Signed PDFgear Windows helpers seen in malware research are a separate OS and package scope.

## Company and iconography

The Store seller is **PDF GEAR TECH PTE. LTD.** A [Singapore registry-data aggregator](https://www.companies.sg/business/202026788N/PDF-GEAR-TECH-PTE-LTD) (third party) records UEN `202026788N`, incorporation on **2 September 2020**, and Singapore registration. The [vendor privacy notice](https://www.pdfgear.com/privacy/) (first party) independently names the company, while the [Mac Store listing](https://apps.apple.com/us/app/pdfgear-pdf-editor-reader/id6469021132) (third party) supplies current iconography and seller identity. Use the Store item ID, bundle ID, and current signature to identify the product; a blue PDF-style icon is not unique evidence. Confirm corporate registry details with an official extract for contractual diligence.

## Analyst notes

Recent malware research describes a Windows attack that borrowed a signed PDFgear helper, `RegExt.exe`, to load an attacker-made `CommonLib.dll`. That makes an unexpected Windows helper under a user-writable staging directory a different question from routine Mac PDFgear use. It does **not** establish compromise of the Mac Store package or a PDFgear CVE. The main Mac image and path are useful presence leads; use installed Store receipts, bundle ID, signature, and application version for attribution.

## TPRM intake considerations

**Potential risk.** The app routinely opens sensitive PDFs, and OCR, conversion, editing, and optional AI analysis can expose document contents to different processing paths. A PDF parser handles untrusted file content. The Windows helper has appeared in a DLL sideloading malware chain, which warrants endpoint execution controls for the Windows edition but should not be misrepresented as a Mac incident.

**Evidence to request.** Record approved document classes, whether AI assistance is enabled, how explicit consent is obtained, Azure OpenAI region and retention terms, subprocessors, analytics settings, DPA and deletion terms, update cadence, security contact, and the current Mac Store code signature. Test an example confidential PDF with AI disabled and enabled to validate actual outbound traffic. For Windows deployments, review whether helper executables can load DLLs from writable folders and whether the vendor has a documented mitigation.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T23:04:51Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [BeCtrl: policy lures, borrowed apps](https://rogueauthority.org/bectrl-policy-lures-borrowed-apps) (13 November 2026, third party): a signed PDFgear Windows `RegExt.exe` helper was paired with a malicious `CommonLib.dll`. This concerns a borrowed Windows binary and attacker delivery, not the Mac Store build.
- [Lotuslite V2 talks to port 53 without speaking DNS](https://stateless-re.github.io/2026/lotuslite-v2-pro1/) (22 November 2026, third party): independent analysis of the fake Windows PDFgear library and its non-DNS protocol over UDP 53. Its C2 addresses are campaign IOCs, not legitimate PDFgear service destinations.

## Sources

- [Exact Mac App Store item 6469021132](https://apps.apple.com/us/app/pdfgear-pdf-editor-reader/id6469021132) (third party)
- [PDFgear Mac feature page](https://www.pdfgear.com/pdfgear-for-mac/) (first party)
- [PDFgear Windows product page](https://www.pdfgear.com/pdfgear-for-windows/index.htm) (first party)
- [Exact Store item crash report: process, path, bundle, and Team ID](https://www.reddit.com/r/PDFgear/comments/1gb9vqn/pdfgear_keeps_crashing/) (third party)
- [PDFgear privacy notice and AI processing terms](https://www.pdfgear.com/privacy/) (first party)
- [Singapore registry-data company profile](https://www.companies.sg/business/202026788N/PDF-GEAR-TECH-PTE-LTD) (third party)
- [BeCtrl malware analysis](https://rogueauthority.org/bectrl-policy-lures-borrowed-apps) (third party)
- [Lotuslite V2 protocol research](https://stateless-re.github.io/2026/lotuslite-v2-pro1/) (third party)
- [NVD PDFgear CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PDFgear) (third party)
