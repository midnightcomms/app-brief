---
title: ImmyBot
slug: immybot
category: rmm
summary: Windows MSP agent for scripted onboarding, software deployment, patching, and remote endpoint maintenance.
vendor: ImmyBot LLC
website: https://www.immy.bot/
supported_os:
- name: Windows
  scope: Persistent ImmyAgent plus updater and task-scoped ephemeral agent on MSP-managed endpoints.
  source: https://docs.immy.bot/Documentation/HowToGuides/agent-installation
  source_party: first-party
indicators:
  binaries:
  - value: ImmyAgent.exe
    role: Persistent Windows ImmyBot agent.
    source: https://docs.immy.bot/Documentation/HowToGuides/agent-installation
    source_party: first-party
  - value: ImmyUpdater.exe
    role: Windows agent updater.
    source: https://docs.immy.bot/Documentation/HowToGuides/agent-installation
    source_party: first-party
  - value: ImmyBot.Agent.Ephemeral.exe
    role: Temporary task agent; do not assume persistence.
    source: https://docs.immy.bot/Documentation/HowToGuides/agent-installation
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\ImmyBot\ImmyAgent.exe
    role: Default persistent agent image reported in reviewed LOLRMM issue.
    source: https://github.com/magicsword-io/LOLRMM/issues/135
    source_party: third-party
  - value: C:\Program Files\ImmyBot\ImmyUpdater.exe
    role: Agent updater in reviewed install.
    source: https://github.com/magicsword-io/LOLRMM/issues/135
    source_party: third-party
  domains:
  - value: immy.bot
    role: Product service, relay, or distribution host; pair with endpoint process and approved tenant.
    source: https://lolrmm.io/tools/immybot/
    source_party: third-party
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T12:59:08Z'
---

# ImmyBot

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ImmyBot). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

ImmyBot automates MSP workstation setup and maintenance with a persistent Windows agent and an ephemeral agent used for some task execution. The platform can run scripts and install software at elevated privilege; the updater is a separate executable. The endpoint agent is the presence target, not the browser console. [ImmyBot LLC](https://www.immy.bot/) publishes the product; [LOLRMM](https://lolrmm.io/tools/immybot/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `ImmyAgent.exe` — Persistent Windows ImmyBot agent. ([first party](https://docs.immy.bot/Documentation/HowToGuides/agent-installation))
- `ImmyUpdater.exe` — Windows agent updater. ([first party](https://docs.immy.bot/Documentation/HowToGuides/agent-installation))
- `ImmyBot.Agent.Ephemeral.exe` — Temporary task agent; do not assume persistence. ([first party](https://docs.immy.bot/Documentation/HowToGuides/agent-installation))

**Windows folders and paths**

- `C:\Program Files\ImmyBot\ImmyAgent.exe` — Default persistent agent image reported in reviewed LOLRMM issue. ([third party](https://github.com/magicsword-io/LOLRMM/issues/135))
- `C:\Program Files\ImmyBot\ImmyUpdater.exe` — Agent updater in reviewed install. ([third party](https://github.com/magicsword-io/LOLRMM/issues/135))

## Operating system support

**Windows** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

Agents contact an organization-specific ImmyBot tenant under immy.bot over HTTPS. A browser request to the corporate site is not an agent check-in. Compare the agent process destination, tenant identifier and installed version with the MSP contract.

**Reviewed hostname leads**

- `immy.bot` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/immybot/))

## Signing certificates

A reviewed source reports the signer name **ImmyBot LLC** for a product sample ([source](https://www.immy.bot/documentation/frequently-asked-questions/faq/)). This is a sample-scoped publisher identity, not a reusable leaf certificate or permission to allow every signed binary. No full leaf certificate chain, serial, SHA-256 fingerprint and expiry were verified for this brief. Validate the installed file's signature before relying on the signer.

## Company and iconography

ImmyBot LLC is a United States company based in Baton Rouge, Louisiana; its public company-start year is reported around 2019–2020 and is not consistent across sources. The official site provides current robot/ImmyBot branding. The vendor documents a signer change from Immense Networks to ImmyBot LLC in February 2025.

## Analyst notes

ImmyAgent.exe and ImmyUpdater.exe should be reviewed together because a stopped agent with an updater still installed may reappear. Investigate scheduled maintenance windows, script executions, MSP technician identity, installed package provenance and unexpected tenant enrollment.

## TPRM intake considerations

Request MSP delegated access model, SSO/MFA, endpoint privilege level, script/package approval and logging, tenant segregation, patch testing, incident notice, customer data collection, data retention, and agent removal when the service contract ends.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:59:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [LOLRMM ImmyBot record](https://lolrmm.io/tools/immybot/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Agent installation](https://docs.immy.bot/Documentation/HowToGuides/agent-installation) (first party)
- [Signer FAQ](https://www.immy.bot/documentation/frequently-asked-questions/faq/) (first party)
- [LOLRMM contributor issue](https://github.com/magicsword-io/LOLRMM/issues/135) (third party)
