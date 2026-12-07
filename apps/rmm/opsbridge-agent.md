---
title: OpsBridge Agent
slug: opsbridge-agent
vendor: OpsBridge LLC
website: https://opsbridge.digital/
summary: Windows agent for OpsBridge LLC endpoint monitoring, remote commands, and
  file transfer.
category: rmm
supported_os:
- name: Windows
  scope: Reviewed OpsBridge LLC MSI installs a Windows agent; sample/build scoped.
  source: https://lolrmm.io/tools/opsbridge-agent/
  source_party: third-party
indicators:
  binaries:
  - value: OpsBridgeAgent.exe
    role: Windows endpoint agent from reviewed MSI
    source: https://lolrmm.io/tools/opsbridge-agent/
    source_party: third-party
    detect: true
  paths:
  - value: C:\Program Files\OpsBridge\OpsBridgeAgent.exe
    role: Reviewed MSI agent path
    source: https://lolrmm.io/tools/opsbridge-agent/
    source_party: third-party
    detect: true
  - value: C:\ProgramData\OpsBridge\
    role: Reviewed MSI state/log directory
    source: https://lolrmm.io/tools/opsbridge-agent/
    source_party: third-party
    detect: false
  domains:
  - value: opsbridge.digital
    role: Observed agent HTTPS control domain in reviewed sample
    source: https://lolrmm.io/tools/opsbridge-agent/
    source_party: third-party
    detect: true
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
---

# OpsBridge Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpsBridge%20Agent). No exact current endpoint-product CPE was established during this review.

## Application brief

This profile covers OpsBridge LLC's Windows endpoint agent at `opsbridge.digital`, not OpenText Operations Bridge. The reviewed installer and sample expose monitoring, inventory, remote command/script execution, file transfer, screenshots, and software deployment. [Static census and sample scope](https://lolrmm.io/tools/opsbridge-agent/).

## Endpoint footprint

The reviewed MSI places `OpsBridgeAgent.exe` in `C:\Program Files\OpsBridge`, writes state under ProgramData, and establishes a scheduled task named `OpsBridge Agent`. These are observed sample/build artifacts and may change between releases; randomized worker names require path and installer lineage review.

**Windows executable names:** `OpsBridgeAgent.exe`.  **Windows paths:** `C:\Program Files\OpsBridge\OpsBridgeAgent.exe`, `C:\ProgramData\OpsBridge\` (context).  **Network hostnames:** `opsbridge.digital`.

## Operating system support

- **Windows:** Reviewed OpsBridge LLC MSI installs a Windows agent; sample/build scoped. ([source](https://lolrmm.io/tools/opsbridge-agent/); third-party).

## Network telemetry

The reviewed sample contacted `opsbridge.digital` over HTTPS/443. Treat this as sample-specific telemetry and correlate it with the signed agent image, installation event, and tenant authorization before drawing conclusions.

## Signing certificates

The reviewed MSI and agent verified an OpsBridge LLC Authenticode signer. LOLRMM did not provide a complete current certificate record suitable for a stable certificate fingerprint rule; the signer name is a scoped pivot.

## Company and iconography

[OpsBridge LLC's site](https://opsbridge.digital/) supplies the current branding. Founding year and jurisdiction were not established by the reviewed corporate evidence; do not infer them from the similarly named OpenText product.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

The agent can execute commands, move files, capture screenshots, and deploy software under elevated context. Request installer hashes/signatures, role and script controls, scheduled-task behavior, remote-session logging, subcontractor access, and endpoint-data retention.

**Intake evidence requests**

- Show the managed endpoint installer, exact version, signer, and update provenance.
- Document remote-access authorization, roles, session audit logs, and retention.
- Explain data collected from endpoints, transfer destinations, residency, and deletion.
- Demonstrate offboarding, agent removal, and revocation of unattended access.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:08:56Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or malware research published in the past six months was verified in this review. This is a research gap, not evidence of no abuse.

## Credits and sources

- [https://lolrmm.io/tools/opsbridge-agent/](https://lolrmm.io/tools/opsbridge-agent/) (Third party)
- [https://opsbridge.digital/](https://opsbridge.digital/) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpsBridge%20Agent](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpsBridge%20Agent) (Third party)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party)
