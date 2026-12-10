---
title: PotomacSoft TeleDesktop
slug: teledesktop
vendor: PotomacSoft Inc.
website: https://web.archive.org/web/20070501000000/http://potomacsoft.com/
summary: Historical Windows remote-desktop host and client with a TeleDesktop service and PotomacSoft installation folder.
category: rmm
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Historical TeleDesktop 5.x host and client; current vendor support and distribution are unverified.
  source: https://potomacsoft-teledesktop.updatestar.com/it/technical
  source_party: third-party
indicators:
  binaries:
  - value: ptdskhost.exe
    role: Windows TeleDesktop host program observed in the PotomacSoft product folder.
    source: https://www.processlibrary.com/ja/directory/files/ptdskhost/463640/
    source_party: third-party
  - value: ptdsksrv.exe
    role: Historical Windows TeleDesktop Service image in an independent service log.
    source: https://www.geekstogo.com/forum/topic/147474-annoying-ads-hkt-log/
    source_party: third-party
  - value: pstlaunch.exe
    role: Windows TeleDesktop launcher observed in version 5.1.1; generic name requires folder corroboration.
    source: https://processchecker.com/file/pstlaunch.exe.html
    source_party: third-party
    detect: false
  - value: ptdskclient.exe
    role: Source-listed Windows client name, not independently matched to a specific package version.
    source: https://lolrmm.io/tools/teledesktop/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\PotomacSoft\TeleDesktop\
    role: Observed Windows 5.x installation folder for the launcher, host, and service.
    source: https://processchecker.com/file/pstlaunch.exe.html
    source_party: third-party
  domains:
  - value: tele-desk.com
    role: Source-listed historical domain not independently tied to a specific host build or current operator.
    source: https://lolrmm.io/tools/teledesktop/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PotomacSoft%20TeleDesktop
  scope_note: No exact NVD CPE for the historical TeleDesktop host/client was verified.
cve_snapshot:
  checked_utc: '2026-12-10T13:09:02Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# PotomacSoft TeleDesktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PotomacSoft%20TeleDesktop). No exact TeleDesktop host/client CPE was verified.

## Application brief

PotomacSoft TeleDesktop was a Windows remote-control product with separate host and client components. A [historical product listing](https://potomacsoft-teledesktop.updatestar.com/it/technical) identifies a commercial Windows 5.0 release; independent [file metadata](https://processchecker.com/file/pstlaunch.exe.html) ties version 5.1.1 launcher output to `PotomacSoft Inc.` and the TeleDesktop directory. The vendor's former website is unavailable, so supported lifecycle, licensing, and current distribution remain unverified. This brief is for legacy artifact triage.

## Endpoint footprint

The observed `C:\Program Files\PotomacSoft\TeleDesktop\` directory contained a [5.1.1 `pstlaunch.exe` launcher](https://processchecker.com/file/pstlaunch.exe.html) and a [TeleDesktop `ptdskhost.exe` host](https://www.processlibrary.com/ja/directory/files/ptdskhost/463640/). A [historical Windows service log](https://www.geekstogo.com/forum/topic/147474-annoying-ads-hkt-log/) names `ptdsksrv.exe` as `TeleDesktop Service (PTDSKTService)` in that folder. These names support a Windows host and operator-client installation, but they do not show a current supported build. `ptdskclient.exe` is listed only by the [LOLRMM lead](https://lolrmm.io/tools/teledesktop/) and remains context-only pending independent package evidence. No macOS or Linux package was verified.

## Operating system support

- **Windows:** Historical version 5.x remote desktop host/client ([product listing](https://potomacsoft-teledesktop.updatestar.com/it/technical); third party).

## Network telemetry

Remote control implies a connection between client and host, but an exact protocol, default port, relay, or active domain was not independently established. The source-listed `tele-desk.com` domain is not a detector; its present ownership and relationship to version 5.x were not verified. Correlate any observed connection with the exact PotomacSoft process path and approved remote-access inventory.

## Signing certificates

The file catalog reports `PotomacSoft Inc.` as file metadata for `pstlaunch.exe`, which does not authenticate an Authenticode signature. The exact signer and certificate for the host, service, and client are **not established**.

## Company and iconography

The product's observed file metadata names **PotomacSoft Inc.** as developer; a reliable founding year and country of incorporation were not established from product-scoped records. Historical product listings carry the PotomacSoft TeleDesktop label. The old vendor website no longer provides a current company profile or logo license, so no graphic is reproduced here.

## Analyst notes

Use the host/service names with the TeleDesktop folder and version metadata. A generic launcher name or the old domain alone is insufficient. Check the installed package, service configuration, signer, execution time, and remote destination before concluding that a remote session occurred.

## TPRM intake considerations

No current supported TeleDesktop release or vendor contact was established. A new intake would need a signed installer, supported-version policy, vulnerability response process, documented remote-session approval and logging, encryption details, service permissions, and data-handling terms. A legacy deployment should be inventoried and removed or replaced under the organization's remote-access standard.

**Intake evidence requests**

- Supply exact installer, version, signer, hash, vendor legal entity, and current support commitment.
- Document host-service privileges, technician authentication, session consent, and access revocation.
- Show network ports, encryption, audit records, and file-transfer or clipboard controls.
- Provide endpoint and service removal evidence during offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:09:02Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security-research article published in the preceding six months was independently verified.

## Sources and credits

- [PotomacSoft TeleDesktop 5.0 listing](https://potomacsoft-teledesktop.updatestar.com/it/technical) (Third party)
- [TeleDesktop launcher file metadata and path](https://processchecker.com/file/pstlaunch.exe.html) (Third party)
- [Host executable file catalog](https://www.processlibrary.com/ja/directory/files/ptdskhost/463640/) (Third party)
- [Historical service log](https://www.geekstogo.com/forum/topic/147474-annoying-ads-hkt-log/) (Third party)
- [LOLRMM source lead](https://lolrmm.io/tools/teledesktop/) (Third party; source-list context)
