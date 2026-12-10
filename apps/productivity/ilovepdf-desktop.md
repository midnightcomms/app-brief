---
title: iLovePDF Desktop
slug: ilovepdf-desktop
category: productivity
summary: Local PDF reading, editing, conversion, compression, and document protection client.
vendor: ILOVEPDF S.L.
website: https://www.ilovepdf.com/desktop
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Vendor desktop app offered through Microsoft Store and business installer channels; executable evidence covers a vendor installer build, not a sampled Store MSIX.
  source: https://www.ilovepdf.com/desktop
  source_party: first-party
- name: macOS
  scope: Vendor-offered Mac App Store edition; its process and path were not established in this review.
  source: https://www.ilovepdf.com/desktop
  source_party: first-party
indicators:
  binaries:
  - value: iLovePDF.exe
    role: Vendor desktop executable named in product instructions and observed in a Windows installer build
    source: https://plataformaeducativauds.com.mx/assets/trabajos/2022/08/62f7f7cc6a3a4/tareas/f1570081153bc0b44682827a1d4dafc9.pdf
    source_party: third-party
  paths:
  - value: C:\Program Files\iLovePDF\iLovePDF.exe
    role: Observed version 2.1.24 vendor installer path; not established for Microsoft Store package
    source: https://www.advanceduninstaller.com/iLovePDF-f27f42845387a4045ad304c876f19fd9-application.htm
    source_party: third-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths: []
recent_research: []
---

# iLovePDF Desktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=iLovePDF%20Desktop). The NVD CPE API returned zero candidates for "iLovePDF Desktop" on 2026-12-10. The NVD CVE keyword search also returned zero results. Web and mobile variants are excluded; this is not proof of no vulnerabilities.

## Application brief

[iLovePDF Desktop](https://www.ilovepdf.com/desktop) is ILOVEPDF S.L.'s native client for reading, editing, combining, splitting, compressing, converting, and protecting PDF files. The vendor says document processing can run locally and offline, while sign-in, licensing, e-signature, integrations, or support may use online services. Its [press kit](https://www.ilovepdf.com/press) dates the desktop launch to 2018. This card targets the desktop family, with specific Windows executable evidence; it does not turn use of the iLovePDF website into a native installation claim.

## Operating system support

- **Windows:** The vendor lists a Microsoft Store channel and separate business installers. The [store listing](https://www.microsoft.com/el-gr/p/ilovepdf-pdf-reader-%CE%BA%CE%B1%CE%B9-editor/9nlvzbz2wz28) is product identity **9NLVZBZ2WZ28**. Its exact MSIX process and path still need a sampled package. [Vendor desktop page](https://www.ilovepdf.com/desktop) (First party).
- **macOS:** The vendor lists a Mac App Store edition. Its executable name and bundle path are **not established** here; no macOS process or path detection is generated. [Vendor desktop page](https://www.ilovepdf.com/desktop) (First party).

## Endpoint footprint

The vendor's [Windows default-app instructions](https://plataformaeducativauds.com.mx/assets/trabajos/2022/08/62f7f7cc6a3a4/tareas/f1570081153bc0b44682827a1d4dafc9.pdf) name `iLovePDF.exe`. A [version 2.1.24 installer inventory](https://www.advanceduninstaller.com/iLovePDF-f27f42845387a4045ad304c876f19fd9-application.htm) reports `C:\Program Files\iLovePDF\iLovePDF.exe`, but the install directory can vary and that evidence is **not** from the Microsoft Store MSIX. The path is context only, excluded from detections. Confirm the installed package family, process image, and signer before attributing a Windows process hit to the Store listing.

The macOS binary, bundle path, and signed publisher are a research gap. The vendor's cross-platform support statement establishes availability, not an endpoint selector.

## Network telemetry

The vendor's [security guidance](https://www.ilovepdf.com/help/security) says the desktop app processes documents locally when files should remain on the device. Sign-in, subscription validation, e-signature, integrations, or support can still involve online data flows. No stable desktop-specific domain was verified, so this profile does not create a network destination detection. Correlate any connection with process, account, file workflow, and destination ownership.

## Signing certificates

The [Microsoft Store listing](https://www.microsoft.com/el-gr/p/ilovepdf-pdf-reader-%CE%BA%CE%B1%CE%B9-editor/9nlvzbz2wz28) names **ILOVEPDF S.L.** as publisher, but no product-specific PE signature subject, certificate fingerprint, serial, or current Store package signature was verified. The company's [ISO/IEC 27001 certificate](https://www.ilovepdf.com/docs/iso/18910675-BUK-ISO-IEC-27001-ILOVEPDF-EN.pdf) is a management-system certification, **not** a code-signing certificate. Collect local Authenticode evidence before signer hunts are enabled.

## Company and iconography

The [vendor's history](https://www.ilovepdf.com/help/about) says iLovePDF began in **2010** in **Barcelona, Spain**, founded by Marco Grossi. Its [press kit](https://www.ilovepdf.com/press) distinguishes the 2018 desktop launch from the original web service. The vendor product page and exact Store listing display current iLovePDF branding and iconography; the red PDF icon is not sufficient to distinguish a legitimate signed client from a lookalike.

## Analyst notes

The Windows `iLovePDF.exe` search is a product-family presence lead. The current Microsoft Store package **9NLVZBZ2WZ28** has not been inspected for its exact executable/path, so its chart record must stay In progress until Store-build endpoint evidence is obtained. Do not copy the installer path into a Store detection. Browser use and cloud processing require separate proxy and identity evidence.

## TPRM intake considerations

**Potential risk.** PDFs may contain contracts, regulated data, identity documents, or confidential intellectual property. Offline processing can reduce document upload, but licensed features, e-signatures, integrations, and support create separate data flows. PDF parsing and conversion also process untrusted document content.

**Questions and evidence to request.** Confirm the exact desktop edition, deployment channel, license, data classifications, whether documents or metadata leave the endpoint, identity and storage integrations, retention/deletion, DPA and subprocessors, ISO certificate scope, vulnerability disclosure, patch cadence, signer, and incident contact. Review local cache and temporary file handling for sensitive documents.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:09:07Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware report was verified as concerning this exact desktop client. General PDF malware stories and website security reviews are not attributed to this installed product.

## Sources

- [iLovePDF Desktop product, supported systems and local processing](https://www.ilovepdf.com/desktop) (First party)
- [iLovePDF company history and founder](https://www.ilovepdf.com/help/about) (First party)
- [iLovePDF press kit and desktop launch](https://www.ilovepdf.com/press) (First party)
- [Windows executable in product instructions](https://plataformaeducativauds.com.mx/assets/trabajos/2022/08/62f7f7cc6a3a4/tareas/f1570081153bc0b44682827a1d4dafc9.pdf) (Third party host)
- [Version 2.1.24 Windows installer path](https://www.advanceduninstaller.com/iLovePDF-f27f42845387a4045ad304c876f19fd9-application.htm) (Third party; not Store build)
- [Exact Microsoft Store listing](https://www.microsoft.com/el-gr/p/ilovepdf-pdf-reader-%CE%BA%CE%B1%CE%B9-editor/9nlvzbz2wz28) (Third party)
- [Vendor security and local-processing guidance](https://www.ilovepdf.com/help/security) (First party)
- [NVD CPE search endpoint](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=iLovePDF%20Desktop) (Third party; zero candidates at review)
