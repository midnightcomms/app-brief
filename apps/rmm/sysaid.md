---
title: SysAid Agent
slug: sysaid
vendor: SysAid Technologies Ltd.
website: https://www.sysaid.com/
summary: IT service management endpoint agent with inventory, ticketing and remote-control integration.
category: rmm
supported_os:
- name: Windows
  scope: Native MSI deployment and SysAidAgent service.
  source: https://documentation.sysaid.com/docs/agent-deployment-guide
  source_party: first-party
- name: macOS
  scope: Mac agent deployment documented; current process/path not verified.
  source: https://documentation.sysaid.com/docs/agent-deployment-guide
  source_party: first-party
- name: Linux
  scope: Linux agent deployment through vendor-described methods; current process/path not verified.
  source: https://documentation.sysaid.com/docs/agent-deployment-guide
  source_party: first-party
indicators:
  binaries:
  - value: SysAidSessionUtilities.exe
    role: Windows agent component in observed version 25.2.60.44
    source: https://www.advanceduninstaller.com/SysAid-Agent-946692780fe33af130704181fd5d0dce-application.htm
    source_party: third-party
  - value: SysAidWorker.exe
    role: Windows agent worker in observed version 25.2.60.44
    source: https://www.advanceduninstaller.com/SysAid-Agent-946692780fe33af130704181fd5d0dce-application.htm
    source_party: third-party
  - value: SysAidRCC.exe
    role: Windows remote-control service component in observed version 25.2.60.44
    source: https://www.advanceduninstaller.com/SysAid-Agent-946692780fe33af130704181fd5d0dce-application.htm
    source_party: third-party
  - value: IliAS.exe
    role: Historically observed Windows agent component
    source: https://www.file.net/process/ilias.exe.html
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\SysAid\
    role: Vendor agent allowlist directory
    source: https://documentation.sysaid.com/docs/agent-deployment-guide
    source_party: first-party
  domains: []
  certificates: []
recent_research:
- title: 'Cavern Manticore: Exposing Iran-Linked Modular C2 Framework'
  url: https://research.checkpoint.com/2026/cavern-manticore-exposing-iran-linked-modular-c2-framework/
  published_utc: '2026-07-06'
  scope_note: Threat actor abused legitimate SysAid software deployment after prior access; SysAid was not compromised and no SysAid vulnerability was involved.
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SysAid%20Agent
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
windows_process_path_guard: true
---

# SysAid Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SysAid%20Agent). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

SysAid is an IT service management platform. Its endpoint agent supports asset inventory, user service requests, monitoring and remote-control initiation. The deployment guide describes the background client on Windows, macOS and Linux, but Windows MSI/service details are more specific than the current Mac/Linux package details in this review.

## Endpoint footprint

The vendor guide asks administrators to allow `\Program Files\SysAid` and the `SysAidAgent` service and names `SysAidAgent.msi` as a deployment package. A third-party installed-file record for agent version 25.2.60.44 lists `SysAidSessionUtilities.exe`, `SysAidWorker.exe` and `SysAidRCC.exe` under the agent folder; detections are scoped to that observed version and path. An older record associates `IliAS.exe` with the agent, so it remains context only. LOLRMM also lists a `SysAidServer` folder, which belongs to a server role and is excluded from agent detection.

The vendor documents macOS and Linux agent deployment, but a current native process name and installed executable path for either OS were not verified. This profile generates no Mac or Linux process rule.

## Operating system support

- **Windows:** Native MSI deployment and SysAidAgent service. ([source](https://documentation.sysaid.com/docs/agent-deployment-guide), First party).
- **macOS:** Mac agent deployment documented; current process/path not verified. ([source](https://documentation.sysaid.com/docs/agent-deployment-guide), First party).
- **Linux:** Linux agent deployment through vendor-described methods; current process/path not verified. ([source](https://documentation.sysaid.com/docs/agent-deployment-guide), First party).

## Network telemetry

Deployment MSI parameters include a tenant-specific `SERVERURL`; a single universal cloud hostname cannot be inferred. The agent may use on-premises or hosted SysAid infrastructure. Correlate service-bound network traffic with the configured server value rather than static vendor DNS.

## Signing certificates

Current endpoint-agent certificate and signer were not verified. The legal operator name should not be assumed to be the leaf signing subject; inspect the installed MSI and binaries.

## Company and iconography

SysAid’s own SOC 2 report states that the company was founded in 2002 and headquartered in Israel. Its official site uses the SysAid wordmark and purple/teal service-management design; these identify the product family but not a particular tenant.

## Analyst notes

Confirm tenant `SERVERURL`, service installation, endpoint ownership and whether remote control was authorized. Separate server-side SysAid components from the client agent. The observed 25.2 component names need version and path corroboration; older `IliAS.exe` is historical context, not a current definitive hunt.

## TPRM intake considerations

Ask how agent and tenant URLs are authenticated, who can initiate remote control, when local consent is required, which asset and screenshot data are captured, how ticket attachments are retained, and how technician access, scripts, integrations, signing and offboarding are audited.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:42:39Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

[Cavern Manticore: Exposing Iran-Linked Modular C2 Framework](https://research.checkpoint.com/2026/cavern-manticore-exposing-iran-linked-modular-c2-framework/) (Check Point Research, 2026-07-06) documents an actor abusing SysAid's legitimate software-deployment feature after gaining access to an environment. **SysAid was not compromised, and no SysAid vulnerability was involved.** The report concerns misuse of an administrative workflow, not a flaw in the endpoint agent.

## Sources and credits

- [Product or indicator evidence](https://www.sysaid.com/) (First party)
- [Product or indicator evidence](https://cdn.sysaid.com/wp-content/uploads/SysAid_SOC2TypeII_FinalReport2024-Redacted-Can-be-shared-without-NDA.pdf#page=8) (First party)
- [Product or indicator evidence](https://www.file.net/process/ilias.exe.html) (Third party)
- [SysAid Agent 25.2.60.44 installed-file inventory](https://www.advanceduninstaller.com/SysAid-Agent-946692780fe33af130704181fd5d0dce-application.htm) (Third party; version-specific)
- [Check Point Research: Cavern Manticore](https://research.checkpoint.com/2026/cavern-manticore-exposing-iran-linked-modular-c2-framework/) (Third party; threat intelligence)
- [Product or indicator evidence](https://documentation.sysaid.com/docs/agent-deployment-guide) (First party)
- [LOLRMM SysAid Agent record](https://lolrmm.io/tools/sysaid/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
