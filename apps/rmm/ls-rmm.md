---
title: LS RMM
slug: ls-rmm
vendor: Logistical Software LTD
website: https://www.logistical-software.co.uk/
summary: Legacy Windows RMM with management application and service worker for inventory and remote requests.
category: rmm
supported_os:
- name: Windows
  scope: Windows management application and LSRMMWorker service from historical static analysis.
  source: https://lolrmm.io/tools/ls-rmm/
  source_party: third-party
indicators:
  binaries:
  - value: LS RMM.exe
    role: Legacy Windows management application from inspected package.
    source: https://lolrmm.io/tools/ls-rmm/
    source_party: third-party
  - value: LS RMM Worker.exe
    role: Windows worker service image from inspected package.
    source: https://lolrmm.io/tools/ls-rmm/
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\LS RMM\LS RMM.exe
    role: Historical installed application path.
    source: https://lolrmm.io/tools/ls-rmm/
    source_party: third-party
  - value: C:\Program Files (x86)\LS RMM\LS RMM Worker.exe
    role: Historical LSRMMWorker service image path.
    source: https://lolrmm.io/tools/ls-rmm/
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# LS RMM

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LS%20RMM). The reviewed package is a historical LS RMM product; no current exact CPE mapping or active release lifecycle was verified. This does not assert zero vulnerabilities.

## Application brief

LS RMM is a legacy Windows remote monitoring and management product. A .NET management application and worker service implement endpoint and Windows Update inventory, scheduled screenshot capture, update retrieval and remote-request handling. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

LOLRMM decompiled the historical package and found `LS RMM.exe` plus `LS RMM Worker.exe` in `C:\Program Files (x86)\LS RMM\`. The worker is installed as service `LSRMMWorker`; the product also stores configuration at `HKLM\SOFTWARE\LS RMM`. This evidence does not prove current distribution or operation. Only the historical image/path pair is used for presence hunting.

## Operating system support

Windows: Windows management application and LSRMMWorker service from historical static analysis.

## Network telemetry

Static code contains historical `www.logistical-software.co.uk` and `webserv.logistical-software.co.uk` hosts, but their current reachability or runtime use was not verified. They are context for old installations, not active network detection indicators.

## Signing certificates

No sample-specific Authenticode signer or certificate was established in the historical analysis. The legal company identity must not be interpreted as the signer on an installed file.

## Company and iconography

The UK Companies House registry records Logistical Software LTD incorporation on 22 October 2014 in England. Its current website has a logistics software visual identity. No current LS RMM product page was found, so this brief treats the product as a historical lineage rather than an active offering.

## Analyst notes

A finding should trigger validation of file version, service creation date, install source and whether the legacy server is still reachable. Do not infer maliciousness from an old executable or an embedded domain string alone.

## TPRM intake considerations

Request a legacy support owner, current server operator, worker privileges, screenshot/data retention, remote-request authorization, patch/update source, retirement status, and complete uninstall or migration evidence.

**Intake evidence requests**

- Who currently operates the historical LS RMM server and LSRMMWorker service?
- What was the authorized screenshot capture and remote-request scope?
- Provide surviving audit records, data retention and legacy patch/update provenance.
- Show migration or retirement evidence and complete worker removal steps.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Credits and sources

- [LOLRMM LS RMM static analysis](https://lolrmm.io/tools/ls-rmm/) (Third Party)
- [UK Companies House record](https://find-and-update.company-information.service.gov.uk/company/09275569) (Third Party)
- [Logistical Software site](https://www.logistical-software.co.uk/) (First Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
