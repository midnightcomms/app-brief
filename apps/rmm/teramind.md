---
title: Teramind
slug: teramind
vendor: Teramind Inc.
website: https://www.teramind.co/
summary: Employee-monitoring and DLP platform with remote session viewing and managed endpoint agents.
category: rmm
supported_os:
- name: Windows
  scope: Revealed or hidden Teramind monitoring agent.
  source: https://kb.teramind.co/en/articles/8791087-how-to-download-and-install-the-teramind-agent
  source_party: first-party
- name: macOS
  scope: Teramind monitoring agent and GUI process.
  source: https://kb.teramind.co/en/articles/8791095-how-to-verify-if-the-agent-is-installed-uninstalled-running
  source_party: first-party
- name: Linux
  scope: Vendor agent installer supports Linux; process inventory requires version review.
  source: https://kb.teramind.co/en/articles/8791087-how-to-download-and-install-the-teramind-agent
  source_party: first-party
indicators:
  binaries:
  - value: tmagentsvc.exe
    role: Revealed Windows agent service image; hidden agent uses a different name.
    source: https://kb.teramind.co/en/articles/9182438-windows-agent-24-13-1482-2024-04-10
    source_party: first-party
  - value: tmagent.exe
    role: Revealed Windows user-session process.
    source: https://kb.teramind.co/en/articles/8991408-windows-agent-24-6-1401-2024-02-22
    source_party: first-party
  paths:
  - value: C:\ProgramData\Teramind Agent\
    role: Revealed agent install root with version and GUID child directories.
    source: https://kb.teramind.co/en/articles/9182438-windows-agent-24-13-1482-2024-04-10
    source_party: first-party
    detect: false
  - value: C:\ProgramData\{4CEC2908-5CE4-48F0-A717-8FC833D8017A}\
    role: Hidden agent install root; contextual only.
    source: https://kb.teramind.co/en/articles/8791095-how-to-verify-if-the-agent-is-installed-uninstalled-running
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: tmsysd
      role: macOS agent service executable.
      source: https://kb.teramind.co/en/articles/8791095-how-to-verify-if-the-agent-is-installed-uninstalled-running
      source_party: first-party
    - value: tmagent
      role: macOS user-session process.
      source: https://kb.teramind.co/en/articles/8791095-how-to-verify-if-the-agent-is-installed-uninstalled-running
      source_party: first-party
    paths:
    - value: /usr/local/teramind/agent/bin/tmsysd
      role: macOS agent service image.
      source: https://kb.teramind.co/en/articles/8791095-how-to-verify-if-the-agent-is-installed-uninstalled-running
      source_party: first-party
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# Teramind

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=teramind). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

Teramind focuses on employee activity monitoring, data loss prevention, productivity analytics and remote session viewing. It is adjacent to RMM rather than a patch-management suite; the LOLRMM entry is relevant because an operator can monitor and control endpoints. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

A vendor Windows release note documents `tmagentsvc.exe` for the revealed agent in a version/GUID directory under `C:\ProgramData\Teramind Agent\`; `tmagent.exe` handles user sessions. Hidden deployments may use `svc.exe` and `dwm.exe`, both too generic for standalone process detections. Vendor verification guidance names macOS `/usr/local/teramind/agent/bin/tmsysd` and `tmagent`; Linux is supported but its current installed process/path needs a version-specific follow-up.

## Operating system support

Windows: Revealed or hidden Teramind monitoring agent.; macOS: Teramind monitoring agent and GUI process.; Linux: Vendor agent installer supports Linux; process inventory requires version review.

## Network telemetry

Cloud agents reach customer-specific subdomains or a configured on-premises server. A wildcard `*.teramind.co` is too broad for exact domain rules; inspect the configured server and compare with the contracted tenant.

## Signing certificates

No current release-specific Authenticode leaf certificate or stable signer was confirmed from a signature record. Hidden and revealed builds should be reviewed separately on the endpoint.

## Company and iconography

Teramind Inc. markets the product under a blue and white logo and dashboard iconography. Third-party company records place the firm’s start in 2014 in the United States; confirm the contracting legal entity for the actual tenant.

## Analyst notes

Because the product can record screens, keystrokes and data movement, authorization and privacy law are central. Identify whether the installed agent is hidden or revealed and validate employee notice, policy scope and privileged access.

## TPRM intake considerations

Request data categories captured, retention and deletion, employee notice/consent, administrator and support access, regional storage, transfer safeguards, SSO/MFA, monitoring exclusions, audit logs, breach terms, on-prem/cloud model and agent removal.

**Intake evidence requests**

- Which monitoring categories are collected, and what employee notice or legal basis applies?
- Who can enable hidden agents, live sessions and exports, and is MFA enforced?
- Provide data residency, retention, deletion and privileged-access audit evidence.
- How are hidden/revealed agents and collected recordings removed at offboarding?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Credits and sources

- [Teramind Windows agent release note](https://kb.teramind.co/en/articles/9182438-windows-agent-24-13-1482-2024-04-10) (First Party)
- [Teramind agent verification](https://kb.teramind.co/en/articles/8791095-how-to-verify-if-the-agent-is-installed-uninstalled-running) (First Party)
- [LOLRMM Teramind record](https://lolrmm.io/tools/teramind/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
