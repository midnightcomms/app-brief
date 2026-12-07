---
title: EV Reach (formerly Goverlan Reach)
slug: goverlan-reach
summary: EasyVista remote-support and endpoint-management Agent, formerly Goverlan Reach.
vendor: EasyVista SAS
website: https://www.easyvista.com/products/remote-it-support/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:39:45Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Goverlan%20Reach
  scope_note: NVD has version-specific Goverlan `client_agent` CPEs through 10.1.11, while the publisher has rebranded
    the product as EV Reach v11. No current EV Reach v11 agent CPE or complete six-month product count was established;
    older Reach Console and Reach Server CPEs are different components.
  historical_only: true
cve_snapshot:
  checked_utc: '2026-12-07T13:39:45Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
supported_os:
- name: Windows
  scope: Goverlan Reach Client Agent installed as a Windows service or run on demand.
  source: https://www.goverlan.com/pdf/Goverlan_Reach_Quick_Start_Guide.pdf
  source_party: first-party
- name: macOS
  scope: Vendor on-demand Reach Client delivered as GovReachClient.pkg; current process basename unverified.
  source: https://www.goverlan.com/reach/
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: GoverlanReachClient.exe
    role: Vendor-named on-demand Windows Reach Client for support sessions.
    source: https://www.goverlan.com/reach/
    source_party: first-party
  - value: GovAgentx64.exe
    role: Client Agent installer/utility in LOLRMM; not proved to be persistent.
    source: https://lolrmm.io/tools/goverlan/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Goverlan Inc.
    role: Vendor security guidance names the agent installation root.
    source: https://www.goverlan.com/pdf/Goverlan_Reach_Quick_Start_Guide.pdf
    source_party: first-party
    detect: false
  domains:
  - value: gls.goverlan.com
    role: Goverlan licensing service, not a unique client heartbeat.
    source: https://gls.goverlan.com/
    source_party: first-party
    detect: false
  certificates: []
windows_process_path_guard: false
platform_indicators:
  macOS:
    processes: []
    paths: []
---

# EV Reach (formerly Goverlan Reach)

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Goverlan%20Reach). NVD has version-specific Goverlan `client_agent` CPEs through 10.1.11, while the publisher has rebranded the product as EV Reach v11. No current EV Reach v11 agent CPE or complete six-month product count was established; older Reach Console and Reach Server CPEs are different components.

## Application brief

Goverlan Reach provides technician remote control, background administration and endpoint tasks through a Windows Client Agent. The vendor guide describes a service-mode deployment and a default listener on TCP 22000, while the security whitepaper separates internal agent traffic from gateway-registered endpoints. The Reach Console and Reach Server have different roles and should not be confused with the client Agent. EasyVista has rebranded Goverlan Reach as EV Reach v11; legacy endpoint names may remain on existing deployments.

## Endpoint footprint

**Windows processes and executables**

- `GoverlanReachClient.exe` — Session-time Reach Client executable identified by the official support page. ([first party](https://www.goverlan.com/reach/)).
- `GovAgentx64.exe` — Client Agent installer/utility in LOLRMM; not proved to be persistent. ([third party](https://lolrmm.io/tools/goverlan/)); context only.

**Windows folders and paths**

- `C:\Program Files\Goverlan Inc.` — Vendor security guidance names the agent installation root. ([first party](https://www.goverlan.com/pdf/Goverlan_Reach_Quick_Start_Guide.pdf)); context only.

The current vendor landing page names `GoverlanReachClient.exe` for on-demand Windows sessions and `GovReachClient.pkg` for macOS. The installed Windows Agent may use the historical Goverlan folder, but an on-demand executable can run from Downloads, so that folder is context only. The Mac process basename and EV Reach v11 Agent filenames require package-level confirmation.

## Operating system support

- **Windows:** Goverlan Reach Client Agent installed as a Windows service or run on demand. ([first party](https://www.goverlan.com/pdf/Goverlan_Reach_Quick_Start_Guide.pdf)).
- **macOS:** Vendor on-demand Reach Client delivered as `GovReachClient.pkg`; current process basename unverified. ([first party](https://www.goverlan.com/reach/)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

On an internal network the Reach Client Agent listens on TCP 22000 by default. Gateway endpoint mode uses different flows and customer infrastructure. `gls.goverlan.com` is a licensing surface, not proof of a remote-control session; correlate agent activity with a configured Reach Server/gateway and technician log.

**Reviewed hostname leads**

- `gls.goverlan.com` — Goverlan licensing service, not a unique client heartbeat. ([first party](https://gls.goverlan.com/)); context only.

## Signing certificates

LOLRMM reports **EASYVISTA SAS** as signer for a sampled Goverlan file. The signer is a sample-level observation; no current full leaf certificate SHA-256 fingerprint or expiry was established. Verify the installed Agent’s signature and compare it with the vendor-supplied package.

## Company and iconography

EasyVista has rebranded Goverlan Reach as EV Reach v11. Older Goverlan pages retain the blue Reach wordmark while the current product uses EasyVista branding; a sampled signature uses EasyVista SAS. The founding year and country of the current contracting entity are not inferred from the historical Goverlan brand.

## Analyst notes

Check whether the endpoint hosts a persistent Reach service or ran an on-demand session client. Correlate port 22000 listening, service registration, approved technician account, gateway registration and file-transfer or remote-task logs. The licensing domain by itself cannot distinguish an operator console from a managed endpoint.

## TPRM intake considerations

Ask whether Reach is self-hosted or gateway-connected, how technician identity and MFA are enforced, and whether users see/approve sessions. Review service deployment rights, file-transfer and background command policy, logging/recording retention, encrypted transport, vendor support access, update signatures and offboarding of agents and gateway registrations.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:39:45Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research story published in the past six months was verified in this review. This is a research gap, not evidence of no abuse or vulnerabilities.

## Sources and credits

- [EV Reach v11 rebranding](https://www.easyvista.com/blog/ev-reach-v11-is-here/) (first party)
- [Goverlan Reach Windows and Mac on-demand landing](https://www.goverlan.com/reach/) (first party)
- [LOLRMM product record](https://lolrmm.io/tools/goverlan/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Goverlan Reach deployment guide](https://www.goverlan.com/pdf/Goverlan_Reach_Quick_Start_Guide.pdf) (first party)
- [Goverlan Reach security whitepaper](https://www.goverlan.com/pdf/Goverlan_Reach_Security_Whitepaper.pdf) (first party)
- [Historical Windows platform scope](https://www.goverlan.com/pdf/Goverlan-Reach-Versus-LogMeIn-Comparison.pdf) (first party)
- [Product evidence](https://gls.goverlan.com/) (first party)
