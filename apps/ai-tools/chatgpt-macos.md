---
title: ChatGPT for macOS
slug: chatgpt-macos
category: ai-tools
summary: Current macOS desktop client combining ChatGPT Chat, Work, and Codex workflows.
vendor: OpenAI
website: https://chatgpt.com/
first_party_domains:
- openai.com
updated: '2026-12-07'
updated_utc: '2026-12-07T13:07:35Z'
supported_os:
- name: macOS
  scope: Current unified ChatGPT desktop app for macOS 14 or later on Apple Silicon M1+ or Intel; ChatGPT Classic is a separate, still-supported app.
  source: https://help.openai.com/en/articles/9275200-downloading-the-chatgpt-macos-app
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains:
  - value: chatgpt.com
    role: Shared ChatGPT service and download entry point; browser use alone does not establish installation
    detect: false
    source: https://chatgpt.com/
    source_party: first-party
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: ChatGPT
      role: Main image of the current unified Mac desktop app, observed in a user-submitted 26.930.51102 launch trace
      source: https://github.com/openai/codex/issues/50993
      source_party: third-party
    paths:
    - value: /Applications/ChatGPT.app/Contents/MacOS/ChatGPT
      role: Exact main executable path in a user-submitted 26.930.51102 Mac installation
      source: https://github.com/openai/codex/issues/50993
      source_party: third-party
    - value: /Applications/ChatGPT.app
      role: System Applications bundle candidate recognized by OpenAI's desktop launch code; bundle path alone is context
      detect: false
      source: https://github.com/openai/codex/blob/main/codex-rs/cli/src/desktop_app/mac.rs
      source_party: first-party
recent_research:
- title: macOS security update 26.924
  url: https://learn.chatgpt.com/docs/changelog
  published_utc: '2026-09-25'
  scope_note: OpenAI reports that version 26.924.20706 fixes CVE-2026-100754 on macOS; the notice does not give a CVSS score, technical mechanism, or affected-version range.
- title: 'ChatGPT Lockdown Mode Bypass: Phishing, Malware Delivery, and Silent Data Exfiltration'
  url: https://research.checkpoint.com/2026/chatgpt-lockdown-mode-bypass-phishing-malware-delivery-and-silent-data-exfiltration/
  published_utc: '2026-11-05'
  scope_note: Check Point describes ChatGPT service and desktop preview attack surfaces, and distinguishes ChatGPT Classic behavior; it does not establish compromise of this Mac executable.
---

# ChatGPT for macOS

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ChatGPT). No exact NVD CPE was verified for OpenAI's current unified macOS desktop app (bundle com.openai.codex). ChatGPT Classic, web access, wrappers, and plugins are excluded. A first-party macOS security update names a product-specific CVE separately from CPE matching.

## Application brief

OpenAI's [current ChatGPT macOS app](https://help.openai.com/en/articles/9275200-downloading-the-chatgpt-macos-app) combines Chat, Work, and Codex in one desktop client. In the [transition guide](https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app), OpenAI says the former desktop app is now **ChatGPT Classic**, can coexist with the new app, and continues to receive support. The current app supports conversational work alongside Codex tasks that can use local files, repositories, a browser, and tools subject to user and organization controls. A process hit establishes a candidate installed client, not whether Chat, Work, Codex, or a specific account is in use.

## Endpoint footprint

A [user-submitted October 2026 Mac launch trace in OpenAI's repository](https://github.com/openai/codex/issues/50993) (Third party) identifies the current app's main image as `/Applications/ChatGPT.app/Contents/MacOS/ChatGPT` for version 26.930.51102. That supports the `ChatGPT` process and exact executable path above. OpenAI's [desktop launch source](https://github.com/openai/codex/blob/main/codex-rs/cli/src/desktop_app/mac.rs) (First party) checks candidate `ChatGPT.app` bundles in `/Applications` and the user's Applications folder and requires bundle ID `com.openai.codex` and Team ID `2DC432GLL2`. The observed system path is therefore useful but not exhaustive; user-local installs and retained `Codex.app` naming are possible. The source's test explicitly excludes the Classic bundle identity `com.openai.chat`. Verify bundle ID, signer, version, and path together before classifying a candidate.

OpenAI documents [logs under `~/Library/Logs/com.openai.codex/`](https://learn.chatgpt.com/docs/reference/troubleshooting) and a default [`~/.codex` state root](https://learn.chatgpt.com/docs/config-file/config-advanced). These locations may hold diagnostic, session, or authentication data and are **context only**; neither is an application executable or a reliable standalone presence indicator.

## Operating system support

The [current Mac download guidance](https://help.openai.com/en/articles/9275200-downloading-the-chatgpt-macos-app) specifies macOS 14 or later and either Apple Silicon M1+ or Intel. This brief covers that macOS client. The current [Windows Store desktop app](https://learn.chatgpt.com/docs/enterprise/windows-deployment) has a separate package identity and endpoint brief. Browser access and ChatGPT Classic do not prove this Mac app is installed.

## Network telemetry

`chatgpt.com` is the [shared service and download entry point](https://chatgpt.com/), so a DNS or web event alone cannot prove desktop installation. Correlate outbound HTTPS or WebSocket events with the `ChatGPT` process, full executable path, bundle ID, Team ID, user, and approved account. OpenAI's [managed-configuration guide](https://learn.chatgpt.com/docs/enterprise/managed-configuration) separates desktop app traffic from agent command, browser, and native runtime traffic; connected apps and plugins can introduce other destinations. No complete, stable Mac-only hostname set was verified, so the shared domain is context only and is excluded from generated presence detections.

## Signing certificates

OpenAI's [current macOS allowlist guidance](https://help.openai.com/en/articles/20001159-how-to-add-openai-apps-to-your-macos-application-allowlist) (First party) gives Team ID **`2DC432GLL2`**, signing organization **OpenAI OpCo, LLC**, and certificate SHA-256 fingerprint **`04f747c40a6e9b8739fe59da61cc41d9519544659a1009c5f5629577ed57edd5`**. OpenAI says the signing certificate changed while the Team ID stayed the same. Its [Mac desktop launch code](https://github.com/openai/codex/blob/main/codex-rs/cli/src/desktop_app/mac.rs) verifies an Apple code signature constrained to `com.openai.codex` and that Team ID. Certificate issuer, serial, and expiry were not established from the reviewed source, so this brief does not publish a full certificate indicator. Revalidate the installed file's signature and fingerprint at acquisition time; avoid treating an older rotated fingerprint as current.

## Company and iconography

OpenAI's [Senate testimony](https://openai.com/global-affairs/testimony-of-sam-altman-before-the-us-senate/) (First party) describes the company as created in **2015** in **San Francisco, United States**. Its [structure page](https://openai.com/our-structure/) describes the current organizational structure, while the macOS signing identity names **OpenAI OpCo, LLC**; procurement should confirm the customer's contracting entity. The [official ChatGPT download page](https://chatgpt.com/download/) is the current reference for the app name, icon, and wordmark. Icon artwork is linked, not copied.

## Analyst notes

The strongest local classification combines the `ChatGPT` executable at a reviewed bundle path with `com.openai.codex`, Team ID `2DC432GLL2`, and an expected signed build. The generated process-only search is a lead because a process name can be copied; the path search is more specific to the observed system installation and can miss a user-local bundle. `ChatGPT Classic` and a standalone `codex` CLI are outside this process inventory. OpenAI's [2026-09-25 security update](https://learn.chatgpt.com/docs/changelog) fixes CVE-2026-100754 in Mac version 26.924.20706; confirm an endpoint's installed version before drawing an exposure conclusion.

## TPRM intake considerations

**Potential risk.** Depending on enabled capabilities and user approval, the client can handle prompts, local files and repositories, browser state, connected services, and agent-executed commands. OpenAI's [desktop settings](https://learn.chatgpt.com/docs/app/settings) describe browser permissions and computer-use permissions, including macOS Screen Recording and Accessibility. These grants can materially expand what a compromised account, malicious prompt, plugin, or local process may reach.

**Questions and evidence to request.**

- Identify the business owner, approved users, workspace, data classes, connected repositories and applications, and whether Chat, Work, and Codex are permitted on the same endpoint.
- Review SSO/MFA, account separation, training and retention settings, data residency, subprocessors, DPA, audit access, incident notification, and offboarding of local state.
- Record approved Screen Recording and Accessibility grants, browser and plugin policy, command approval and sandbox modes, managed network configuration, and any policy for skill installation or local file access.
- Require the official download source, bundle ID, Team ID, current certificate fingerprint, update channel, version inventory, rollback plan, and evidence that builds include the macOS security fix.
- Confirm the legal contracting entity and whether ChatGPT Classic is allowed, separately inventoried, or removed.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 1.** The publisher's linked advisories assign these CVE IDs in the 2026-06-06 through 2026-12-06 UTC publication window; checked 2026-12-06T21:34:32Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-100754](https://learn.chatgpt.com/docs/changelog) | 2026-09-25 | OpenAI's macOS security update 26.924 fixed this CVE in desktop app version 26.924.20706; the reviewed notice does not describe the mechanism or affected-version range. [Vendor confirmation](https://learn.chatgpt.com/docs/changelog) | Not scored |

## Threat intelligence and security research

- [macOS security update 26.924](https://learn.chatgpt.com/docs/changelog) — OpenAI, 2026-09-25 (First party). Fixes CVE-2026-100754 in version 26.924.20706; the public notice does not establish an affected-version range or CVSS score.
- [ChatGPT Lockdown Mode Bypass: Phishing, Malware Delivery, and Silent Data Exfiltration](https://research.checkpoint.com/2026/chatgpt-lockdown-mode-bypass-phishing-malware-delivery-and-silent-data-exfiltration/) — Check Point Research, 2026-11-05 (Third party). The report describes ChatGPT service and desktop preview attack surfaces and specifically discusses Classic behavior. It is relevant to agent and content controls, but does not establish compromise of this Mac executable.

## Sources

- [Current Mac download, requirements, and Classic distinction](https://help.openai.com/en/articles/9275200-downloading-the-chatgpt-macos-app) (First party)
- [Unified desktop app transition](https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app) (First party)
- [Current Mac Team ID and signing fingerprint](https://help.openai.com/en/articles/20001159-how-to-add-openai-apps-to-your-macos-application-allowlist) (First party)
- [OpenAI Mac desktop bundle verification source](https://github.com/openai/codex/blob/main/codex-rs/cli/src/desktop_app/mac.rs) (First party)
- [Observed Mac executable and version](https://github.com/openai/codex/issues/50993) (Third party, user-submitted)
- [Desktop settings and permissions](https://learn.chatgpt.com/docs/app/settings) (First party)
- [Managed configuration and network controls](https://learn.chatgpt.com/docs/enterprise/managed-configuration) (First party)
- [OpenAI company origin](https://openai.com/global-affairs/testimony-of-sam-altman-before-the-us-senate/) (First party)
- [OpenAI organizational structure](https://openai.com/our-structure/) (First party)
- [Mac security update and CVE](https://learn.chatgpt.com/docs/changelog) (First party)
- [Check Point ChatGPT Lockdown Mode research](https://research.checkpoint.com/2026/chatgpt-lockdown-mode-bypass-phishing-malware-delivery-and-silent-data-exfiltration/) (Third party)
- [NVD CPE product search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ChatGPT) (Third party)
