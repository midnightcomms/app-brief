---
title: Sunlogin / AweSun
slug: sunlogin
vendor: Shanghai Beirui Information Technology Co., Ltd.
website: https://sunlogin.oray.com/
summary: Oray/AweRay remote control product family for attended and unattended desktop access.
category: rmm
supported_os:
- name: Windows
  scope: Sunlogin Windows client and service; AweSun-branded regional client also exists.
  source: https://sunlogin.oray.com/download/
  source_party: first-party
- name: macOS
  scope: Vendor macOS download; current Mac process/path not verified.
  source: https://sunlogin.oray.com/download/
  source_party: first-party
- name: Linux
  scope: Vendor Linux package `sunloginclient`; current runtime process/path not verified.
  source: https://sunlogin.oray.com/download/linux/
  source_party: first-party
indicators:
  binaries:
  - value: OrayRemoteShell.exe
    role: Sunlogin Windows shell component observed by LOLRMM
    source: https://lolrmm.io/tools/sunlogin/
    source_party: third-party
  - value: OrayRemoteService.exe
    role: Sunlogin Windows service component observed by LOLRMM
    source: https://lolrmm.io/tools/sunlogin/
    source_party: third-party
  - value: sunlogin_client.exe
    role: Windows installer name documented by vendor
    source: https://sunlogin.oray.com/news/38519.html
    source_party: first-party
    detect: false
  - value: AweSun.exe
    role: AweSun Windows client observed by independent Surveyor definition
    source: https://github.com/redcanaryco/surveyor/blob/master/definitions/remote-admin.json
    source_party: third-party
  - value: aweray_remote.exe
    role: AweRay remote component, observed sample name; validate exact edition
    source: https://lolrmm.io/tools/aweray/
    source_party: third-party
    detect: false
  paths: []
  domains:
  - value: client.oray.net
    role: Sunlogin client host reported by LOLRMM; regional/edition scope
    source: https://lolrmm.io/tools/sunlogin/
    source_party: third-party
    detect: false
  - value: sunlogin.oray.com
    role: Public product/download site, context only
    source: https://lolrmm.io/tools/sunlogin/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Sunlogin%20/%20AweSun
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:42:39Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:49:56Z'
platform_indicators:
  macOS:
    processes: []
    paths: []
  Linux:
    processes: []
    paths: []
---

# Sunlogin / AweSun

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Sunlogin%20/%20AweSun). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

Sunlogin is the Oray remote-control client, sold internationally under AweSun/AweRay branding. AweRay’s support center places the product at its `sunlogin.html` path and labels the area AweSun. The product family supports access-code assistance and enrolled unattended hosts; regional clients and package names must be treated as edition-scoped.

## Endpoint footprint

LOLRMM’s SunLogin record lists `OrayRemoteShell.exe`, `OrayRemoteService.exe` and wildcard Sunlogin filenames. Red Canary Surveyor independently lists an `AweSun.exe` Windows client, while the vendor documents a `sunlogin_client.exe` installer. Only exact observed executable names are promoted; the wildcard and edition-specific AweRay name remain context. The vendor documents Linux `sunloginclient` packaging but not a verified runtime executable path.

The supported macOS edition has no verified process name or executable path in the reviewed sources, so the Mac hunt is left ungenerated.

## Operating system support

- **Windows:** Sunlogin Windows client and service; AweSun-branded regional client also exists. ([source](https://sunlogin.oray.com/download/), First party).
- **macOS:** Vendor macOS download; current Mac process/path not verified. ([source](https://sunlogin.oray.com/download/), First party).
- **Linux:** Vendor Linux package `sunloginclient`; current runtime process/path not verified. ([source](https://sunlogin.oray.com/download/linux/), First party).

## Network telemetry

LOLRMM lists `client.oray.net` as a possible client-side host, but it is shared Oray infrastructure and current Sunlogin edition scope was not corroborated. Both it and the public `sunlogin.oray.com` product site are context only; neither should trigger an installation finding on its own.

## Signing certificates

LOLRMM’s Sunlogin Windows sample names 上海贝锐信息科技股份有限公司 as signer, while Surveyor’s AweSun Windows definition names AWERAY PTE. LTD. These are distinct regional/edition signing identities, not interchangeable certificates; verify local leaf signatures.

## Company and iconography

Oray/Beirui’s own company coverage says it began in 2006 in China. The Chinese Sunlogin sunflower mark and AweSun international branding are related but can differ by region. The exact legal operator and signer should be recorded from the installed edition.

## Analyst notes

Correlate Windows service/process, signer region, account enrollment and actual remote sessions. Do not split the same product family into duplicate cards because the Chinese and international names differ. Confirm whether a given endpoint is a host or control client.

## TPRM intake considerations

Request regional corporate entity and processing locations, attended/unattended policy, local consent, technician MFA, device binding, file-transfer and clipboard controls, session recording, log export, update signatures, cross-border data handling and host removal controls.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:42:39Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://sunlogin.oray.com/) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/aweray/) (Third party)
- [Product or indicator evidence](https://service.aweray.com/en/product/sunlogin.html) (First party)
- [Product or indicator evidence](https://sunlogin.oray.com/news/36729.html) (First party)
- [Product or indicator evidence](https://github.com/redcanaryco/surveyor/blob/master/definitions/remote-admin.json) (Third party)
- [Product or indicator evidence](https://sunlogin.oray.com/download/) (First party)
- [Product or indicator evidence](https://sunlogin.oray.com/download/linux/) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/sunlogin/) (Third party)
- [Product or indicator evidence](https://sunlogin.oray.com/news/38519.html) (First party)
- [LOLRMM Sunlogin / AweSun record](https://lolrmm.io/tools/sunlogin/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
