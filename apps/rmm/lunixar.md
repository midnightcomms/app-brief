---
title: Lunixar
slug: lunixar
vendor: Lunixar SAS de CV
website: https://lunixar.com/en/
summary: Mexican RMM platform with enrolled agent, remote access, scripts, inventory and alerts.
category: rmm
supported_os:
- name: Windows
  scope: Product-specific Windows agent and remote-control binaries in LOLRMM research.
  source: https://lolrmm.io/tools/lunixar/
  source_party: third-party
indicators:
  binaries:
  - value: Lunixar.exe
    role: Main Windows RMM service image.
    source: https://lolrmm.io/tools/lunixar/
    source_party: third-party
  - value: LunixarRemote.exe
    role: Remote-session component.
    source: https://lolrmm.io/tools/lunixar/
    source_party: third-party
  - value: LunixarUpdater.exe
    role: Agent update component.
    source: https://lolrmm.io/tools/lunixar/
    source_party: third-party
  paths:
  - value: C:\Program Files\Lunixar\Lunixar.exe
    role: Windows service ImagePath in static research.
    source: https://lolrmm.io/tools/lunixar/
    source_party: third-party
  - value: C:\Program Files\Lunixar\LunixarRemote.exe
    role: Remote-session image in package.
    source: https://lolrmm.io/tools/lunixar/
    source_party: third-party
  - value: C:\Program Files\Lunixar\LunixarUpdater.exe
    role: Updater in package.
    source: https://lolrmm.io/tools/lunixar/
    source_party: third-party
  domains:
  - value: socket.lunixar.com
    role: Reported Lunixar agent socket service host; correlate with agent process.
    source: https://lolrmm.io/tools/lunixar/
    source_party: third-party
  certificates: []
windows_process_path_guard: true
recent_research:
- title: 'Lunixar Is Legitimate RMM Software: Use It Only With Authorization'
  url: https://lunixar.com/en/blog/legitimate-rmm-authorized-use-abuse-prevention/
  published_utc: '2026-07-20'
  scope_note: Vendor security guidance discusses authorization and abuse-prevention controls; it does
    not establish a product compromise.
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# Lunixar

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=lunixar). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

Lunixar is a Mexican RMM service for MSPs and IT teams. It combines browser/desktop remote access, script dispatch, patching, software inventory, service/process management and alerting. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

LOLRMM reports `LunixarRMM` Windows service with `C:\Program Files\Lunixar\Lunixar.exe`; the same package includes `LunixarRemote.exe` and `LunixarUpdater.exe`. The vendor’s current FAQ also discusses Linux installation, but no product-specific Linux resident process/path was verified, so this brief’s detection scope remains Windows.

## Operating system support

Windows: Product-specific Windows agent and remote-control binaries in LOLRMM research.

## Network telemetry

Static research lists `app.lunixar.com`, `socket.lunixar.com` and `downloads.lunixar.com` among known hosts. Only `socket.lunixar.com` is treated as a service channel candidate; correlate TLS/DNS with the installed agent and tenant before treating a connection as active enrollment.

## Signing certificates

The vendor says current installers are EV-signed and cannot be renamed from its console. No leaf fingerprint or verified current agent signer was available for reusable certificate hunting; inspect the local installed image.

## Company and iconography

The vendor’s legal terms identify Lunixar SAS de CV, and the company page identifies it as a Mexican RMM business. A third-party startup profile dates its private product beta to May 2025; that is a product milestone, not corporate incorporation. Its official site features a purple/blue stylized Lunixar mark and dashboard visual.

## Analyst notes

LOLRMM documents historical disguised installer names in abuse cases, while the vendor describes a later control that prevents renaming generated installers. These old lure names are not expected current process names. Validate installer token, tenant and script activity.

## TPRM intake considerations

Request installer token expiry and usage limit, controlled distribution, tenant RBAC/MFA, remote execution restrictions, audit exports, device grouping, data handling, incident notice, agent signature policy and revocation/offboarding.

**Intake evidence requests**

- Show installer-token expiry, usage limit and tenant binding for a sample deployment.
- Provide MFA/RBAC and execution-policy evidence for scripts and remote sessions.
- Where are endpoint telemetry and audit trails stored, and how long are they retained?
- How are stolen installers revoked and enrolled agents removed?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Lunixar Is Legitimate RMM Software: Use It Only With Authorization](https://lunixar.com/en/blog/legitimate-rmm-authorized-use-abuse-prevention/) — Vendor security guidance discusses authorization and abuse-prevention controls; it does not establish a product compromise.

## Credits and sources

- [LOLRMM Lunixar package research](https://lolrmm.io/tools/lunixar/) (Third Party)
- [Lunixar company](https://lunixar.com/sobre-lunixar/) (First Party)
- [Lunixar beta profile](https://startupslatam.com/startup/lunixar-sas-de-cv/) (Third Party)
- [Lunixar authorization guidance](https://lunixar.com/en/blog/legitimate-rmm-authorized-use-abuse-prevention/) (First Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
