---
title: Absolute (Computrace)
slug: absolute-computrace
vendor: Absolute Software Corporation
website: https://www.absolute.com/platform/persistence
summary: Firmware-backed endpoint resilience and remote administration with Windows Rpcnet and CTES agents.
category: rmm
supported_os:
- name: Windows
  scope: Absolute Rpcnet agent on Windows endpoints with activated Persistence service.
  source: https://www.dell.com/support/kbdoc/en-in/000131906/how-to-identify-the-absolute-version
  source_party: third-party
indicators:
  binaries:
  - value: rpcnet.exe
    role: Absolute Rpcnet agent image; verify firmware activation and tenant.
    source: https://www.dell.com/support/kbdoc/en-in/000131906/how-to-identify-the-absolute-version
    source_party: third-party
  - value: ctes.exe
    role: Absolute CTES management agent process.
    source: https://community.absolute.com/s/article/Understanding-Absolutes-Endpoint-Agents-Rpcnet-CTES-and-search-namequery-com
    source_party: first-party
  paths:
  - value: C:\Windows\SysWow64\rpcnet.exe
    role: 64-bit Windows Rpcnet image location documented by Dell.
    source: https://www.dell.com/support/kbdoc/en-in/000131906/how-to-identify-the-absolute-version
    source_party: third-party
  - value: C:\Windows\System32\rpcnet.exe
    role: 32-bit Windows Rpcnet image location documented by Dell.
    source: https://www.dell.com/support/kbdoc/en-in/000131906/how-to-identify-the-absolute-version
    source_party: third-party
  domains:
  - value: search.namequery.com
    role: Vendor-named agent policy-update and check-in host.
    source: https://community.absolute.com/s/article/Understanding-Absolutes-Endpoint-Agents-Rpcnet-CTES-and-search-namequery-com
    source_party: first-party
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# Absolute (Computrace)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=absolute%20computrace). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

Absolute Persistence uses a firmware module and endpoint agents to maintain visibility and recover software components. Rpcnet handles the firmware link, while CTES performs policy-driven actions from the SaaS console, including resilience, scripts and remote lock/wipe features. It is adjacent to RMM rather than a conventional MSP patching suite. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

A Dell support article updated August 2026 tells administrators to inspect `rpcnet.exe` in `C:\Windows\SysWow64` on 64-bit systems or `C:\Windows\System32` on 32-bit systems. Absolute also names `ctes.exe` as a managed Windows process, but a fixed CTES path was not established, so it is a process-only lead. Firmware capability alone does not prove activated agent enrollment.

## Operating system support

Windows: Absolute Rpcnet agent on Windows endpoints with activated Persistence service.

## Network telemetry

Absolute names `search.namequery.com` as a communication host for Rpcnet and CTES policy downloads. The cloud tenant and console should be confirmed separately; this host plus service/process and license state is stronger evidence than DNS alone.

## Signing certificates

A FreeFixer record shows `Absolute Software Corp.` signing sampled `rpcnet.exe` version 8.0.978.0. This historical signer observation does not cover every OEM build or CTES image; inspect the local files and chain before allowlisting.

## Company and iconography

Absolute Software Corporation was incorporated in British Columbia in 1993 and historically headquartered in Vancouver, Canada, according to its annual report. The current Absolute Security site uses a red/white angular shield-like mark and product-family visual identity.

## Analyst notes

Unexpected reappearance can be a feature of firmware-backed Persistence. Verify whether the asset was licensed and activated, who issued remote actions, and whether a transfer or disposal event should have unenrolled it. Secure Access CVEs from the same publisher are a different product line and are not counted here.

## TPRM intake considerations

Request device/license activation records, firmware integration scope, console MFA/RBAC and approval for freeze/wipe/script actions, telemetry retention and residency, recovery/audit logs, incident notice, and vendor-supported deactivation at disposal.

**Intake evidence requests**

- Which devices are firmware-capable versus actively enrolled in the Absolute tenant?
- Who may issue freeze, wipe or script actions, and what approvals/MFA apply?
- Provide policy check-in, action audit and data retention or residency evidence.
- How are leased/sold devices deactivated so Persistence does not restore the agent?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Credits and sources

- [Dell Absolute version instructions](https://www.dell.com/support/kbdoc/en-in/000131906/how-to-identify-the-absolute-version) (Third Party)
- [Absolute agent explanation](https://community.absolute.com/s/article/Understanding-Absolutes-Endpoint-Agents-Rpcnet-CTES-and-search-namequery-com) (First Party)
- [Absolute annual report](https://www.absolute.com/media/7060/2022-fourth-quarter-financial-statements.pdf) (First Party)
- [LOLRMM Absolute record](https://lolrmm.io/tools/absolute-computrace/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
