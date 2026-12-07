---
title: Total Software Deployment
slug: total-software-deployment
vendor: Softinventive Lab
website: https://www.softinventive.com/total-software-deployment
summary: Windows network software deployment console with a temporary remote install service.
category: rmm
supported_os:
- name: Windows
  scope: Windows management console and Windows target node, including server editions.
  source: https://www.softinventive.com/total-software-deployment
  source_party: first-party
indicators:
  binaries:
  - value: Tsdservice.exe
    role: Temporary remote deployment agent/service
    source: https://docs.softinventive.com/tsd/techpaper/software-deployment-to-remote-microsoft-windows-systems/
    source_party: first-party
  - value: tniwinagent.exe
    role: Inventory scan agent placed in the TSD installation folder
    source: https://docs.softinventive.com/tsd/user-manual/scanning-using-agents/manual-scan/
    source_party: first-party
  paths:
  - value: C:\ProgramData\Total Software Deployment\
    role: Product-specific data folder observed by LOLRMM; not the guaranteed remote agent path
    source: https://lolrmm.io/tools/total-software-deployment/
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Total%20Software%20Deployment
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:38:53Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:38:53Z'
---

# Total Software Deployment

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Total%20Software%20Deployment). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

Total Software Deployment scans Windows networks and deploys or removes software through administrator shares and the Windows Service Control Manager. It is an agent-light workflow: the remote deployment service is installed for a task and removed after completion, rather than a standing cloud RMM service.

## Endpoint footprint

Vendor technical documentation says the console copies `Tsdservice.exe` to an administrator share, creates a temporary service, runs the installation on a hidden desktop, collects logs and removes the service and files. A separate `tniwinagent.exe` supports manual inventory scans. LOLRMM records a product data folder, but it is context-only because the remote executable path is deployment-dependent.

## Operating system support

- **Windows:** Windows management console and Windows target node, including server editions. ([source](https://www.softinventive.com/total-software-deployment), First party).

## Network telemetry

The documented deployment transport is SMB and Windows RPC to target nodes, with TCP 139/445 and admin shares. No vendor SaaS destination was established, so no DNS IOC is generated. Hunt for the product process together with remote service creation and SMB activity in approved deployment windows.

## Signing certificates

A third-party file record associates a TSD service sample with a Softinventive Lab signer, but the current release certificate was not verified. Inspect current signed binaries before relying on publisher rules.

## Company and iconography

Softinventive Lab says it was founded in 2006 and currently publishes Total Software Deployment under its own blue/orange product branding. Its company page lists a US contact address; that does not independently establish founding country.

## Analyst notes

The remote service is expected to disappear after deployment. A short-lived `Tsdservice.exe` plus admin-share writes can be legitimate software distribution; confirm the console operator, target list, package source and resulting child installers.

## TPRM intake considerations

Review privileged SMB credentials, package approval, hidden desktop execution, remote service cleanup and deployment logs. Ask whether the vendor or only internal admins can access nodes, how package integrity is verified, where license and inventory data are retained, and how emergency rollback is performed.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:38:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://www.softinventive.com/total-software-deployment) (First party)
- [Product or indicator evidence](https://www.softinventive.com/company) (First party)
- [Product or indicator evidence](https://docs.softinventive.com/tsd/user-manual/scanning-using-agents/manual-scan/) (First party)
- [Product or indicator evidence](https://docs.softinventive.com/tsd/techpaper/software-deployment-to-remote-microsoft-windows-systems/) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/total-software-deployment/) (Third party)
- [LOLRMM Total Software Deployment record](https://lolrmm.io/tools/total-software-deployment/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
