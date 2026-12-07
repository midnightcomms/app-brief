---
title: RG System (RG Supervision)
slug: rg-system-rg-supervision
category: rmm
summary: France-hosted MSP RMM suite with an installed Windows supervision agent and remote-management
  modules.
vendor: RG Systèmes / Septeo
website: https://www.rgsystem.septeo.com/
supported_os:
- name: Windows
  scope: Vendor documents an RG-Supervision service and executable in its default install root.
  source: https://help.rgsystem.com/hc/fr/articles/28067782262428-Transition-technologique-Backup-Files-Data-2-0
  source_party: first-party
- name: Linux
  scope: Current vendor Quick Start documents a systemd service installation.
  source: https://help.rgsystem.com/hc/fr/articles/31605123636124-Quick-Start
  source_party: first-party
- name: macOS
  scope: Current vendor Quick Start documents a macOS disk image and command-line agent installation.
  source: https://help.rgsystem.com/hc/fr/articles/31605123636124-Quick-Start
  source_party: first-party
indicators:
  binaries:
  - value: RG_Supervision.exe
    role: Windows supervision agent executable documented in maintenance command.
    source: https://help.rgsystem.com/hc/en-us/articles/360003601660-Maintenance
    source_party: first-party
  paths:
  - value: C:\Program Files (x86)\RG-Supervision\
    role: Vendor-documented default Windows install root; customized installs may differ.
    source: https://help.rgsystem.com/hc/fr/articles/28067782262428-Transition-technologique-Backup-Files-Data-2-0
    source_party: first-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  Linux:
    processes: []
    paths:
    - value: /etc/init.d/rgsupv
      role: Legacy vendor-documented SysV init item; context only, not a current process path.
      source: https://help.rgsystem.com/hc/en-us/articles/360020605399-Linux-Monitoring-agent
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:05:28Z'
---

# RG System (RG Supervision)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RG+Supervision). No exact RG Supervision endpoint-agent CPE was established from the NVD Dictionary keyword review.

## Application brief

[RG System Suite](https://www.rgsystem.septeo.com/) is a multi-tenant RMM service for MSPs combining endpoint supervision, automation, remote support and optional backup/security components. The vendor distinguishes the RMM agent from the separate remote-support and backup modules. Its [maintenance guide](https://help.rgsystem.com/hc/en-us/articles/360003601660-Maintenance) names the Windows supervision executable; [LOLRMM](https://lolrmm.io/tools/rg-system-rg-supervision/) independently tracks the dual-use agent.

## Endpoint footprint

The [vendor maintenance guide](https://help.rgsystem.com/hc/en-us/articles/360003601660-Maintenance) invokes `RG_Supervision.exe`; a [vendor migration guide](https://help.rgsystem.com/hc/fr/articles/28067782262428-Transition-technologique-Backup-Files-Data-2-0) places the default install root at `C:\Program Files (x86)\RG-Supervision\` and names the `RG-Supervision` service. The generated process hunt guards the filename with that root. A [legacy Linux guide](https://help.rgsystem.com/hc/en-us/articles/360020605399-Linux-Monitoring-agent) shows `/etc/init.d/rgsupv`; it is context only because modern Linux service image paths were not verified. The [current Quick Start](https://help.rgsystem.com/hc/fr/articles/31605123636124-Quick-Start) documents a macOS disk image and Linux systemd agent install, but stable resident executable paths on those systems were not verified in this review. The separate `rgstic.exe` backup binary is not treated as the core RMM agent.

## Operating system support

**Windows**, **Linux**, **macOS**. Deployment type and installer options may change paths.

## Network telemetry

The vendor markets hosted supervision and dashboard services, including `dashboard.rg-supervision.com`. [LOLRMM](https://lolrmm.io/tools/rg-system-rg-supervision/) observes `lisa.rg-supervision.com` and `api.rg-supervision.com` in a sampled agent, but DNS or an embedded URL alone does not prove successful enrollment. Correlate to the guarded agent and approved MSP tenant.

## Signing certificates

LOLRMM reports a statically verified Windows sample signed by **RG Systèmes SAS**; this applies to that inspected sample, not automatically to current or optional modules. Full leaf certificate SHA-256 was not established in this review. Validate the installed agent signature and publisher chain locally.

## Company and iconography

The [publisher history](https://www.rgsystem.septeo.com/septeo-it-solutions) says RG System was founded in **2008** in Montpellier, **France**, and later became Septeo IT Solutions. The [vendor site](https://www.rgsystem.septeo.com/) supplies current RG System Suite iconography and says the service is developed and hosted in France. These company facts are separate from the agent version.

## Analyst notes

Review the managed tenant, agent enrollment, service install time, support sessions and script/patch jobs. The vendor reports multiple modules and hostnames; an RGStick backup process should not be conflated with RG_Supervision.exe. Distinguish technician access from unattended monitoring.

## TPRM intake considerations

Request hosting region and subprocessors, MSP tenant segregation, technician MFA and SSO, remote-support consent, automation approval, backup module boundaries, audit exports, incident notification, agent signing, update process and data removal after contract termination.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:03:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or malware-research story dated within the six-month window was verified in this review. Historical reporting and the LOLRMM classification remain useful context but are not listed as current findings.

## Credits and sources

- [RG System Quick Start](https://help.rgsystem.com/hc/fr/articles/31605123636124-Quick-Start) (First party; current macOS/Linux agent installation)
- [Publisher history](https://www.rgsystem.septeo.com/septeo-it-solutions) (First party; 2008 founding and France)
- [https://www.rgsystem.septeo.com/](https://www.rgsystem.septeo.com/) (First party; product, French location and branding)
- [https://help.rgsystem.com/hc/en-us/articles/360003601660-Maintenance](https://help.rgsystem.com/hc/en-us/articles/360003601660-Maintenance) (First party; Windows process)
- [https://help.rgsystem.com/hc/fr/articles/28067782262428-Transition-technologique-Backup-Files-Data-2-0](https://help.rgsystem.com/hc/fr/articles/28067782262428-Transition-technologique-Backup-Files-Data-2-0) (First party; installation root and service)
- [https://help.rgsystem.com/hc/en-us/articles/360020605399-Linux-Monitoring-agent](https://help.rgsystem.com/hc/en-us/articles/360020605399-Linux-Monitoring-agent) (First party; legacy Linux service)
- [https://lolrmm.io/tools/rg-system-rg-supervision/](https://lolrmm.io/tools/rg-system-rg-supervision/) (Third party; sample signer and telemetry)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party; LOLRMM credit)
