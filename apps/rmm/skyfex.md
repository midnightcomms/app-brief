---
title: SkyFex Remote Desktop
slug: skyfex
vendor: Tomsk Inc.
website: https://www.skyfex.com/
summary: Historical browser-mediated Windows remote-support service with an installed ActiveX component and optional unattended-access host.
category: rmm
updated: '2026-12-10'
updated_utc: '2026-12-10T13:16:17Z'
supported_os:
- name: Windows
  scope: SkyFex Remote Desktop host/control component for legacy browsers, plus an optional unattended-access service.
  source: https://www.skyfex.com/tour/downloads.php
  source_party: first-party
indicators:
  binaries:
  - value: SkyFexRC.exe
    role: Windows SkyFex Remote Control Service in an observed installed SkyFex Remote Desktop package.
    source: https://www.shouldiremoveit.com/SkyFex-Remote-Desktop-52163-program.aspx
    source_party: third-party
  - value: skyfex.exe
    role: Vendor-distributed Windows ActiveX control installer, not a persistent session process.
    source: https://www.skyfex.com/tour/downloads.php
    source_party: first-party
    detect: false
  - value: skyfexua.exe
    role: Vendor-distributed unattended-access service installer; installed service image differs.
    source: https://www.skyfex.com/tour/downloads.php
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\SkyFex\
    role: Observed Windows Remote Desktop installed-component folder.
    source: https://www.shouldiremoveit.com/SkyFex-Remote-Desktop-52163-program.aspx
    source_party: third-party
  domains:
  - value: skyfex.com
    role: Vendor's historical browser session and account domain; a visit alone does not prove installed control.
    source: https://www.skyfex.com/terms.php
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SkyFex
  scope_note: No exact NVD CPE for SkyFex Remote Desktop was returned; the successor DeskRoll is a separate product.
cve_snapshot:
  checked_utc: '2026-12-10T13:16:17Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# SkyFex Remote Desktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SkyFex). No exact NVD CPE for SkyFex Remote Desktop was returned; the successor DeskRoll is a separate product.

## Application brief

SkyFex Remote Desktop provided attended browser-mediated support: an expert and customer joined through the SkyFex service, then an installed browser control enabled screen viewing and, with consent, remote control. Pro options included file transfer and unattended access. The [publisher's component download page](https://www.skyfex.com/tour/downloads.php) lists an Internet Explorer ActiveX installer, Firefox and Chrome plug-ins, and a separate unattended-access service installer. A [publisher whitepaper](https://www.skyfex.com/tour/whitepapers/SkyFex_Pro_Whitepaper.pdf#page=2) describes the support session and states that end users did not need a conventional full application install. This is an older Windows browser-control product, not the later DeskRoll service.

## Endpoint footprint

An independent [installed-file census](https://www.shouldiremoveit.com/SkyFex-Remote-Desktop-52163-program.aspx) lists `SkyFexRC.exe`, `AxSkyFex.dll`, `base_engine.dll`, and `SkyFexCore.dll` under `C:\Program Files\SkyFex\`. The vendor [lists `skyfex.exe`](https://www.skyfex.com/tour/downloads.php) as an ActiveX installer and `skyfexua.exe` as an unattended-access service installer. Those filenames identify bootstrap packages, not necessarily the persistent installed service. The browser plug-in may run inside the browser process, so absence of a standalone `SkyFexRC.exe` does not rule out the plug-in. No native Mac or Linux SkyFex host was established; the [vendor explicitly identified Mac support as a DeskRoll difference](https://blog.skyfex.com/).

## Operating system support

- **Windows:** Legacy browser-control and optional unattended-access components ([publisher downloads](https://www.skyfex.com/tour/downloads.php); first party).

## Network telemetry

The [service terms](https://www.skyfex.com/terms.php) identify `skyfex.com` as the SkyFex Remote Desktop service site. The reviewed sources do not establish a stable relay hostname, current IP range, or version-independent port set. A browser visit to the domain is weaker than a SkyFex control installed under its product folder; correlate browser plug-in activation, `SkyFexRC.exe`, remote-control timing, and the technician account. `deskroll.com` belongs to a separate successor product and is excluded from SkyFex detections.

## Signing certificates

The [publisher whitepaper](https://www.skyfex.com/tour/whitepapers/SkyFex_Pro_Whitepaper.pdf#page=2) says SkyFex components were Authenticode signed. It does not name a signer subject, leaf certificate, serial, or thumbprint for the observed `SkyFexRC.exe` build. Signing identity is **not established** at the sample level; inspect the actual installed DLL and executable before writing an allowlist.

## Company and iconography

The [service terms](https://www.skyfex.com/terms.php) identify **Tomsk Inc.** as the SkyFex operator, and the [publisher whitepaper](https://www.skyfex.com/tour/whitepapers/SkyFex_Free_Whitepaper.pdf#page=3) calls SkyFex its remote-desktop division. A [California business record mirror](https://www.bizprofile.net/ca/cupertino/tomsk-inc) places Tomsk Inc. in Cupertino, United States; a verified incorporation year was not established. SkyFex's [company profile](https://www.crunchbase.com/organization/skyfex) says the service began offering a free version in **2005**, which is a product history date rather than an authenticated Tomsk founding date. The vendor's download page and whitepaper show the historic blue SkyFex wordmark; no logo file is reproduced here.

## Analyst notes

Inspect Windows browser-control registration and the SkyFex installed folder alongside `SkyFexRC.exe`; the vendor's small `skyfex.exe` can be only a downloader/installer. An unattended-access deployment deserves service configuration, technician account, remote-session, and file-transfer review. Older browser plug-ins may persist after the service has changed. Avoid merging this product with DeskRoll or treating every `skyfex.com` visit as a remote session.

## TPRM intake considerations

The historic ActiveX/plug-in model and optional unattended control warrant scrutiny of supported browser versions, signed control updates, remote consent, privileged execution, technician MFA, session logging, file-transfer handling, and vendor support status. The [SkyFex registration page](https://www.skyfex.com/register/) no longer accepts new registrations and directs new users to DeskRoll. A new intake should establish whether a supported SkyFex contract and security maintenance still exist before approving any legacy browser component.

**Intake evidence requests**

- Supply the exact installer, control DLL, service executable, hashes, Authenticode subjects, and support lifecycle.
- Document browser compatibility, plug-in privileges, session consent, unattended enrollment, and technician MFA.
- Identify service endpoints, TLS and relay behavior, hosting location, audit retention, and file-transfer limits.
- Show upgrade or retirement plans and separation from DeskRoll accounts and agents.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:16:17Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No SkyFex Remote Desktop-specific malware or security-research report published in the preceding six months was independently verified. DeskRoll research is excluded because the products have different installed artifacts.

## Sources and credits

- [SkyFex component downloads](https://www.skyfex.com/tour/downloads.php) (First party)
- [SkyFex service terms](https://www.skyfex.com/terms.php) (First party)
- [SkyFex Pro whitepaper](https://www.skyfex.com/tour/whitepapers/SkyFex_Pro_Whitepaper.pdf#page=2) (First party)
- [SkyFex installed-file inventory](https://www.shouldiremoveit.com/SkyFex-Remote-Desktop-52163-program.aspx) (Third party)
- [LOLRMM SkyFex source lead](https://lolrmm.io/tools/skyfex/) (Third party; successor DeskRoll paths excluded)
