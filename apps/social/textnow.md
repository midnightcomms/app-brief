---
title: TextNow
slug: textnow
category: social
summary: VoIP calling and messaging service with a Windows desktop Store client and a shared account across devices.
vendor: TextNow Inc.
website: https://www.textnow.com/
chart_aliases:
- source_type: windows
  source_id: 9N43SPJLCXCV
  name: TextNow - Unlimited Texts + Calls
  identity_source: https://www.microsoft.com/en-us/p/textnow-unlimited-texts-calls/9n43spjlcxcv
  corroboration_source: https://apps.microsoft.com/detail/9n43spjlcxcv
  scope_note: Microsoft's live Windows.Desktop catalog maps this Store ID to Enflick.TextNow-UnlimitedTextCalls_dkxvxr4vem6pc; independent process inventories observe TextNow.exe beneath that package's app folder in historical versions.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store product 9N43SPJLCXCV and its Enflick.TextNow-UnlimitedTextCalls package family; the vendor also describes a direct desktop download, whose installer footprint is not established here.
  source: https://apps.microsoft.com/detail/9n43spjlcxcv
  source_party: first-party
- name: macOS
  scope: Vendor states that a Mac desktop application is available, but its process and bundle path were not established in this review.
  source: https://help.textnow.com/hc/en-us/articles/360052815553-What-is-TextNow
  source_party: first-party
indicators:
  binaries:
  - value: TextNow.exe
    role: Main process observed within the exact Windows Store package family; pair with package-root path.
    source: https://www.file.net/process/textnow.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Enflick.TextNow-UnlimitedTextCalls_
    role: Version-independent prefix for the reviewed Microsoft Store package; observed images reside in its app subfolder.
    source: https://www.file.net/process/textnow.exe.html
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# TextNow

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=TextNow). NVD search did not establish an exact CPE for the reviewed TextNow product. Similar names and other editions are excluded.

## Application brief

[TextNow](https://help.textnow.com/hc/en-us/articles/360052815553-What-is-TextNow) provides a telephone number for VoIP calls and text messages to numbers in the United States and Canada, with optional paid international calling. A user can access the same account on multiple devices. For this chart item, the reviewed desktop identity is Microsoft Store product [`9N43SPJLCXCV`](https://apps.microsoft.com/detail/9n43spjlcxcv), whose live Windows.Desktop catalog maps to `Enflick.TextNow-UnlimitedTextCalls_dkxvxr4vem6pc`. The Windows app is a messaging and calling client; its presence does not establish the account owner, call activity, or business authorization.

## Operating system support

The vendor [states](https://help.textnow.com/hc/en-us/articles/360052815553-What-is-TextNow) that Windows and Mac desktop downloads are available, alongside mobile apps and browser access. The process and path indicators below are limited to the **Windows Microsoft Store package**. The direct Windows installer and Mac desktop build require separate endpoint evidence before they can produce detections. Browser access does not imply a local client.

## Endpoint footprint

An [independent Windows process inventory](https://www.file.net/process/textnow.exe.html) reports `TextNow.exe` beneath `C:\Program Files\WindowsApps\Enflick.TextNow-UnlimitedTextCalls_21.0.0.0_x64__dkxvxr4vem6pc\app\`. A [second file observation](https://softwaretested.com/file-library/file/textnow.exe-textnow-inc./) records version `2.0.51.0` under the same package family and `app` directory, plus a user cache under `%USERPROFILE%\AppData\Local\Packages\Enflick.TextNow-UnlimitedTextCalls_dkxvxr4vem6pc\LocalCache\Roaming\TextNow\`. These are historical observations, so the detection uses the version-independent WindowsApps prefix with the process name. Confirm the currently installed package family and full executable path on the endpoint. The cache is context, not an independent installation signal.

The separately distributed macOS edition has no reviewed process and installed image path in this package-scoped brief.

## Network telemetry

Calls, messages, account sign-in, and advertising require network access, but the reviewed sources did not establish a stable hostname exclusive to the Windows Store client. `textnow.com` browsing may represent web use alone. Do not infer app installation from DNS or web traffic; correlate network events with `TextNow.exe`, its verified package root, the user session, and the destination actually observed in the environment.

## Signing certificates

The [file observation](https://softwaretested.com/file-library/file/textnow.exe-textnow-inc./) reports **TextNow Inc.** as the digital signer for a historical `TextNow.exe` sample. A leaf certificate subject, serial, thumbprint, validity period, and current Store-package signature were not available, so no certificate IOC is emitted. Verify the current MSIX publisher and Authenticode signature locally before treating signer name as an independent condition.

## Company and iconography

TextNow's [company culture manual](https://static.textnow.com/press/TextNow_Culture_Manual.pdf) states that the company was founded in **2009**. A [company-issued release](https://www.newswire.ca/news-releases/textnow-surpasses-1-billion-in-revenue-without-outside-investment-827523563.html) identifies **Waterloo, Ontario, Canada** as its founding location and describes an advertising-supported free wireless service in the United States. These are publisher facts, not the date the reviewed Store package first shipped. Use the current [Store listing](https://apps.microsoft.com/detail/9n43spjlcxcv) for product name and icon reference; a familiar phone-service logo alone is not an endpoint identity.

## Analyst notes

The package family and image path distinguish the reviewed Store build from a website session, direct Windows installer, and unrelated programs named `TextNow.exe`. Pair filename and package root in hunts, then verify package version and signature. A legitimate communications app can carry sensitive messages without being suspicious by itself. Review account, traffic, and policy context before drawing conclusions.

## TPRM intake considerations

**Potential risk.** Business conversations and phone numbers may be stored with a consumer communications provider and synchronized across endpoints. Advertising, account recovery, retention, spam controls, and third-party service providers can affect data handling. VoIP numbers may not meet an organization's requirements for regulated communications or identity verification.

**Questions and evidence to request.** Confirm intended business use, allowed data classes, account ownership, access and recovery controls, retention and deletion, export and audit availability, encryption and subprocessors, advertising data use, incident notification, fraud controls, and geographic processing. Identify who deploys and updates the desktop client, verify its signer and package version, and define offboarding for the number, account, cached messages, and local app data.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:30:27Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware research was verified as a finding against this exact **Windows Store package**. Reports of SMS fraud or abuse involving VoIP numbers should be investigated as account and communications activity; they are not evidence that the installed TextNow client is malicious.

## Sources

- [Microsoft Store product 9N43SPJLCXCV and current iconography](https://apps.microsoft.com/detail/9n43spjlcxcv) (First party)
- [Microsoft live product catalog, Windows.Desktop package-family mapping](https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9N43SPJLCXCV?market=US&locale=en-US&deviceFamily=Windows.Desktop) (First party; reviewed 2026-12-28 UTC)
- [TextNow service and desktop support](https://help.textnow.com/hc/en-us/articles/360052815553-What-is-TextNow) (First party)
- [Windows process and package-path inventory](https://www.file.net/process/textnow.exe.html) (Third party)
- [Second historical file, signer-name, and cache observation](https://softwaretested.com/file-library/file/textnow.exe-textnow-inc./) (Third party)
- [TextNow culture manual and founding year](https://static.textnow.com/press/TextNow_Culture_Manual.pdf) (First party)
- [Company-issued founding-location release](https://www.newswire.ca/news-releases/textnow-surpasses-1-billion-in-revenue-without-outside-investment-827523563.html) (First party content, third-party host)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=TextNow) (Third party)
- [Older Android-only TextNow CVE](https://nvd.nist.gov/vuln/detail/CVE-2024-36437) (Third party; scope exclusion)
