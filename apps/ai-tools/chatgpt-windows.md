---
title: ChatGPT for Windows
slug: chatgpt-windows
category: ai-tools
summary: Current Windows Store desktop client for ChatGPT Chat, Work, and Codex workflows.
vendor: OpenAI
website: https://chatgpt.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T15:03:05Z'
chart_aliases:
- source_type: windows
  source_id: 9PLM9XGG6VKS
  name: ChatGPT
  identity_source: https://www.microsoft.com/en-us/p/chatgpt/9plm9xgg6vks
  corroboration_source: https://learn.chatgpt.com/docs/enterprise/windows-deployment
  scope_note: OpenAI identifies Store product 9PLM9XGG6VKS as the current Windows desktop app; ChatGPT Classic is separate.
supported_os:
- name: Windows
  scope: Current x64 and Arm64 MSIX desktop client, distinct from ChatGPT Classic and browser access.
  source: https://learn.chatgpt.com/docs/enterprise/windows-deployment
  source_party: first-party
indicators:
  binaries:
  - value: ChatGPT.exe
    role: Main Store application executable observed in a 2026 OpenAI repository issue
    source: https://github.com/openai/codex/issues/36272
    source_party: third-party
  - value: codex-windows-sandbox-setup.exe
    role: Optional one-time sandbox setup helper observed in the same Store package
    detect: false
    source: https://github.com/openai/codex/issues/36272
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\OpenAI.Codex_
    role: Versioned Store package directory prefix observed with product 9PLM9XGG6VKS
    source: https://github.com/openai/codex/issues/36272
    source_party: third-party
  domains:
  - value: chatgpt.com
    role: Shared ChatGPT service entry point; also used by browsers, so context only
    detect: false
    source: https://chatgpt.com/
    source_party: first-party
  certificates: []
recent_research:
- title: Tricks from the Past deployed via signed ChatGPT and Claude binaries
  url: https://research.checkpoint.com/2026/tricks-from-the-past-deployed-via-signed-chatgpt-and-claude-binaries/
  published_utc: '2026-10-27'
  scope_note: Check Point describes fake AI installers pairing legitimate signed vendor executables with malicious DLLs; this is distributor impersonation and sideloading, not a compromise of the official Store package.
---

# ChatGPT for Windows

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ChatGPT). No exact NVD CPE was verified for OpenAI's current Windows Store desktop app; third-party ChatGPT wrappers and plugins are excluded.

## Application brief

OpenAI's [current ChatGPT desktop app](https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app) combines Chat, Work, and Codex in a Windows client. Its [Windows documentation](https://learn.chatgpt.com/docs/windows/windows-app) describes native PowerShell and Windows sandbox workflows, optional WSL2 use, worktrees, Git features, local files, a built-in browser, plugins, and skills. These capabilities make the local app more than a browser shortcut: depending on user permissions and managed configuration, an agent can read project files, run commands, use connected services, and retain conversation and task state. A process hit establishes a candidate installation, not account use or permission scope. OpenAI's [deployment guide](https://learn.chatgpt.com/docs/enterprise/windows-deployment) maps Microsoft Store product `9PLM9XGG6VKS` to the current app and package identity `OpenAI.Codex`; `ChatGPT Classic` has a separate product listing and is not covered by this brief.

## Endpoint footprint

A [July 2026 issue in OpenAI's Codex repository](https://github.com/openai/codex/issues/36272) (Third party, user-submitted) records the Store package `OpenAI.Codex_26.721.11231.0_x64__2p2nqsd0c76g0` and main image `C:\Program Files\WindowsApps\OpenAI.Codex_26.721.11231.0_x64__2p2nqsd0c76g0\app\ChatGPT.exe`. It also observes `codex-windows-sandbox-setup.exe` below that package's `app\resources` during first-run setup. The generated detector uses a version-independent package prefix and `ChatGPT.exe`; the sandbox helper is listed for context and excluded from standalone presence searches. The [official deployment guide](https://learn.chatgpt.com/docs/enterprise/windows-deployment) recommends Microsoft Store or the x64/Arm64 MSIX and specifies `OpenAI.Codex` for package inventory. The product ID and package family are stronger corroborators than the generic filename alone.

OpenAI's [Windows guide](https://learn.chatgpt.com/docs/windows/windows-app) also identifies `%USERPROFILE%\.codex` as the native Codex home for configuration, authentication, and sessions. This is user data, not a process image location, and may be shared with the CLI; it is not used as a detector. Inspect it only under an authorized endpoint investigation and avoid collecting prompt or credential contents by default.

## Operating system support

This profile covers the [Windows desktop app](https://learn.chatgpt.com/docs/enterprise/windows-deployment) on x64 or Arm64 devices. OpenAI also ships a [macOS desktop app](https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app), but its bundle, executable, and signature require a separate platform review. ChatGPT in a browser does not prove that either desktop app is installed. The older Windows [ChatGPT Classic](https://help.openai.com/en/articles/9982051-using-the-chatgpt-windows-app) has its own Store identity and behavior.

## Network telemetry

The app requires online access to use ChatGPT even when deployed from an [offline MSIX](https://learn.chatgpt.com/docs/enterprise/windows-deployment). `chatgpt.com` is a confirmed service entry point, but it is shared with browsers and does not uniquely identify desktop traffic; the generated network activity query pivots from `ChatGPT.exe` instead of asserting an unverified fixed backend hostname set. Authentication, embedded browser, plugins, agent commands, and connected services can produce traffic in other processes. OpenAI's [managed configuration](https://learn.chatgpt.com/docs/enterprise/managed-configuration) offers desktop application network controls, but it explicitly distinguishes them from command networking and native module traffic. Correlate destination, process tree, user, account, and policy state.

## Signing certificates

OpenAI's [enterprise deployment guide](https://learn.chatgpt.com/docs/enterprise/windows-deployment) describes a Store-signed MSIX, but the current installed `ChatGPT.exe` certificate subject, serial, and fingerprint were not independently verified in the reviewed sources. [Check Point's Yoba report](https://research.checkpoint.com/2026/tricks-from-the-past-deployed-via-signed-chatgpt-and-claude-binaries/) (Third party) identifies legitimate **OpenAI-signed** `Setup.exe` files reused in counterfeit AI packages. That observation applies to the separate installer file, not automatically to this Store image. A valid signer alone is insufficient: investigate a signed executable paired with an unexpected adjacent DLL and verify the full package identity and provenance.

## Company and iconography

[OpenAI's Senate testimony](https://openai.com/global-affairs/testimony-of-sam-altman-before-the-us-senate/) (First party) describes OpenAI as a San Francisco company created in 2015. Its [structure page](https://openai.com/our-structure/) describes the current nonprofit and public benefit corporation structure; procurement should identify the contracting entity for the customer's region and plan. The [official ChatGPT site](https://chatgpt.com/) and [Store listing](https://www.microsoft.com/en-us/p/chatgpt/9plm9xgg6vks) provide current icon and wordmark references. Icon artwork is referenced rather than copied.

## Analyst notes

Use Store product ID `9PLM9XGG6VKS`, `OpenAI.Codex` package inventory, image path, signature, and version together. `ChatGPT.exe` on its own can be copied or impersonated, while `codex.exe` may represent a separately installed CLI and is intentionally excluded. Review the app's configured sandbox and permission mode before inferring what local data or commands it could access. The [Yoba campaign](https://research.checkpoint.com/2026/tricks-from-the-past-deployed-via-signed-chatgpt-and-claude-binaries/) used signed vendor binaries as sideloading hosts in fake downloads; it did not establish a breach of the official Store package.

## TPRM intake considerations

**Potential risk.** The desktop client can handle prompts, files, repositories, browser state, connected services, and agent-executed commands. Risk depends on plan, tenant settings, sandbox mode, approvals, managed network and browser policies, and installed plugins or skills. A signed installer is only one supply-chain control.

**Questions and evidence to request.**

- Identify the business owner, approved users and workspaces, data classes, connected repositories and applications, permitted agent modes, and which commands or network destinations are allowed.
- Review identity, SSO/MFA, account separation, managed configuration, browser and plugin policies, local sandbox mode, audit export, session retention, training settings, data residency, and subprocessor terms.
- Record the approved Store or MSIX source, package family, version, signer thumbprint, update channel, vulnerability response, rollback, and offboarding procedure for both package and local user data.
- Confirm the contracting legal entity, DPA, incident notification, support commitments, service availability, business continuity, and how users report a suspicious installer or skill.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Tricks from the Past deployed via signed ChatGPT and Claude binaries](https://research.checkpoint.com/2026/tricks-from-the-past-deployed-via-signed-chatgpt-and-claude-binaries/) — Check Point Research, 2026-10-27 (Third party). Fake AI software packages used legitimate signed binaries with malicious DLLs for sideloading. This is an impersonation and package-provenance issue; the report does not establish compromise of the official Store app.

## Sources

- [Current ChatGPT desktop transition](https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app) (First party)
- [Windows app deployment and Store ID](https://learn.chatgpt.com/docs/enterprise/windows-deployment) (First party)
- [Windows app capabilities and Codex home](https://learn.chatgpt.com/docs/windows/windows-app) (First party)
- [Managed configuration and network policy](https://learn.chatgpt.com/docs/enterprise/managed-configuration) (First party)
- [OpenAI company origin](https://openai.com/global-affairs/testimony-of-sam-altman-before-the-us-senate/) (First party)
- [OpenAI structure](https://openai.com/our-structure/) (First party)
- [Store package and process observation](https://github.com/openai/codex/issues/36272) (Third party, user-submitted)
- [Check Point Yoba malware research](https://research.checkpoint.com/2026/tricks-from-the-past-deployed-via-signed-chatgpt-and-claude-binaries/) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ChatGPT) (Third party)
