---
title: NANO Antivirus
slug: nano-antivirus
category: endpoint-security
summary: Windows antivirus with local service and UI components, license verification and online or offline signature
  updates.
vendor: NANO Security
website: https://nanoav.pro/en/index.html
updated: '2026-12-10'
updated_utc: '2026-12-10T16:25:09Z'
supported_os:
- name: Windows
  scope: Windows 10/11 and Windows Server 2019+; separate Pro license/features do not create a different agent card.
  source: https://nanoav.pro/en/support/system-requirements.html
  source_party: first-party
indicators:
  binaries:
  - value: nanosvc.exe
    role: Publisher-documented antivirus service that needs licensing/update network access.
    source: https://nanoav.pro/en/support/faq.html
    source_party: first-party
    detect: true
  - value: nanoav.exe
    role: Publisher-documented application process for licensing/update access.
    source: https://nanoav.pro/en/support/faq.html
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\nano antivirus\bin\
    role: Historical default directory observed in old sample; current 1.0.358.704 location unverified.
    source: https://www.herdprotect.com/nanosvc.exe-d962d29c6c2c2b97b4332c5dcf1adf97b3f5b6bb.aspx
    source_party: third-party
    detect: false
  domains:
  - value: service.nano-av.com
    role: Publisher-named licensing endpoint; correlate with nanosvc.exe or nanoav.exe and installed package.
    source: https://nanoav.pro/en/support/faq.html
    source_party: first-party
    detect: true
  - value: updates3.nanoav.ru
    role: Publisher-named definition update endpoint; DNS alone is not proof of an installation.
    source: https://nanoav.pro/en/support/faq.html
    source_party: first-party
    detect: true
  certificates: []
windows_process_path_guard: false
recent_research:
- title: 'CVE-2026-143812: nanokrn64.sys local denial of service'
  url: https://www.tenable.com/cve/CVE-2026-143812
  published_utc: '2026-12-03'
  scope_note: CNA-derived product record names one affected build and a local driver crash.
---

# NANO Antivirus

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NANO%20Antivirus). The recent product-named CVE has no independently confirmed current NVD CPE mapping; do not reuse a generic NANO Security identifier.


## Application brief

[NANO Antivirus](https://nanoav.pro/en/index.html) is a Windows antivirus with resident protection and online or offline definition updates. The [publisher download page](https://nanoav.pro/en/support/downloads.html) lists version 1.0.358.704 dated 10 June 2026, with online and full installers. The same publisher provides a Pro entitlement; the reviewed service/UI process names represent the application family rather than a license tier.

## Endpoint footprint

The [publisher FAQ](https://nanoav.pro/en/support/faq.html) explicitly names nanosvc.exe and nanoav.exe as processes requiring network access for license checks. These product-scoped names are valid presence leads, but their running state depends on startup and service health. An older C:\Program Files\nano antivirus\bin\ sample path is context only because the current installer location was not verified. Confirm installed build, service, driver, signature and protection status.

## Operating system support

The [current publisher requirements](https://nanoav.pro/en/support/system-requirements.html) list Windows 10/11 and Windows Server 2019 or later. No NANO Antivirus macOS or Linux desktop agent was established.

## Network telemetry

The [publisher FAQ](https://nanoav.pro/en/support/faq.html) names service.nano-av.com for licensing and updates3.nanoav.ru for updates; these are first-party destination leads, but neither a DNS hit nor an IP address alone proves installation. The FAQ also lists fixed IPs that may change; this card deliberately avoids treating them as durable indicators. Correlate hostname, process and installed package.

## Signing certificates

The publisher identifies NANO Security, but current 1.0.358.704 nanosvc.exe/nanoav.exe signature subjects and certificate chain were not verified. Do not use older NANO Security Ltd sample signatures as current pinning. Inspect Authenticode on the deployed binaries and driver.

## Company and iconography

[NANO Security’s about page](https://nanoav.pro/en/about/contacts.html) dates the team/company to 2009; [its English home page](https://nanoav.pro/en/index.html) explicitly calls it a Russian company. Current NANO artwork uses a green circular shield/letterform. Request the current contracting entity and sanctions/legal review as applicable to the organization’s policy.

## Analyst notes

CVE-2026-143812 is scoped to build 1.0.358.510; the June 2026 installer lists .704, but no vendor fix statement was verified. The CVE concerns a kernel driver, so check actual nanokrn64.sys version and advisory status rather than deriving exposure from the UI process.

## TPRM intake considerations

Potential risk includes kernel-driver code, privileged scanning and quarantine, update mirroring, sample transfer and license data. Request driver manifest and signing chain, current fix assessment for CVE-2026-143812, update endpoint controls, data location and retention, administrator roles, incident process and EDR compatibility.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T16:25:09Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-143812](https://nvd.nist.gov/vuln/detail/CVE-2026-143812) | 2026-12-03 | Local null-pointer dereference in nanokrn64.sys can deny service in NANO Antivirus 1.0.358.510. | 6.7 (v4.0, MEDIUM) |

## Threat intelligence and security research

- [CVE-2026-143812: nanokrn64.sys local denial of service](https://www.tenable.com/cve/CVE-2026-143812) — 2026-12-03; CNA-derived product record names one affected build and a local driver crash.

## Sources

- [NANO product and company origin](https://nanoav.pro/en/index.html) (First Party)
- [Current installer](https://nanoav.pro/en/support/downloads.html) (First Party)
- [Publisher executable/network FAQ](https://nanoav.pro/en/support/faq.html) (First Party)
- [Current OS requirements](https://nanoav.pro/en/support/system-requirements.html) (First Party)
- [Company founding](https://nanoav.pro/en/about/contacts.html) (First Party)
- [CVE-2026-143812 details](https://www.tenable.com/cve/CVE-2026-143812) (Third Party)
- [Historical sample directory](https://www.herdprotect.com/nanosvc.exe-d962d29c6c2c2b97b4332c5dcf1adf97b3f5b6bb.aspx) (Third Party)
