---
title: Drawboard PDF + Notes
slug: drawboard-pdf
category: productivity
summary: Windows PDF annotation, editing and collaborative review application with pen and touch workflows.
vendor: Drawboard Pty Ltd
website: https://www.drawboard.com/pdf
chart_aliases:
- source_type: windows
  source_id: 9WZDNCRFHWQT
  name: Drawboard PDF + Notes
  identity_source: https://www.microsoft.com/en-us/p/drawboard-pdf-notes/9wzdncrfhwqt
  corroboration_source: https://www.drawboard.com/licensing
  scope_note: Exact Windows Store Drawboard PDF family Drawboard.DrawboardPDF_gqbn7fs4pywxm; executable observation
    is historical version 5.19 and requires current-device validation.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Exact Microsoft Store Drawboard PDF package; documented UWP .appxbundle distribution.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRFHWQT?market=US&languages=en-US
  source_party: third-party
indicators:
  binaries:
  - value: Db.App.exe
    role: Historically observed Drawboard PDF Store package image; require exact package path
    source: https://www.freefixer.com/library/file/Db.App.exe-296980/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Drawboard.DrawboardPDF_*__gqbn7fs4pywxm\Db.App.exe
    role: Version-tolerant Store image pattern based on an observed 5.19.0.0 x86 package
    source: https://www.freefixer.com/library/file/Db.App.exe-296980/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Drawboard PDF + Notes

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Drawboard+PDF+%2B+Notes). NVD search did not establish an exact CPE for the reviewed Drawboard PDF + Notes product. Similar names and other editions are excluded.

## Application brief

[Drawboard's product](https://www.drawboard.com/pdf) supports pen-oriented PDF markup, annotation, document editing and collaborative review. Drawboard markets it to design, construction, education and other document-heavy teams. Its [Windows licensing guide](https://www.drawboard.com/licensing) explains that Drawboard PDF uses a UWP `.appxbundle`, including for enterprise sideloading; the reviewed chart identity is the Microsoft Store package. Organization licensing and cloud collaboration can add account and content flows beyond local annotation.

## Operating system support

The reviewed native endpoint is **Windows**. A browser-accessible collaboration service does not establish a macOS or Linux application image. Verify a separate native product identity before extending endpoint detections to another OS.

## Endpoint footprint

The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRFHWQT?market=US&languages=en-US) identifies package family `Drawboard.DrawboardPDF_gqbn7fs4pywxm`. A [third-party observed file record](https://www.freefixer.com/library/file/Db.App.exe-296980/) identifies `Db.App.exe` as Drawboard PDF version 5.19.0.0 at `C:\Program Files\WindowsApps\Drawboard.DrawboardPDF_5.19.0.0_x86__gqbn7fs4pywxm\Db.App.exe`. The brief uses a version-tolerant path guard, but that sample is from 2019 and the catalog now advertises a newer 6.x package. Investigators should confirm the current package image before relying on the process name in an allowlist. `Db.App.exe` by itself is insufficient evidence.

## Network telemetry

Account sign-in, subscription validation, cloud documents, sync, sharing and review may use Drawboard services. The [privacy statement](https://www.drawboard.com/privacy) also describes integrated service providers. A connection to the publisher domain can originate from a browser, and cloud endpoints may change. No standalone domain detection is supplied; correlate network activity with package identity, signed-in tenant and document audit events.

## Signing certificates

The [catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRFHWQT?market=US&languages=en-US) reports an opaque Store package publisher CN (`3CCF3A32-EA16-47A1-B27A-BC4D10D7E322`), while the historical [FreeFixer record](https://www.freefixer.com/library/file/Db.App.exe-296980/) says its sampled `Db.App.exe` was unsigned. These are different signing observations and do not establish the present leaf certificate for current packages. Confirm package and executable signer, chain and hashes on the target device. **Drawboard** is the observed product company name, not a verified current certificate subject.

## Company and iconography

The [company page](https://www.drawboard.com/company) identifies **Drawboard Pty Ltd** as a Melbourne, Australia PDF and collaboration company active since **2011**, with Alistair Michener listed as founder and CEO. A [Microsoft business profile](https://download.microsoft.com/documents/australia/protege/files/Business-Profiles/Drawboard_Business_Profile.pdf) states incorporation in **mid-2012**, distinguishing product activity from legal incorporation. Drawboard's Store listing presents the branded drawing/PDF identity; copied iconography cannot substitute for package-family and signer validation.

## Analyst notes

The path is a package-presence lead. It cannot establish whether a document was read, exported, shared or synchronized. The observed image is historical; current builds should be sampled before using this process for negative controls. Check user, package version, organization license, document locations and cloud audit logs.

## TPRM intake considerations

**Potential risk.** Drawboard may process design drawings, contracts, marked-up financial or personal information, and project comments. Cloud collaboration creates content-sharing, data-residency and account-takeover exposure in addition to the local app.

**Questions and evidence to request.** Ask which documents remain local versus hosted, where content and backups reside, how tenant sharing and external guests are restricted, and whether SSO/MFA and audit logs are available. Request the vendor's security assurance, subprocessors, retention/deletion policy, incident notification terms, vulnerability process and enterprise deployment/signing guidance. Evaluate the appropriate Store and sideloaded package channels separately.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:29:10Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month research story was established as a compromise of this exact Store package. General malicious PDF or document-sharing reports should not be attributed to Drawboard PDF without product evidence.

## Sources

- [Exact Store listing](https://www.microsoft.com/en-us/p/drawboard-pdf-notes/9wzdncrfhwqt) (Store platform; ranked identity; reviewed 2026-12-28T16:28:02Z)
- [Exact Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRFHWQT?market=US&languages=en-US) (Store platform; package family and version; reviewed 2026-12-28T16:28:02Z)
- [Drawboard licensing guide](https://www.drawboard.com/licensing) (First party; Windows UWP packaging; reviewed 2026-12-28T16:28:02Z)
- [Historical Drawboard package image observation](https://www.freefixer.com/library/file/Db.App.exe-296980/) (Third party; `Db.App.exe` and exact 5.19 Store path; reviewed 2026-12-28T16:28:02Z)
- [Drawboard company page](https://www.drawboard.com/company) (First party; Melbourne origin, 2011 activity and founder; reviewed 2026-12-28T16:28:02Z)
- [Microsoft business profile](https://download.microsoft.com/documents/australia/protege/files/Business-Profiles/Drawboard_Business_Profile.pdf) (Third party hosted by Microsoft; mid-2012 incorporation; reviewed 2026-12-28T16:28:02Z)
- [Drawboard privacy statement](https://www.drawboard.com/privacy) (First party; cloud content and service providers; reviewed 2026-12-28T16:28:02Z)
