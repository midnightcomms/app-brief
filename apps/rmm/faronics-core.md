---
title: Faronics Core
slug: faronics-core
category: rmm
summary: Windows workstation agent and console for managing Faronics endpoint products.
vendor: Faronics Corporation
website: https://www.faronics.com/products/faronics-core
supported_os:
- name: Windows
  scope: Faronics Core Workstation Agent for centrally managed Faronics products.
  source: https://www.faronics.com/products/faronics-core
  source_party: first-party
indicators:
  binaries:
  - value: FaronicsCoreAgent.exe
    role: Workstation Agent service executable.
    source: https://www.freefixer.com/library/file/FaronicsCoreAgent.exe-168694/
    source_party: third-party
  - value: CoreAgentService.exe
    role: Companion Core Agent service host in reviewed Windows install.
    source: https://lolrmm.io/tools/faronics-core/
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\Faronics\Faronics Core\Workstation Agent\FaronicsCoreAgent.exe
    role: Windows Workstation Agent image in independent sample.
    source: https://www.freefixer.com/library/file/FaronicsCoreAgent.exe-168694/
    source_party: third-party
  - value: C:\Program Files\Faronics\Faronics Core\Workstation Agent\CoreAgentService.exe
    role: Service host path reported by LOLRMM; check installed architecture.
    source: https://lolrmm.io/tools/faronics-core/
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T12:59:08Z'
---

# Faronics Core

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Faronics%20Core). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

Faronics Core provides central management for Faronics software through a console and a Workstation Agent. The agent reports inventory/status, receives policies and software deployment actions, and can coordinate product updates. It is a distinct product from Deep Freeze itself, though deployments often install both. [Faronics Corporation](https://www.faronics.com/products/faronics-core) publishes the product; [LOLRMM](https://lolrmm.io/tools/faronics-core/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `FaronicsCoreAgent.exe` — Workstation Agent service executable. ([third party](https://www.freefixer.com/library/file/FaronicsCoreAgent.exe-168694/))
- `CoreAgentService.exe` — Companion Core Agent service host in reviewed Windows install. ([third party](https://lolrmm.io/tools/faronics-core/))

**Windows folders and paths**

- `C:\Program Files (x86)\Faronics\Faronics Core\Workstation Agent\FaronicsCoreAgent.exe` — Windows Workstation Agent image in independent sample. ([third party](https://www.freefixer.com/library/file/FaronicsCoreAgent.exe-168694/))
- `C:\Program Files\Faronics\Faronics Core\Workstation Agent\CoreAgentService.exe` — Service host path reported by LOLRMM; check installed architecture. ([third party](https://lolrmm.io/tools/faronics-core/))

## Operating system support

**Windows** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

Core Agent connects to the customer-configured Faronics Core server; LOLRMM notes management ports 7751 and 7752. A public faronics.com connection can be documentation or update traffic and is not sufficient to identify a managed workstation. Verify the configured Core server host and port.

## Signing certificates

A reviewed source reports the signer name **Faronics Corporation** for a product sample ([source](https://lolrmm.io/tools/faronics-core/)). This is a sample-scoped publisher identity, not a reusable leaf certificate or permission to allow every signed binary. No full leaf certificate chain, serial, SHA-256 fingerprint and expiry were verified for this brief. Validate the installed file's signature before relying on the signer.

## Company and iconography

Faronics Corporation dates to 1996 and is headquartered in Vancouver, Canada. The Faronics Core product uses Faronics corporate branding; its Workstation Agent folder name is a stronger endpoint identity than its generic service-host process.

## Analyst notes

Core may administer other Faronics products, so attribute separate binaries to the right product. Investigate unexpected policy push, remote software deployment, agent service creation and account changes on the Core server. No macOS or Linux Core Workstation Agent was verified.

## TPRM intake considerations

Request Core server hosting and exposure, admin roles/MFA, deployment rights, policy approvals, audit logs, server/agent patching, software package provenance, product integration inventory, encryption, and removal of Workstation Agent on decommission.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:59:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [LOLRMM Faronics Core record](https://lolrmm.io/tools/faronics-core/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Faronics Core product](https://www.faronics.com/products/faronics-core) (first party)
- [Core manual](https://www.faronics.com/assets/FCC_Manual.pdf) (first party)
- [Agent file record](https://www.freefixer.com/library/file/FaronicsCoreAgent.exe-168694/) (third party)
