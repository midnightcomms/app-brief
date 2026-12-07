---
title: Claude Desktop for Windows
slug: claude-desktop-windows
category: ai-tools
summary: Anthropic's Windows desktop client for Claude chat and local workflow integrations.
vendor: Anthropic
website: https://claude.com/download
updated: '2026-12-07'
updated_utc: '2026-12-07T01:02:06Z'
chart_aliases:
- source_type: windows
  source_id: 9P6K58THS811
  name: Claude
  identity_source: https://www.microsoft.com/en-us/p/claude/9p6k58ths811
  corroboration_source: https://claude.com/download
  scope_note: Anthropic's download page lists the Windows desktop app and the Store record uses Claude as its display name.
supported_os:
- name: Windows
  scope: Native Windows MSIX desktop application; Claude web, Claude Code CLI, macOS, and Linux beta have separate footprints.
  source: https://support.claude.com/en/articles/10065433-install-claude-desktop
  source_party: first-party
indicators:
  binaries:
  - value: Claude.exe
    role: Main Windows desktop process observed in an MSIX installation
    source: https://github.com/anthropics/claude-code/issues/59692
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Claude_
    role: Versioned MSIX directory prefix observed in a Claude Desktop support issue
    source: https://github.com/anthropics/claude-code/issues/59692
    source_party: third-party
  domains:
  - value: claude.ai
    role: Official shared web service entry point; browser traffic is not desktop presence
    detect: false
    source: https://claude.ai/
    source_party: first-party
  certificates: []
recent_research:
- title: 'Inside FakeAgent: How a Claude Desktop Malvertising Campaign Hit 29 Organizations with SectopRAT'
  url: https://www.huntress.com/blog/fakeagent-claude-desktop-malvertising-ends-in-dotnet-rat
  published_utc: '2026-07-22'
  scope_note: A malicious public Claude Artifact led users to a counterfeit desktop download named ClaudeDesktop.exe; the official MSIX was not shown to be compromised.
- title: Tricks from the Past deployed via signed ChatGPT and Claude binaries
  url: https://research.checkpoint.com/2026/tricks-from-the-past-deployed-via-signed-chatgpt-and-claude-binaries/
  published_utc: '2026-10-27'
  scope_note: Fake AI installer archives paired a legitimate signed Anthropic executable with a malicious DLL for sideloading; this is not evidence of a compromised official Store package.
---

# Claude Desktop for Windows

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:anthropic:claude_desktop:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Claude%20Desktop). NVD CPE search returns versioned a:anthropic:claude_desktop entries. Match affected editions and installed versions; Claude Code-only and unrelated Claude-named products are excluded. The recent Windows product-mentioned CVEs are not both indexed under this CPE family.

## Application brief

[Claude Desktop](https://support.claude.com/en/articles/10065433-install-claude-desktop) brings Anthropic's assistant to the local computer for chat and document workflows. Depending on account features and configuration, it can interact with local files, desktop extensions, and connected tools. Anthropic's [download page](https://claude.com/download) describes enterprise MSIX deployment on Windows. Installation of Claude.exe identifies a candidate native client; it does not establish which account, connector, or file was used. The Claude Code CLI is a distinct application and can be present independently.

## Endpoint footprint

A [2026 Claude Desktop issue](https://github.com/anthropics/claude-code/issues/59692) (Third party, user-submitted to Anthropic's repository) records running Claude.exe at C:\Program Files\WindowsApps\Claude_1.7196.1.0_x64__pzs8sxrjxfjjc\app\Claude.exe with package family Claude_pzs8sxrjxfjjc. The generated path search uses the version-independent C:\Program Files\WindowsApps\Claude_ prefix. The issue also describes an older per-user Squirrel installation under AppData\Local\AnthropicClaude; that historical path is not promoted to a detector for the current Store listing. Confirm the AppX package family, product ID 9P6K58THS811, version, file hash, and signer on the endpoint.

## Operating system support

Anthropic's [install guide](https://support.claude.com/en/articles/10065433-install-claude-desktop) lists native Claude Desktop on Windows and macOS, plus Linux beta. This profile publishes Windows-specific process and package-path searches only. The browser service and Claude Code CLI must not be inferred from the desktop executable. The [Microsoft Store listing](https://www.microsoft.com/en-us/p/claude/9p6k58ths811) identifies this Windows chart product.

## Network telemetry

The desktop app requires Claude service access, but a complete and stable set of desktop-only hostnames was not established. claude.ai is a shared browser entry point and is listed as context only. The generated network activity hunt pivots from Claude.exe to observed destination URL, IP, port, and protocol. MCP servers, desktop extensions, authentication flows, and user-selected integrations may create other destinations or child-process activity; correlate by process tree, account, and tool configuration.

## Signing certificates

A [November 2026 user-submitted installer report](https://github.com/anthropics/claude-code/issues/106712) (Third party) observed **Anthropic, PBC** as the signer subject on an official downloaded MSIX and bootstrapper after a certificate rollover. It reported an MSIX leaf SHA-1 thumbprint, but no independently verified SHA-256 certificate fingerprint for the installed Claude.exe was available for this profile. The signer name supports a process-plus-signer presence hunt, not a fixed certificate allowlist. Verify Authenticode, chain, installed package identity, and current thumbprint locally. The issue illustrates that legitimate signing keys rotate.

## Company and iconography

[Anthropic](https://www.wikidata.org/wiki/Q116758847) (Third party) is recorded as founded in 2021 in the United States. A [recent SEC filing](https://www.sec.gov/Archives/edgar/data/2130357/000162828026072484/) (Third party host, company filing) identifies Anthropic, PBC and a San Francisco address; procurement should verify the current contracting entity and regional terms. The [official Claude download page](https://claude.com/download) and [Store listing](https://www.microsoft.com/en-us/p/claude/9p6k58ths811) provide the current Claude icon and wordmark reference; no asset is redistributed here.

## Analyst notes

Claude.exe is a short, copyable filename. Require package identity, path, hash, and valid signer before attributing an endpoint hit. In the [FakeAgent campaign](https://www.huntress.com/blog/fakeagent-claude-desktop-malvertising-ends-in-dotnet-rat), the attacker used ClaudeDesktop.exe from a lookalike download path; that name is an investigation lead for the malware case, not a legitimate Claude Desktop indicator. The [Yoba report](https://research.checkpoint.com/2026/tricks-from-the-past-deployed-via-signed-chatgpt-and-claude-binaries/) shows why a valid vendor signature on one executable does not validate adjacent DLLs or the archive's origin.

## TPRM intake considerations

**Potential risk.** Users may place sensitive prompts, files, or project context into the desktop app and authorize integrations that read local or remote data. Desktop extensions and connected tools add permissions beyond a browser visit. Counterfeit installer campaigns make approved distribution and package verification part of vendor intake.

**Questions and evidence to request.**

- Identify the business owner, approved Claude accounts, permitted data classes, desktop extensions, MCP servers, local folders, and connected services.
- Record the Store or official MSIX source, package family, version, signer, update channel, and process for handling certificate rotation, revocation, rollback, and uninstall.
- Review SSO/MFA, workspace roles, audit export, retention and deletion, model training terms, data residency, DPA, subprocessors, incident notification, and support commitments.
- Define controls for malicious public artifacts, lookalike installers, untrusted tool instructions, and offboarding of local files, cached content, and connected credentials.

## CVEs published in the past six months

**Verified NVD product mentions: at least 2.** These CVEs were published from 2026-06-06 through 2026-12-06 UTC and mention this product explicitly; checked 2026-12-06T21:38:48Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-88066](https://nvd.nist.gov/vuln/detail/CVE-2026-88066) | 2026-11-03 | Claude Desktop for Windows before 1.8089.0 could resolve a malicious git.exe in an attacker-controlled project's working directory when opening the repository, executing it with the user's privileges; fixed in 1.8089.0. | 7.5 (v4.0, HIGH) |
| [CVE-2026-86063](https://nvd.nist.gov/vuln/detail/CVE-2026-86063) | 2026-10-13 | Before Claude Code 2.1.179, the shared Claude Code and Claude Desktop plugin installation flow could resolve a SHA-shaped Git branch instead of the pinned commit, allowing a malicious plugin repository to supply different code when a user installed it. | 7.5 (v4.0, HIGH) |

## Threat intelligence and security research

- [Inside FakeAgent: How a Claude Desktop Malvertising Campaign Hit 29 Organizations with SectopRAT](https://www.huntress.com/blog/fakeagent-claude-desktop-malvertising-ends-in-dotnet-rat) — Huntress, 2026-07-22 (Third party). A malicious public Artifact redirected users to a counterfeit ClaudeDesktop.exe; the official desktop package was not implicated.
- [Tricks from the Past deployed via signed ChatGPT and Claude binaries](https://research.checkpoint.com/2026/tricks-from-the-past-deployed-via-signed-chatgpt-and-claude-binaries/) — Check Point Research, 2026-10-27 (Third party). Fake AI installers reused signed vendor binaries with malicious DLLs; treat signature, archive, and download source as separate evidence.

## Sources

- [Claude Desktop download and MSIX distribution](https://claude.com/download) (First party)
- [Claude Desktop operating system support](https://support.claude.com/en/articles/10065433-install-claude-desktop) (First party)
- [Microsoft Store product](https://www.microsoft.com/en-us/p/claude/9p6k58ths811) (First party store)
- [Observed Windows process and MSIX package](https://github.com/anthropics/claude-code/issues/59692) (Third party, user-submitted)
- [Observed MSIX signer and certificate rotation](https://github.com/anthropics/claude-code/issues/106712) (Third party, user-submitted)
- [Anthropic company entry](https://www.wikidata.org/wiki/Q116758847) (Third party)
- [Anthropic SEC filing](https://www.sec.gov/Archives/edgar/data/2130357/000162828026072484/) (Third party host, company filing)
- [Huntress FakeAgent research](https://www.huntress.com/blog/fakeagent-claude-desktop-malvertising-ends-in-dotnet-rat) (Third party)
- [Check Point Yoba research](https://research.checkpoint.com/2026/tricks-from-the-past-deployed-via-signed-chatgpt-and-claude-binaries/) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Claude) (Third party)
