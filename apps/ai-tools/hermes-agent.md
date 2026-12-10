---
title: Hermes Agent
slug: hermes-agent
category: ai-tools
summary: Local and cloud AI agent with desktop, CLI, messaging, browser, and tool execution surfaces.
vendor: Nous Research Inc.
website: https://hermesagent.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store MSIX ID 9PMXK8CZC7KR on Windows 11 22H2 or later; script/bootstrap installs have different paths.
  source: https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/windows-native.md
  source_party: first-party
- name: macOS
  scope: Vendor desktop and CLI channels exist; no sampled Mac desktop executable path is promoted in this Windows Store chart brief.
  source: https://hermesagent.com/
  source_party: first-party
- name: Linux
  scope: Vendor CLI and gateway are supported; no official Linux Store package is inferred from the Windows chart identity.
  source: https://hermesagent.com/
  source_party: first-party
indicators:
  binaries:
  - value: Hermes Agent.exe
    role: Main Windows Store desktop executable observed under the Nous Research MSIX package family
    source: https://github.com/NousResearch/hermes-agent/issues/166430
    source_party: third-party
  - value: python.exe
    role: Bundled runtime process observed under the same Hermes Store MSIX family; only useful with the package path guard
    source: https://github.com/NousResearch/hermes-agent/issues/166430
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\NousResearchInc.HermesAgent_
    role: Version-independent Windows Store package family prefix observed for both desktop and bundled runtime processes
    source: https://github.com/NousResearch/hermes-agent/issues/166430
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths: []
  Linux:
    processes: []
    paths: []
recent_research:
- title: Bot Desktop screen env file from the terminal backend sets arbitrary environment variables for agent-machine processes
  url: https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-p22p-9ph6-gmrh
  published_utc: '2026-11-19'
  scope_note: Affects agent 0.21.6 through 0.23.1 only with Bot Desktop in a supported non-local terminal backend; fixed in 0.23.2. Exact Store bundle version requires verification.
- title: 'Messaging gateway: any allowed chat user could run host shell commands through /goal gate add'
  url: https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-8hwc-9vw4-p6q9
  published_utc: '2026-12-02'
  scope_note: Affects configured messaging gateway users on older releases; the advisory explicitly excludes local CLI, TUI, and Desktop use.
---

# Hermes Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Hermes%20Agent%20Nous%20Research). Exact Nous Research Hermes Agent CPE search returned zero candidates on 2026-12-10. Three NVD CVE descriptions explicitly name the Hermes Agent family, but their feature and version preconditions do not prove that the reviewed Windows Store MSIX build is affected.

## Application brief

[Hermes Agent](https://hermesagent.com/) is Nous Research's open-source AI agent. It runs tool-using workflows through a desktop interface, terminal, web portal, and configured messaging channels. The agent can browse, execute commands, call connected tools, remember prior work, write skills, schedule tasks, and delegate work. The Windows [MSIX documentation](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/windows-native.md) describes a self-contained Store build with Python, Node, dependencies, and prebuilt interfaces, distinct from its source-script and bootstrap-installer channels. Presence of the desktop app does not establish which provider, tools, integrations, or messaging gateway are configured.

## Operating system support

- **Windows:** The [Microsoft Store listing](https://apps.microsoft.com/detail/9pmxk8czc7kr) is exact ID **9PMXK8CZC7KR** by **Nous Research Inc.** The [vendor's Windows guide](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/windows-native.md) says the Store MSIX requires Windows 11 22H2 or later; older Windows can use a different source-script install. Store and sideload packages update through separate mechanisms.
- **macOS:** The [vendor site](https://hermesagent.com/) offers a Mac desktop app and CLI. A third-party [enterprise data-risk analysis](https://jazz.security/dlp-explained/dlp-basics/is-hermes-agent-safe-for-company-data/) names `Hermes.app`, but an exact current Mac bundle executable/path was not verified for this card, so no Mac process detection is generated.
- **Linux:** The vendor offers a CLI/gateway installation; it is not the Windows Store MSIX. No Linux process/path selector is promoted in this review.

## Endpoint footprint

A [December 2026 issue in the vendor's repository](https://github.com/NousResearch/hermes-agent/issues/166430) shows `Hermes Agent.exe` and a bundled `python.exe` inside `C:\Program Files\WindowsApps\NousResearchInc.HermesAgent_<version>_x64__sznbd6dv1j3v4\app\...`. The observed package version changes with updates, so the generated Windows hunts require a process name **and** the stable `NousResearchInc.HermesAgent_` WindowsApps prefix. `python.exe` is intentionally scoped to that package; a generic Python process is not a Hermes indicator. The source [Windows guide](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/windows-native.md) also documents execution aliases `hermes`, `hermes-agent`, and `hermes-acp`, which may resolve differently when another install claims the same alias. The separate `Hermes-Setup.exe` bootstrapper and `%LOCALAPPDATA%\hermes` source installs are not treated as the Store package.

The macOS desktop process and installed bundle path remain unverified here. Linux CLI and gateway paths likewise require separate package-specific review.

## Network telemetry

Depending on configuration, Hermes can reach model providers, Nous Portal, messaging platforms, web-search services, a cloud browser, local or remote gateways, and user-selected websites. A [vendor site](https://hermesagent.com/) describes web, desktop, CLI, and chat-channel access, while the [Windows guide](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/windows-native.md) distinguishes bundled and source installs. No single hostname uniquely proves Windows Store app presence. Correlate destination, authenticated account, configured tool/provider, and the path-guarded initiating process; review outbound content separately from product presence.

## Signing certificates

The Store displays **Nous Research Inc.** as publisher. The vendor calls its MSIX signed, but no current Store package leaf subject, serial, fingerprint, chain, or exact `Hermes Agent.exe` Authenticode sample was verified here. The package family is an installation identity, not a certificate. Inspect the installed MSIX and process signatures before generating a signer detector.

## Company and iconography

Nous Research says it [formed in **2023**](https://nousresearch.com/a-note-on-our-fundraise). A [California corporate-record aggregator](https://www.bizprofile.net/ca/saratoga/nous-research-inc) and [company profile](https://stockanalysis.com/private/nous-research/) establish **United States** company origin. The vendor site shows Hermes' blue/purple agent mark and Nous Research branding. Those graphics can be copied, so use the exact Store ID, package family, publisher, and verified signature for authenticity checks.

## Analyst notes

For Store ID 9PMXK8CZC7KR, `Hermes Agent.exe` or the bundled `python.exe` under `NousResearchInc.HermesAgent_` is a Windows presence lead. A process hit says nothing about granted file access, connected accounts, active gateway, or data sent to a model. Investigate child processes, configured backends, tool grants, account logs, and package version. The [vendor issue](https://github.com/NousResearch/hermes-agent/issues/166430) reports a versioned firewall-rule behavior; verify local network exposure and firewall state on affected deployments.

## TPRM intake considerations

**Potential risk.** This is an autonomous, tool-using agent with potential access to local files, terminal commands, browsers, credentials, SaaS connectors, and messaging channels. Prompt injection in content it reads, overly broad tool grants, untrusted skills, and remote-gateway access can turn ordinary use into data exposure or unauthorized actions. Store packaging does not limit what a configured agent can do after launch.

**Questions and evidence to request.** Identify approved use cases, data classifications, model and tool providers, residency and retention, local versus cloud execution, prompt/tool logging, secrets storage, backend isolation, browser and terminal permissions, messaging/webhook allowlists, human approval gates, skill/plugin provenance, update channel, build/version attestation, signer, vulnerability response, incident contacts, and revocation/offboarding. Test controls against the published conditional gateway and Bot Desktop advisories.

## CVEs published in the past six months

**Verified NVD product mentions: at least 3.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T13:26:50Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-144411](https://nvd.nist.gov/vuln/detail/CVE-2026-144411) | 2026-12-08 | An allowed messaging sender could add a goal quality gate that later executed a shell command with gateway user privileges. | 7.2 (v3.1, HIGH) |
| [CVE-2026-130164](https://nvd.nist.gov/vuln/detail/CVE-2026-130164) | 2026-11-23 | A writable Bot Desktop environment file in a supported non-local terminal backend could inject environment variables into agent-machine child processes. | 7.8 (v3.1, HIGH) |
| [CVE-2026-114463](https://nvd.nist.gov/vuln/detail/CVE-2026-114463) | 2026-10-21 | Webhook route names containing a colon could resolve a caller's authenticated lower-privilege route to another route's higher-privilege toolsets. | 7.5 (v3.1, HIGH) |

## Threat intelligence and security research

- [Bot Desktop screen env file from the terminal backend sets arbitrary environment variables for agent-machine processes](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-p22p-9ph6-gmrh), published 2026-11-19. Vendor advisory for a conditional sandbox boundary escape.
- [Messaging gateway: any allowed chat user could run host shell commands through /goal gate add](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-8hwc-9vw4-p6q9), published 2026-12-02. Vendor advisory for an older configured gateway; local desktop use excluded.

## Sources

- [Vendor product overview and platform channels](https://hermesagent.com/) (First party)
- [Vendor Windows MSIX and Store-channel documentation](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/windows-native.md) (First party)
- [Exact Microsoft Store product](https://apps.microsoft.com/detail/9pmxk8czc7kr) (First party distribution listing)
- [Observed Store package path and processes](https://github.com/NousResearch/hermes-agent/issues/166430) (Third party report in vendor repository)
- [Independent exact Store ID and product identity](https://jazz.security/dlp-explained/dlp-basics/is-hermes-agent-safe-for-company-data/) (Third party)
- [Nous Research formation year](https://nousresearch.com/a-note-on-our-fundraise) (First party)
- [Corporate registration location](https://www.bizprofile.net/ca/saratoga/nous-research-inc) (Third party aggregation of government record)
- [Webhook authorization vendor fix](https://github.com/NousResearch/hermes-agent/pull/115285) (First party)
- [Bot Desktop advisory](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-p22p-9ph6-gmrh) (First party)
- [Messaging gateway advisory](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-8hwc-9vw4-p6q9) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Hermes%20Agent%20Nous%20Research) (Third party)
