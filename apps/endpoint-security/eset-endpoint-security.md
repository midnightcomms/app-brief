---
title: ESET Endpoint Security
slug: eset-endpoint-security
category: endpoint-security
summary: ESET business endpoint prevention client for Windows and macOS, managed optionally through ESET PROTECT.
vendor: ESET
website: https://www.eset.com/int/business/endpoint-security/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:22:09Z'
supported_os:
- name: Windows
  scope: ESET Endpoint Security for Windows; features and version support follow the Windows edition.
  source: https://support.eset.com/en/news8989-eset-endpoint-security-and-eset-endpoint-antivirus-for-windows-version-130-servicing-update
  source_party: first-party
- name: macOS
  scope: ESET Endpoint Security for macOS; distinct package and component architecture.
  source: https://help.eset.com/ees_mac/10/en-US/requirements.html
  source_party: first-party
windows_process_path_guard: false
indicators:
  binaries:
  - value: ekrn.exe
    role: Windows ESET Service shared by Endpoint Security, Endpoint Antivirus, and consumer ESET Security; edition cannot be inferred from image and generic path.
    source: https://support.eset.com/en/news8989-eset-endpoint-security-and-eset-endpoint-antivirus-for-windows-version-130-servicing-update
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\ESET\ESET Security\
    role: Vendor-documented default Windows Endpoint Security installation directory, also used by other ESET editions; package identity required.
    source: https://help.eset.com/ees/11/en-US/change_installation_folder.html
    source_party: first-party
    detect: false
  - value: C:\ProgramData\ESET\ESET Security\
    role: Vendor-documented Windows data directory; context only.
    source: https://help.eset.com/ees/11/en-US/change_installation_folder.html
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: oaventd
      role: Mac Endpoint Security daemon also used by ESET consumer Cyber Security; package identity required.
      source: https://help.eset.com/changelogs/?lang=en&product=ees_mac
      source_party: first-party
      detect: false
    - value: sysinfod
      role: Mac information daemon also named in ESET consumer Cyber Security release notes; package identity required.
      source: https://help.eset.com/changelogs/?lang=en&product=ees_mac
      source_party: first-party
      detect: false
    - value: odscan
      role: v10 Endpoint Security on-demand scanner; runs only while a scan is invoked and needs its exact app-bundle path for product attribution.
      source: https://help.eset.com/ees_mac/10/en-US/terminal_on-demand_scan.html
      source_party: first-party
      image_path_guard: /Applications/ESET Endpoint Security.app/Contents/MacOS/odscan
      detect: true
    paths:
    - value: /Applications/ESET Endpoint Security.app/Contents/MacOS/odscan
      role: Vendor-documented v10 Endpoint Security on-demand scanner path; product-specific but intermittent.
      source: https://help.eset.com/ees_mac/10/en-US/terminal_on-demand_scan.html
      source_party: first-party
      detect: false
recent_research:
- title: 'ESET Customer Advisory: Local privilege escalation vulnerability in ESET security applications for macOS
    fixed (CVE-2026-7483)'
  url: https://support.eset.com/en/ca8974-eset-customer-advisory-local-privilege-escalation-vulnerability-in-eset-security-applications-for-macos-fixed
  published_utc: '2026-07-24'
  scope_note: First-party advisory explicitly names ESET Endpoint Security for macOS; fixed releases are version-specific.
- title: 'ESET Customer Advisory: Local privilege escalation vulnerability in ESET security applications for macOS
    fixed (CVE-2026-10610)'
  url: https://support.eset.com/en/ca8977-eset-customer-advisory-local-privilege-escalation-vulnerability-in-eset-security-applications-for-macos-fixed
  published_utc: '2026-07-24'
  scope_note: First-party advisory describes the macOS Uninstaller helper flaw and affected ESET Endpoint Security
    versions.
---

# ESET Endpoint Security

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:eset:endpoint_security:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ESET%20Endpoint%20Security). NVD has a generic Endpoint Security family; the July 2026 macOS CVEs are documented by ESET's product-specific advisories but not reliably counted through this generic CPE alone. ESET Endpoint Antivirus for Linux is a separate product.

## Application brief

[ESET Endpoint Security](https://www.eset.com/int/business/endpoint-security/) is ESET's business endpoint prevention client. The Windows product uses the ESET Service for scanning and policy enforcement; macOS uses separate daemons and system components. ESET PROTECT can deploy and manage it, but the PROTECT management agent is a different product. The [ESET download family](https://www.eset.com/in/business/download/) names **ESET Endpoint Antivirus for Linux** separately; Linux is not claimed as this Endpoint Security package. ESET PROTECT Entry appeared in [AV-Comparatives' 2026 business test](https://av-comparatives.org/tests/business-security-test-august-september-2026-factsheet/).

## Endpoint footprint

On Windows, ESET's [2026 servicing note](https://support.eset.com/en/news8989-eset-endpoint-security-and-eset-endpoint-antivirus-for-windows-version-130-servicing-update) specifically names `ekrn.exe` for Endpoint Security and Endpoint Antivirus. The [Windows installation guide](https://help.eset.com/ees/11/en-US/change_installation_folder.html) gives `C:\Program Files\ESET\ESET Security\` as default, with `C:\ProgramData\ESET\ESET Security\` for data. The process and install root also appear in ESET consumer editions, so they are context only; verify the installed MSI/package product identity or management enrollment before calling the endpoint Endpoint Security.

On macOS, the [Endpoint Security changelog](https://help.eset.com/changelogs/?lang=en&product=ees_mac) names `oaventd` and `sysinfod` daemons in current release notes, while ESET's [consumer release notes](https://www.eset.com/us/download/home/) also name them. The [v10 Mac command reference](https://help.eset.com/ees_mac/10/en-US/terminal_on-demand_scan.html) gives `/Applications/ESET Endpoint Security.app/Contents/MacOS/odscan` for user-invoked scans; `odscan` is not a resident service. The generated Mac process hunts require this exact full image path in every query language. A hit establishes execution of the Endpoint Security scanner; absence of a hit does not show the client is absent. The [v10 system requirements](https://help.eset.com/ees_mac/10/en-US/requirements.html) scope macOS compatibility.

Reviewed 2026-12-10T16:22:09Z UTC. Shared ESET engine names are excluded from edition-specific automatic searches; a bundle ID and package receipt should accompany process evidence.

## Network telemetry

The reviewed documentation did not establish a static destination unique to Endpoint Security across tenants. ESET update repositories, LiveGrid submission, ESET PROTECT management, and proxy settings represent different traffic purposes. Correlate `ekrn.exe`/Mac daemon traffic with current tenant settings and approved egress; a generic `eset.com` connection is insufficient.

## Signing certificates

A [third-party 2026 endpoint sample inventory](https://analysepc.malekal.com/en/software/eset/) observes signer **ESET, spol. s r.o.** for `C:\Program Files\ESET\ESET Security\ekrn.exe`. That process is shared with other ESET products, so the signer does not distinguish the Endpoint Security edition. No current leaf certificate SHA-256 fingerprint and validity interval were verified here; inspect the deployed binary and macOS Team ID.

## Company and iconography

[ESET's company history](https://www.eset.com/sg/about/newsroom/press-releases1/awards/celebrating-30-years-of-continuous-progress-and-innovation/) says it was founded in **1992** in **Bratislava**, now **Slovakia**. The current [product page](https://www.eset.com/int/business/endpoint-security/) carries the ESET wordmark and Endpoint Security identity; use it for approved iconography and packaging names. Confirm the contracting entity and any distributor relationship.

## Analyst notes

The Windows `ekrn.exe` and macOS daemons do not by themselves prove the Endpoint Security edition. Pair process/path observations with ESET package inventory, service metadata, signer, management registration, and installed version. Two July 2026 Mac privilege-escalation advisories require branch-specific fixed-version checks.

## TPRM intake considerations

**Potential risk.** The client inspects files and processes, may submit suspicious samples to ESET cloud analysis, and can be controlled from ESET PROTECT. The Mac advisories illustrate why management and endpoint components need separate patch tracking.

**Questions and evidence to request.** Verify the licensed endpoint edition and Mac/Windows version inventory, ESET PROTECT hosting and administrator access, LiveGrid and sample-submission policy, data locations and retention, response and exclusion governance, SSO/MFA/audit logging, update channels, and the remediation evidence for CVE-2026-7483 and CVE-2026-10610 on affected Macs.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 2.** The publisher's linked advisories assign these CVE IDs in the 2026-06-10 through 2026-12-10 UTC publication window; checked 2026-12-10T15:40:12Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-7483](https://support.eset.com/en/ca8974-eset-customer-advisory-local-privilege-escalation-vulnerability-in-eset-security-applications-for-macos-fixed) | 2026-07-24 | An unauthenticated local XPC service path let a low-privileged macOS user write an arbitrary privileged file, potentially yielding root code execution on restart. [Vendor confirmation](https://support.eset.com/en/ca8974-eset-customer-advisory-local-privilege-escalation-vulnerability-in-eset-security-applications-for-macos-fixed) | 8.5 (v4.0, HIGH) |
| [CVE-2026-10610](https://support.eset.com/en/ca8977-eset-customer-advisory-local-privilege-escalation-vulnerability-in-eset-security-applications-for-macos-fixed) | 2026-07-24 | An ESET Uninstaller helper with root privileges accepted shell metacharacters in directory names, allowing local command injection and privilege escalation on macOS. [Vendor confirmation](https://support.eset.com/en/ca8977-eset-customer-advisory-local-privilege-escalation-vulnerability-in-eset-security-applications-for-macos-fixed) | 8.5 (v4.0, HIGH) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

- [ESET Customer Advisory: Local privilege escalation vulnerability in ESET security applications for macOS fixed (CVE-2026-7483)](https://support.eset.com/en/ca8974-eset-customer-advisory-local-privilege-escalation-vulnerability-in-eset-security-applications-for-macos-fixed) — 2026-07-24 UTC. First-party advisory explicitly names ESET Endpoint Security for macOS; fixed releases are version-specific.
- [ESET Customer Advisory: Local privilege escalation vulnerability in ESET security applications for macOS fixed (CVE-2026-10610)](https://support.eset.com/en/ca8977-eset-customer-advisory-local-privilege-escalation-vulnerability-in-eset-security-applications-for-macos-fixed) — 2026-07-24 UTC. First-party advisory describes the macOS Uninstaller helper flaw and affected ESET Endpoint Security versions.
