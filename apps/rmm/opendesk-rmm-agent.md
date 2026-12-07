---
title: OpenDesk RMM Agent
slug: opendesk-rmm-agent
vendor: NextCore TI
website: https://github.com/nextcoreti/opendesk-rmm-agent
summary: NextCore TI remote monitoring and management endpoint agent with a reviewed
  Windows release.
category: rmm
supported_os:
- name: Windows
  scope: Official v2.10.24 release asset matches the reviewed Windows PE sample.
  source: https://github.com/nextcoreti/opendesk-rmm-agent/releases/tag/v2.10.24
  source_party: first-party
- name: Linux
  scope: Repository describes Linux support; no current Linux artifact name or path
    was verified.
  source: https://github.com/nextcoreti/opendesk-rmm-agent
  source_party: first-party
indicators:
  binaries:
  - value: OpenDesk-RMM-Agent.exe
    role: Official Windows release executable; PE OriginalFileName uses lowercase
      spelling
    source: https://github.com/nextcoreti/opendesk-rmm-agent/releases/tag/v2.10.24
    source_party: first-party
    detect: true
  paths: []
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
---

# OpenDesk RMM Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenDesk%20RMM%20Agent). No exact current endpoint-product CPE was established during this review.

## Application brief

OpenDesk RMM Agent is NextCore TI's device-side remote-management component. The first-party release page provides `OpenDesk-RMM-Agent.exe`; LOLRMM's static sample review records product metadata and a file hash matching that release. The review does not establish live enrollment or a default management URL.

## Endpoint footprint

The supported Windows release asset is an executable, but the public sources do not show a universal installed directory, service name, or whether it persists after launch. The repository claims Linux support, yet no current Linux process name or installed path was verified. macOS support was not established.

**Windows executable names:** `OpenDesk-RMM-Agent.exe`.

## Operating system support

- **Windows:** Official v2.10.24 release asset matches the reviewed Windows PE sample. ([source](https://github.com/nextcoreti/opendesk-rmm-agent/releases/tag/v2.10.24); first-party).
- **Linux:** Repository describes Linux support; no current Linux artifact name or path was verified. ([source](https://github.com/nextcoreti/opendesk-rmm-agent); first-party).

## Network telemetry

The platform requires communication with an operator-selected management service. Neither first-party release records nor the static sample review establishes a stable product-wide hostname; network hunting should pivot from the observed process and tenant configuration.

## Signing certificates

LOLRMM's static review reports the Windows sample's Authenticode signer as `Next Core TI Ltda` and a certificate SHA-1 thumbprint. A full certificate SHA-256, serial, and validity record was not available, so this is a signer observation rather than a catalog certificate.

## Company and iconography

[NextCore TI](https://nextcoreti.com.br/) describes its Brazilian managed-technology business and presents the OpenDesk visual identity. A founding year for this legal entity was not established in the reviewed sources.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

Request the actual agent deployment package, enrollment design, signing chain, update channel, remote-action permissions, technician audit exports, and evidence for any Linux deployment. Validate the management-server hosting entity and geographic data flow.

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

- [https://github.com/nextcoreti/opendesk-rmm-agent/releases/tag/v2.10.24](https://github.com/nextcoreti/opendesk-rmm-agent/releases/tag/v2.10.24) (First party)
- [https://github.com/nextcoreti/opendesk-rmm-agent](https://github.com/nextcoreti/opendesk-rmm-agent) (First party)
- [https://lolrmm.io/tools/opendesk-rmm-agent/](https://lolrmm.io/tools/opendesk-rmm-agent/) (Third party)
- [https://nextcoreti.com.br/](https://nextcoreti.com.br/) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenDesk%20RMM%20Agent](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenDesk%20RMM%20Agent) (Third party)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party)
