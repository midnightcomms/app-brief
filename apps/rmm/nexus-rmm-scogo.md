---
title: Nexus RMM (Scogo)
slug: nexus-rmm-scogo
vendor: SCOGO NETWORK PRIVATE LIMITED
website: https://scogo.ai/
summary: Scogo endpoint-management product with a reviewed Windows Nexus RMM Agent
  setup sample.
category: rmm
supported_os:
- name: Windows
  scope: Reviewed `nexusrmm.exe` setup sample identifies Nexus RMM Agent 2.9.0.0.
  source: https://lolrmm.io/tools/nexus-rmm-scogo/
  source_party: third-party
indicators:
  binaries:
  - value: nexusrmm.exe
    role: Reviewed Windows Nexus RMM Agent setup, not proven persistent process
    source: https://lolrmm.io/tools/nexus-rmm-scogo/
    source_party: third-party
    detect: true
  paths: []
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
---

# Nexus RMM (Scogo)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Nexus%20RMM%20%28Scogo%29). No exact current endpoint-product CPE was established during this review.

## Application brief

Scogo markets Nexus RMM for endpoint telemetry, inventory, patching, vulnerability detection, compliance enforcement, and remote management. LOLRMM reviewed a Windows `nexusrmm.exe` setup sample with Scogo copyright and Nexus RMM Agent metadata; that review does not establish subsequent installation behavior.

## Endpoint footprint

Only the Windows setup basename and version 2.9.0.0 are product-scoped in the reviewed evidence. No installed path, service name, macOS/Linux client, or post-install process was established. Search hits require installer context and package verification.

**Windows executable names:** `nexusrmm.exe`.

## Operating system support

- **Windows:** Reviewed `nexusrmm.exe` setup sample identifies Nexus RMM Agent 2.9.0.0. ([source](https://lolrmm.io/tools/nexus-rmm-scogo/); third-party).

## Network telemetry

No sample-verified agent destination or tenant-independent hostname was established. The product website is corporate context, not proof of endpoint communication to that domain.

## Signing certificates

No product-scoped signer subject or certificate fingerprint was established for the reviewed setup sample.

## Company and iconography

The [Scogo website](https://scogo.ai/) presents Nexus product branding. Its [EULA](https://scogo.ai/end-user-licensing-agreement) identifies SCOGO NETWORK PRIVATE LIMITED and Indian governing law; a founding year was not established from that document.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

Endpoint telemetry and remote management may include sensitive inventory and privileged control. Request the installed agent identity, hosting and data regions, technician access and MFA, patch approval, vulnerability-scan scope, and contractual security evidence.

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

- [https://lolrmm.io/tools/nexus-rmm-scogo/](https://lolrmm.io/tools/nexus-rmm-scogo/) (Third party)
- [https://scogo.ai/end-user-licensing-agreement](https://scogo.ai/end-user-licensing-agreement) (First party)
- [https://scogo.ai/](https://scogo.ai/) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Nexus%20RMM%20%28Scogo%29](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Nexus%20RMM%20%28Scogo%29) (Third party)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party)
