---
title: O&O Syspectr
slug: syspectr
vendor: O&O Software GmbH
website: https://www.syspectr.com/en/
summary: Windows RMM agent for inventory, security monitoring, updates and remote administration.
category: rmm
supported_os:
- name: Windows
  scope: Windows desktop and server only; vendor explicitly excludes Mac and Linux.
  source: https://www.syspectr.com/en/faq
  source_party: first-party
indicators:
  binaries:
  - value: oosyspectr.exe
    role: Windows agent image recorded by LOLRMM
    source: https://lolrmm.io/tools/syspectr/
    source_party: third-party
  - value: syspectr.exe
    role: Windows component recorded by LOLRMM
    source: https://lolrmm.io/tools/syspectr/
    source_party: third-party
  - value: oolocker.exe
    role: Related Windows component recorded by LOLRMM; verify install role
    source: https://lolrmm.io/tools/syspectr/
    source_party: third-party
    detect: false
  paths: []
  domains:
  - value: syspectr.com
    role: Agent and web-console domain family; context only without process tie
    source: https://lolrmm.io/tools/syspectr/
    source_party: third-party
    detect: false
  - value: everywhere.laplink.com
    role: Laplink Everywhere edition website and documentation; not agent-exclusive
    source: https://everywhere.laplink.com/docs
    source_party: first-party
    detect: false
  - value: atled.syspectr.com
    role: Historically listed shared Syspectr/Laplink endpoint; current role unverified
    source: https://lolrmm.io/tools/laplink-everywhere/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=O%26O%20Syspectr
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:42:29Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:49:56Z'
---

# O&O Syspectr

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=O%26O%20Syspectr). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

O&O Syspectr installs a Windows client and provides cloud management of software/hardware inventory, Defender and update state, Remote Desktop and Remote PowerShell. Premium and Enterprise editions add remote administrative capability; the vendor FAQ expressly says macOS and Linux are unsupported. Laplink Everywhere is a separately branded edition: Laplink's EULA explicitly calls it a rebranded O&O Software product, and its documentation retains Syspectr references.

## Endpoint footprint

LOLRMM records `oosyspectr.exe`, `syspectr.exe` and `oolocker.exe` from Windows installations; the role of the locker component needs local verification. The vendor installation guide requires an administrator and current 64-bit Windows and provides personalized MSI deployment for managed fleets. Laplink's edition also uses an MSI, but no current edition-specific executable or absolute program directory was verified. Historical Laplink Everywhere filenames in LOLRMM may describe a different, older Laplink product, so they are not promoted to this card's detections.

## Operating system support

- **Windows:** Windows desktop and server only; vendor explicitly excludes Mac and Linux. ([source](https://www.syspectr.com/en/faq), First party).

## Network telemetry

The vendor installation guide requires outbound TCP 443 and describes browser-based management. LOLRMM lists the `syspectr.com` family but does not distinguish agent relay from login traffic. The Laplink edition's `everywhere.laplink.com` website and historically listed `atled.syspectr.com` are context only; a current edition-specific agent host was not corroborated.

## Signing certificates

A current product-specific signer or leaf certificate was not established from the reviewed release. Verify the installed client publisher against O&O Software GmbH before allowing or suppressing it.

## Company and iconography

O&O Software GmbH says it was founded in Berlin in 1997. Its official blue O&O logo and Syspectr product mark are visible on company and product pages; the 1997 date is the company date, not Syspectr first release. Laplink Everywhere uses Laplink's distinct branding and is licensed by Laplink Software, Inc. in the United States; that does not change the underlying O&O lineage.

## Analyst notes

A managed endpoint may expose remote shell and desktop capabilities. Review initial MSI deployment, account/tenant ownership, remote PowerShell sessions, Defender policy changes and maintenance windows. A Syspectr web visit is not proof that the agent is installed.

## TPRM intake considerations

Request privileged role design, MFA, recovery access, PowerShell command audit, remote desktop consent, Defender/update change approval, agent signing/update chain, tenant export/retention, data center location and customer offboarding procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:42:29Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://www.syspectr.com/en/) (First party)
- [Product or indicator evidence](https://docs.syspectr.com/en/installation/) (First party)
- [Product or indicator evidence](https://docs.syspectr.com/en/overview/) (First party)
- [Product or indicator evidence](https://www.oo-software.com/en/company) (First party)
- [Laplink Everywhere EULA: rebranded O&O product](https://dl.laplink.com/documentation/pdf/Laplink_Everywhere_EULA.pdf#page=6) (First party; edition identity)
- [Laplink Everywhere documentation](https://everywhere.laplink.com/docs) (First party; Windows scope and inherited Syspectr references)
- [LOLRMM Laplink Everywhere record](https://lolrmm.io/tools/laplink-everywhere/) (Third party; historical indicators not promoted)
- [Product or indicator evidence](https://www.syspectr.com/en/faq) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/syspectr/) (Third party)
- [LOLRMM O&O Syspectr record](https://lolrmm.io/tools/syspectr/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
