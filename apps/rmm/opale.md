---
title: Opale
slug: opale
category: rmm
summary: Self-hosted Windows RMM agent with administrator-configured control server and persistent
  service.
vendor: 4rtefakt project
website: https://github.com/4rtefakt/opale
supported_os:
- name: Windows
  scope: Windows service installer stores the agent and config under ProgramData.
  source: https://github.com/4rtefakt/opale/blob/4bf1b7ad9dd810fa97e2d1c6dd09aeaca42ba692/agent-go/install.ps1
  source_party: first-party
indicators:
  binaries:
  - value: opale-agent.exe
    role: Default branded agent executable; branding/build settings can change filename.
    source: https://github.com/4rtefakt/opale/blob/4bf1b7ad9dd810fa97e2d1c6dd09aeaca42ba692/agent-go/install.ps1
    source_party: first-party
  paths:
  - value: C:\ProgramData\Opale\opale-agent.exe
    role: Default branded service image; build-time branding may change it.
    source: https://github.com/4rtefakt/opale/blob/4bf1b7ad9dd810fa97e2d1c6dd09aeaca42ba692/agent-go/install.ps1
    source_party: first-party
  - value: C:\ProgramData\Opale\config.json
    role: Agent server URL and token; context only.
    source: https://github.com/4rtefakt/opale/blob/4bf1b7ad9dd810fa97e2d1c6dd09aeaca42ba692/agent-go/install.ps1
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators: {}
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:00:26Z'
---

# Opale

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Opale+RMM). No exact Opale RMM agent CPE was established from the NVD Dictionary keyword review.

## Application brief

[Opale](https://github.com/4rtefakt/opale) is a self-hosted Windows remote-management project. Its [PowerShell installer](https://github.com/4rtefakt/opale/blob/4bf1b7ad9dd810fa97e2d1c6dd09aeaca42ba692/agent-go/install.ps1) materializes an embedded agent binary, writes a server URL and enrollment token, and creates an automatically started SYSTEM service. Build-time branding can alter names. [LOLRMM](https://lolrmm.io/tools/opale/) independently tracks it as RMM.

## Endpoint footprint

The [installer](https://github.com/4rtefakt/opale/blob/4bf1b7ad9dd810fa97e2d1c6dd09aeaca42ba692/agent-go/install.ps1) uses `%ProgramData%` with branded data directory and executable names. The reviewed default branding maps to `C:\ProgramData\Opale\opale-agent.exe` and `Opale-Agent` service; `config.json` sits alongside the image. Because generated installers substitute these labels, a negative hunt on the default path does not exclude a branded deployment. No released Linux or macOS endpoint deployment was established.

## Operating system support

**Windows**. Deployment type and installer options may change paths.

## Network telemetry

The [installer](https://github.com/4rtefakt/opale/blob/4bf1b7ad9dd810fa97e2d1c6dd09aeaca42ba692/agent-go/install.ps1) writes an operator-provided URL into `config.json` with an agent token. The destination is therefore deployment-specific. Confirm server ownership, TLS certificate and the local enrollment credential before treating a connection as approved.

## Signing certificates

No stable publisher signer or reusable leaf certificate was verified for generated Opale agents. The build inserts an executable into PowerShell; validate the final deployed binary hash and signature rather than assuming the repository owner signed it.

## Company and iconography

The [4rtefakt repository](https://github.com/4rtefakt/opale) supplies the project name and artwork. The repository appeared in 2026, but a legal publisher incorporation date or country was not verified.

## Analyst notes

Watch for service creation in SYSTEM context and the linked ProgramData image/config pair. Protect the enrollment token during triage; do not copy it into tickets. Compare the server URL with approved infrastructure and review recent remote tasks.

## TPRM intake considerations

Record the owner of the self-hosted server, separation of operator privileges, MFA, credential rotation, script/terminal approval, audit logs, binary signing, update distribution and offboarding procedure. Generated branding complicates inventory, so require a deployment manifest mapping build names to this product.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:00:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or malware-research story dated within the six-month window was verified in this review. Historical reporting and the LOLRMM classification remain useful context but are not listed as current findings.

## Credits and sources

- [https://github.com/4rtefakt/opale/blob/4bf1b7ad9dd810fa97e2d1c6dd09aeaca42ba692/agent-go/install.ps1](https://github.com/4rtefakt/opale/blob/4bf1b7ad9dd810fa97e2d1c6dd09aeaca42ba692/agent-go/install.ps1) (First party; Windows installer)
- [https://github.com/4rtefakt/opale](https://github.com/4rtefakt/opale) (First party; project identity and branding)
- [https://lolrmm.io/tools/opale/](https://lolrmm.io/tools/opale/) (Third party; independent RMM classification)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party; LOLRMM project credit)
