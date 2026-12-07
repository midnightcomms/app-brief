---
title: Lavawall
slug: lavawall
vendor: ThreeShield Information Security Corporation
website: https://lavawall.com/
summary: Canadian multi-tenant RMM and security platform with remote control, scripts, patching and compliance.
category: rmm
supported_os:
- name: Windows
  scope: Company-specific Windows installer and agent service.
  source: https://www.lavawall.com/support/download-agents-add/
  source_party: first-party
- name: macOS
  scope: Vendor Mac installer and RMM agent; resident path needs review.
  source: https://www.lavawall.com/support/download-agents-add/
  source_party: first-party
- name: Linux
  scope: Vendor Linux shell installer and RMM agent; resident path needs review.
  source: https://www.lavawall.com/support/download-agents-add/
  source_party: first-party
indicators:
  binaries:
  - value: LavawallWin.exe
    role: Canonical Windows management agent name in signed vendor package.
    source: https://lolrmm.io/tools/lavawall/
    source_party: third-party
  - value: remote-agent.exe
    role: Remote-support component; only use with Lavawall-specific path.
    source: https://lolrmm.io/tools/lavawall/
    source_party: third-party
  paths:
  - value: C:\Program Files\Lavawall\LavawallWin.exe
    role: Primary Windows install image path.
    source: https://lolrmm.io/tools/lavawall/
    source_party: third-party
  - value: C:\Program Files\Lavawall\remote-agent\remote-agent.exe
    role: Remote-support image scoped to product directory.
    source: https://lolrmm.io/tools/lavawall/
    source_party: third-party
  - value: C:\Program Files (x86)\Lavawall\LavawallWin.exe
    role: Alternative 32-bit program path.
    source: https://lolrmm.io/tools/lavawall/
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# Lavawall

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=lavawall). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

Lavawall combines remote monitoring, patch management, security and compliance evidence in a multi-tenant console for MSPs. Its installed agent also enables browser-based remote desktop, shell, scripts and file transfer. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

Vendor docs direct technicians to run `LavawallWin.exe` for a company-scoped Windows installer. LOLRMM statically checked version 1.0.162.440 and identified `LavawallWin.exe` under `C:\Program Files\Lavawall\` or `C:\Program Files (x86)\Lavawall\`, plus `remote-agent.exe` in a product-specific subdirectory. The latter name is generic and must stay path-scoped. macOS and Linux are vendor-supported, but installed resident process/path details were not verified.

## Operating system support

Windows: Company-specific Windows installer and agent service.; macOS: Vendor Mac installer and RMM agent; resident path needs review.; Linux: Vendor Linux shell installer and RMM agent; resident path needs review.

## Network telemetry

The company-specific installer enrolls to a Lavawall tenant. Vendor download/update hosts and tenant console traffic may differ by deployment; do not use a generic website hit as agent proof. Combine destination, service identity and company key.

## Signing certificates

LOLRMM verified `ThreeShield Information Security Corporation` as signer of its inspected Windows sample, with a DigiCert-issued chain. The listed thumbprint is not a confirmed SHA-256 leaf fingerprint, so the catalog records the signer name with sample scope.

## Company and iconography

Vendor terms name ThreeShield Information Security Corporation, a Canadian federal corporation in Calgary, Alberta, and state Canadian hosting. Canada’s corporation registry dates its incorporation to 2016. The official site supplies Lavawall’s orange/red flame branding.

## Analyst notes

A signed package can still be delivered under an unrelated lure filename; LOLRMM reports sample submissions with Adobe and Zoom-themed names. That does not by itself prove malicious use. Investigate tenant enrollment, installer origin, remote commands and service creation.

## TPRM intake considerations

Request Canadian data residency commitments, company/tenant isolation, MFA/RBAC, remote-session consent, scripts and file permissions, patch approval, audit retention, signing/update process, incident notice, compliance evidence and removal/revocation.

**Intake evidence requests**

- Which company key and Lavawall tenant will each endpoint join?
- Show technician MFA, remote-shell approval and patch/deployment roles.
- Provide Canadian hosting, session logging and compliance-data retention evidence.
- How are company keys rotated and Windows/Mac/Linux agents unenrolled?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Credits and sources

- [Lavawall agent deployment](https://www.lavawall.com/support/download-agents-add/) (First Party)
- [Lavawall terms](https://lavawall.com/terms/) (First Party)
- [Canada corporation registry](https://ised-isde.canada.ca/cc/lgcy/fdrlCrpDtls.html?corpId=9569430&lang=eng) (Third Party)
- [LOLRMM Lavawall static analysis](https://lolrmm.io/tools/lavawall/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
