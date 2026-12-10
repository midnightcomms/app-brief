---
title: ClamXAV
slug: clamxav
category: endpoint-security
summary: Mac antivirus scanner with on-demand and background protection, subscription updates and optional command-line scanning.
vendor: Canimaan Software Ltd
website: https://www.clamxav.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:03:37Z'
supported_os:
- name: macOS
  scope: ClamXAV 3.x Mac app, including 3.11.1; no Windows or Linux ClamXAV package.
  source: https://www.clamxav.com/documentation/support/quick-start/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
windows_process_path_guard: false
recent_research:
- title: 'CVE-2026-105773: ClamXAV privileged helper local privilege escalation'
  url: https://nvd.nist.gov/vuln/detail/CVE-2026-105773
  published_utc: '2026-10-05'
  scope_note: CISA CNA product-specific advisory; versions before 3.11.1 affected.
- title: SE Labs macOS Home Anti-Malware report includes ClamXAV
  url: https://selabs.uk/reports/security-evaluation-test-report-macos-home-anti-malware-2026-08/
  published_utc: '2026-09-22'
  scope_note: Independent targeted-attack test; assess its methodology and results separately from installer presence.
platform_indicators:
  macOS:
    processes:
    - value: XAV
      role: Publisher-documented command-line scanner; observed only when invoked, so idle installs may not match.
      source: https://www.clamxav.com/documentation/business/xav-cli-tool/
      source_party: first-party
      detect: true
    paths:
    - value: /Applications/ClamXAV.app/Contents/MacOS/XAV
      role: Exact publisher-documented macOS app-contained scanner executable.
      source: https://www.clamxav.com/documentation/business/xav-cli-tool/
      source_party: first-party
      detect: true
---

# ClamXAV

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ClamXAV). The October 2026 product CVE names ClamXAV directly, but NVD had not enriched an exact CPE at review time. Do not map general ClamAV CPEs onto this Mac application.

## Application brief

[ClamXAV’s documentation](https://www.clamxav.com/documentation/support/quick-start/) describes a Mac app that installs via package and can scan on demand or provide background monitoring. Its version history shows 3.11.1 in September 2026. The [SE Labs 2026 macOS assessment](https://selabs.uk/reports/security-evaluation-test-report-macos-home-anti-malware-2026-08/) included ClamXAV in targeted-attack testing; independent efficacy findings should be evaluated alongside local version and feature state.

## Endpoint footprint

The [publisher XAV command-line guide](https://www.clamxav.com/documentation/business/xav-cli-tool/) documents XAV at /Applications/ClamXAV.app/Contents/MacOS/XAV. XAV is invoked for command-line tasks; a process query can miss idle installations, while a file/path inventory can find the installed scanner. A historical Mac crash report lists a separate ClamXAV GUI process, but this was not promoted to current detection without version confirmation. Check package receipt, installed app, helper, version and background-protection status.

## Operating system support

The [publisher quick-start](https://www.clamxav.com/documentation/support/quick-start/) scopes the installed product to macOS. The underlying ClamAV engine is a separate open-source project with broader OS support; a ClamAV finding does not establish ClamXAV on Windows or Linux.

## Network telemetry

Database updates, license activation and optional diagnostic submissions may reach publisher services. The [version history](https://www.clamxav.com/version-history/) documents diagnostics from the XAV tool, but no stable hostname was established as unique to an installed ClamXAV agent. Join network events with app/process/receipt evidence.

## Signing certificates

A historical Mac crash report exposes a Canimaan Software team ID, but no current 3.11.1 Developer ID certificate subject or hash was verified. The publisher name is Canimaan Software Ltd; capture current codesign and notarization details from the installed app and privileged helper before trust decisions.

## Company and iconography

[Canimaan’s about page](https://www.clamxav.com/about-us/) identifies an independent company in Edinburgh, Scotland; [its anniversary account](https://www.clamxav.com/news/2024/clamxav-20th-anniversary/) dates ClamXAV to 2004. The company’s current app branding uses a stylized X/check motif; the vendor says The Iconfactory redesigned its UI. Confirm the present license entity and support/data locations during intake.

## Analyst notes

CVE-2026-105773 is a local privileged-helper issue in versions 3.3 through 3.11; version 3.11.1 is fixed per the CISA CNA record. The XAV process hunt identifies command-line scanner use, not every installation or every background protection state. Do not merge ClamXAV with standalone ClamAV.

## TPRM intake considerations

Potential risk includes Full Disk Access, privileged helper execution, quarantine/repair, scan content and malware sample exposure. Request helper version and update status for CVE-2026-105773, Developer ID and notarization evidence, background daemon manifest, database-update endpoints, diagnostic/samples policy, retention, admin roles, incident notice and managed Mac EDR coexistence.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T16:03:37Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-105773](https://nvd.nist.gov/vuln/detail/CVE-2026-105773) | 2026-10-05 | Local privilege escalation in the ClamXAV privileged helper via race condition and insufficient file validation; versions 3.3 through 3.11 affected, fixed in 3.11.1. | 7.3 (v4.0, HIGH) |

## Threat intelligence and security research

- [CVE-2026-105773: ClamXAV privileged helper local privilege escalation](https://nvd.nist.gov/vuln/detail/CVE-2026-105773) — 2026-10-05; CISA CNA product-specific advisory; versions before 3.11.1 affected.
- [SE Labs macOS Home Anti-Malware report includes ClamXAV](https://selabs.uk/reports/security-evaluation-test-report-macos-home-anti-malware-2026-08/) — 2026-09-22; Independent targeted-attack test; assess its methodology and results separately from installer presence.

## Sources

- [ClamXAV quick-start and current installer](https://www.clamxav.com/documentation/support/quick-start/) (First Party)
- [ClamXAV XAV scanner path](https://www.clamxav.com/documentation/business/xav-cli-tool/) (First Party)
- [ClamXAV version history](https://www.clamxav.com/version-history/) (First Party)
- [CISA CNA CVE via NVD](https://nvd.nist.gov/vuln/detail/CVE-2026-105773) (Third Party)
- [SE Labs 2026 macOS report](https://selabs.uk/reports/security-evaluation-test-report-macos-home-anti-malware-2026-08/) (Third Party)
- [Canimaan company identity](https://www.clamxav.com/about-us/) (First Party)
- [ClamXAV twentieth anniversary](https://www.clamxav.com/news/2024/clamxav-20th-anniversary/) (First Party)
