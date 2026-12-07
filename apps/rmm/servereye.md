---
title: servereye
slug: servereye
vendor: servereye GmbH
website: https://www.servereye.de/
summary: German RMM platform with endpoint monitoring, patching and integrated remote support.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:02:37Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=servereye
  scope_note: An exact product CPE mapping was not established during this review. The NVD API was inaccessible
    from this environment; this is not a claim that no product CVEs exist.
cve_snapshot:
  cves: []
  checked_utc: '2026-12-07T17:02:37Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
supported_os:
- name: Windows
  scope: OCC Connector and Sensorhub Windows services; Filedepot component documented by vendor.
  source: https://servereye.freshdesk.com/support/solutions/articles/14000051431-servereye-filedepot-dokumentation
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: ServerEye.Filedepot.exe
    role: Vendor-documented OCC Connector Filedepot component; feature-specific, not every agent.
    source: https://servereye.freshdesk.com/support/solutions/articles/14000051431-servereye-filedepot-dokumentation
    source_party: first-party
  - value: ServiceProxyLocalSys.exe
    role: LOLRMM-reported sampled component; exact current role unverified.
    source: https://lolrmm.io/tools/servereye/
    source_party: third-party
    detect: false
  paths:
  - value: C:\ProgramData\ServerEye3\filedepot\
    role: Vendor-documented Filedepot cache, not a unique installed executable folder.
    source: https://servereye.freshdesk.com/support/solutions/articles/14000051431-servereye-filedepot-dokumentation
    source_party: first-party
    detect: false
  - value: C:\Program Files (x86)\Server-Eye\tools\toolkit\
    role: Vendor support toolkit example path; not every endpoint.
    source: https://servereye.freshdesk.com/support/solutions/articles/14000045421-anleitung-automatische-hotfix-installation-mit-dem-servereye-toolkit
    source_party: first-party
    detect: false
  domains:
  - value: servereye.de
    role: Publisher site; cloud service hostname not established here.
    source: https://www.servereye.de/
    source_party: first-party
    detect: false
  certificates: []
---

# servereye

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=servereye). An exact product CPE mapping was not established during this review. The NVD API was inaccessible from this environment; this is not a claim that no product CVEs exist.

## Application brief

servereye is a German RMM platform for MSPs, combining sensor-based monitoring, patch management, remote PowerShell and pcvisit remote support integration. Its endpoint architecture has multiple components rather than one universal process. The vendor Filedepot documentation names a binary inside an OCC Connector deployment; detection of this component represents a feature-specific footprint.

## Endpoint footprint

The Filedepot documentation identifies `ServerEye.Filedepot.exe`, a versioned `Service` subdirectory and `C:\ProgramData\ServerEye3\filedepot\` cache. The toolkit support article shows a `C:\Program Files (x86)\Server-Eye\tools\toolkit\` deployment. Neither folder alone proves a live sensor or remote session. The product-specific Windows process list remains incomplete because first-party sources did not enumerate every OCC Connector and Sensorhub image. macOS/Linux endpoint agents were not established.

## Operating system support

- **Windows:** OCC Connector and Sensorhub Windows services; Filedepot component documented by vendor. ([source](https://servereye.freshdesk.com/support/solutions/articles/14000051431-servereye-filedepot-dokumentation), first party).

## Network telemetry

The OCC Connector communicates with servereye control services and can service internal Filedepot requests; the cited Filedepot guide documents port 8000 within the local component workflow. No single public agent hostname was verified. Pair service and process events with tenant-specific OCC endpoints and approved pcvisit integration rather than broad publisher-domain traffic.

## Signing certificates

A current `ServerEye.Filedepot.exe` signing subject or certificate chain was not established. Check the signed publisher of the installed OCC Connector package and any bundled pcvisit component independently.

## Company and iconography

servereye GmbH is based in Germany. The vendor dates the servereye product name and version 1.0 to 2004 and markets it as German-made RMM. Its identity appears with lowercase servereye branding; integrated pcvisit support can show separate iconography.

## Analyst notes

A Filedepot hit alone is not equivalent to an enrolled sensor on every workstation. Inventory Windows services `Server-Eye OCC Connector`, `Server-Eye Sensorhub` and `Server-Eye Emergency Recovery`, then confirm service binary paths and tenant connection logs on a known-good host.

## TPRM intake considerations

Ask for OCC tenant location, data residency, subprocessors, sensor collection scope, remote PowerShell authorization, pcvisit session consent, privileged credentials, patch approval, anti-ransom policy, log retention/export and incident response commitments. Verify how Filedepot distributes files and signs updates.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:02:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research article published in the past six months was verified in this review. This does not establish absence of abuse.

## Sources and credits

- [Product or indicator evidence](https://lolrmm.io/tools/servereye/) (third party)
- [Product or indicator evidence](https://servereye.freshdesk.com/support/solutions/articles/14000045421-anleitung-automatische-hotfix-installation-mit-dem-servereye-toolkit) (first party)
- [Product or indicator evidence](https://servereye.freshdesk.com/support/solutions/articles/14000051431-servereye-filedepot-dokumentation) (first party)
- [Product or indicator evidence](https://www.servereye.de/) (first party)
- [Product or indicator evidence](https://www.servereye.de/impressum/) (first party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
