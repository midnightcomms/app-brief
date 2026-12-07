---
title: N-able Take Control
slug: n-able-take-control
summary: N-able remote-support agent spanning standalone and integrated RMM deployments; formerly BeAnywhere.
vendor: N-able Technologies Ltd
website: https://www.n-able.com/products/take-control
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:44:48Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=N-able%20Take%20Control
  scope_note: An exact product CPE mapping was not established during this review. The public API was rate limited;
    this is not a claim that no CPE or CVEs exist.
cve_snapshot:
  checked_utc: '2026-12-07T13:44:48Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
supported_os:
- name: Windows
  scope: Persistent or attended Take Control Agent; the exact folder below is documented for the N-central integration.
  source: https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm
  source_party: first-party
- name: macOS
  scope: Take Control Agent or applet with local privacy approvals.
  source: https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-mac-mojave.htm
  source_party: first-party
- name: Linux
  scope: Standalone Take Control Linux Agent distributed as RPM or DEB; Wayland screen sessions require user consent.
  source: https://documentation.n-able.com/takecontrol/userguide/Content/Install-Linux-Agent.htm
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: BASupSrvc.exe
    role: Continuously running Windows remote-session and infrastructure service.
    source: https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm
    source_party: first-party
  - value: BASupSrvcUpdater.exe
    role: Windows update watchdog for the remote service.
    source: https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm
    source_party: first-party
  - value: BASupSrvcCnfg.exe
    role: Per-user Windows chat and approval UI.
    source: https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm
    source_party: first-party
  - value: BASupTSHelper.exe
    role: Elevated Windows screen-capture helper during a session.
    source: https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\BeAnywhere Support Express\GetSupportService_N-Central
    role: N-central integrated Take Control agent directory.
    source: https://documentation.n-able.com/N-central/userguide/Content/AVDefender/AVDefender_GlobalExclusions.htm
    source_party: first-party
  - value: C:\ProgramData\GetSupportService_LOGICnow\Logs
    role: N-sight agent log root; edition-specific context.
    source: https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-logs.htm
    source_party: first-party
    detect: false
  domains:
  - value: comserver.global.mspa.n-able.com
    role: N-able documented Take Control communications server; shared by agent and Viewer.
    source: https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm
    source_party: first-party
    detect: false
  - value: swi-rc.cdn-sw.net
    role: N-able documented component distribution host; not agent-only.
    source: https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm
    source_party: first-party
    detect: false
  - value: beanywhere.com
    role: Legacy BeAnywhere namespace in LOLRMM; current role not established.
    source: https://lolrmm.io/tools/beanywhere/
    source_party: third-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /Library/Logs/MSP Anywhere Agent TakeControl
      role: Mac Agent daemon/helper log directory; contextual.
      source: https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-logs.htm
      source_party: first-party
      detect: false
  Linux:
    processes: []
    paths: []
windows_process_path_guard: true
---

# N-able Take Control

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=N-able%20Take%20Control). An exact product CPE mapping was not established during this review. The public API was rate limited; this is not a claim that no CPE or CVEs exist.

## Application brief

Take Control delivers attended support and persistent unattended access through a client Agent and technician Viewer. The Windows service is `BASupSrvc.exe`; a watchdog updates it, a per-user process handles chat/approval, and an elevated helper captures the screen during sessions. N-able integrated the former BeAnywhere product into Take Control, but standalone, N-sight and N-central deployments differ in package paths and capabilities. Current Linux standalone Agent packaging is confirmed, and macOS grants gate remote screen control.

## Endpoint footprint

**Windows processes and executables**

- `BASupSrvc.exe` — Continuously running Windows remote-session and infrastructure service. ([first party](https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm)).
- `BASupSrvcUpdater.exe` — Windows update watchdog for the remote service. ([first party](https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm)).
- `BASupSrvcCnfg.exe` — Per-user Windows chat and approval UI. ([first party](https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm)).
- `BASupTSHelper.exe` — Elevated Windows screen-capture helper during a session. ([first party](https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm)); context only.

**Windows folders and paths**

- `C:\Program Files (x86)\BeAnywhere Support Express\GetSupportService_N-Central` — N-central integrated Take Control agent directory. ([first party](https://documentation.n-able.com/N-central/userguide/Content/AVDefender/AVDefender_GlobalExclusions.htm)).
- `C:\ProgramData\GetSupportService_LOGICnow\Logs` — N-sight agent log root; edition-specific context. ([first party](https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-logs.htm)); context only.

**macOS executable paths and folders**

- `/Library/Logs/MSP Anywhere Agent TakeControl` — Mac Agent daemon/helper log directory; contextual. ([first party](https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-logs.htm)); context only.

The Windows detection uses the exact N-central BeAnywhere Support Express path to avoid treating a shared N-able helper name as a universal Take Control installation. Standalone and N-sight editions may use different roots and need inventory correlation. The Linux RPM/DEB and Mac logs establish platform scope but not durable process basenames; OS-specific process detections require later package validation.

## Operating system support

- **Windows:** Persistent or attended Take Control Agent; the exact folder below is documented for the N-central integration. ([first party](https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm)).
- **macOS:** Take Control Agent or applet with local privacy approvals. ([first party](https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-mac-mojave.htm)).
- **Linux:** Standalone Take Control Linux Agent distributed as RPM or DEB; Wayland screen sessions require user consent. ([first party](https://documentation.n-able.com/takecontrol/userguide/Content/Install-Linux-Agent.htm)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

N-able documents outbound TCP 443 and fallback 3377 for Take Control communications. Its gateway hostnames include `comserver.global.mspa.n-able.com`, while `swi-rc.cdn-sw.net` serves components. Both agents and technician consoles can contact this infrastructure, so the hostname leads are context only; connect them to a known Agent service and approved tenant.

**Reviewed hostname leads**

- `comserver.global.mspa.n-able.com` — N-able documented Take Control communications server; shared by agent and Viewer. ([first party](https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm)); context only.
- `swi-rc.cdn-sw.net` — N-able documented component distribution host; not agent-only. ([first party](https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm)); context only.
- `beanywhere.com` — Legacy BeAnywhere namespace in LOLRMM; current role not established. ([third party](https://lolrmm.io/tools/beanywhere/)); context only.

## Signing certificates

LOLRMM reports **N-ABLE TECHNOLOGIES LTD** as a signer on a sampled BeAnyWhere/Take Control Windows file. The signer is product lineage evidence, not an invariant for all editions or future releases; verify the local leaf certificate, chain, timestamp and file version.

## Company and iconography

N-able markets Take Control under its current orange/white brand. Its own [case study](https://www.n-able.com/wp-content/uploads/resources/general/CS-Resilient-Business-Systems.pdf) calls BeAnywhere the predecessor to N-able Take Control. The reviewed pages do not establish a founding year or country for the exact signer/contracting legal entity.

## Analyst notes

Treat a BASup service hit as possible legitimate MSP administration, then verify tenant, N-central/N-sight integration, technician identity, session approval and commands/file transfer. A user-mode chat process alone can reflect an authorized session; a persistent service after MSP offboarding raises separate access concern.

## TPRM intake considerations

Identify whether the organization buys standalone Take Control or an N-central/N-sight bundle and document the hosting party, contract entity and subprocessors. Request technician MFA, scoped roles, end-user consent, unattended-device ownership, screen/file/script policies, session logging/recording, relay regions, signing/update trust and offboarding that disables agents and revokes technicians.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:44:48Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research story published in the past six months was verified in this review. This is a research gap, not evidence of no abuse or vulnerabilities.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/n-able-remote-access-software/) (third party; research lead and contributor credit)
- [LOLRMM product record](https://lolrmm.io/tools/beanywhere/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Take Control Windows processes and traffic](https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-comms-agent-12-0.htm) (first party)
- [N-central Take Control agent path](https://documentation.n-able.com/N-central/userguide/Content/AVDefender/AVDefender_GlobalExclusions.htm) (first party)
- [Linux Agent installation and Wayland consent](https://documentation.n-able.com/takecontrol/userguide/Content/Install-Linux-Agent.htm) (first party)
- [Mac privacy permissions](https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-mac-mojave.htm) (first party)
- [Take Control agent log locations](https://documentation.n-able.com/remote-management/userguide/Content/take-control/take-control-logs.htm) (first party)
- [N-able BeAnywhere product lineage](https://www.n-able.com/wp-content/uploads/resources/general/CS-Resilient-Business-Systems.pdf) (first party)
