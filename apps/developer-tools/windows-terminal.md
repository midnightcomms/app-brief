---
title: Windows Terminal
slug: windows-terminal
category: developer-tools
summary: Microsoft's Windows terminal host for PowerShell, Command Prompt, SSH, and WSL shells, with tabs, panes, profiles, and configurable command-line sessions.
vendor: Microsoft Corporation
website: https://learn.microsoft.com/windows/terminal/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Stable Microsoft Store product 9N0DX20HK701 and package family Microsoft.WindowsTerminal_; Preview and portable distributions use different identities or locations.
  source: https://github.com/microsoft/terminal/issues/2429
  source_party: third-party
indicators:
  binaries:
  - value: WindowsTerminal.exe
    role: Stable Store app image observed in an application crash event for product 9N0DX20HK701
    source: https://github.com/microsoft/terminal/issues/2429
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.WindowsTerminal_
    role: Stable Microsoft Store package-family prefix; version and architecture vary
    source: https://github.com/microsoft/terminal/issues/2429
    source_party: third-party
  domains: []
  certificates: []
recent_research:
- title: TerminalFix campaign deploys a reverse tunnel through multistage intrusion
  url: https://www.microsoft.com/en-us/security/blog/2026/08/28/terminalfix-campaign-deploys-reverse-tunnel-through-multistage-intrusion/
  published_utc: '2026-08-28'
  scope_note: Microsoft observed a social-engineering campaign that instructed users to paste PowerShell into Windows Terminal or PowerShell; this is abuse of a legitimate command host, not evidence of a compromised Terminal installation.
---

# Windows Terminal

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Windows%20Terminal). The application CPE criteria occur in NVD's Microsoft CNA CVE configuration, but an exact current application CPE dictionary entry was not returned by keyword search. Confirm the stable Store build and affected versions.

## Application brief

[Microsoft's Terminal repository](https://github.com/microsoft/terminal) describes a graphical host for console and command-line programs. Windows Terminal renders shells such as PowerShell, Command Prompt, WSL distributions, and SSH clients in tabs or panes, while profiles and JSON settings control launches, appearance, and keyboard behavior. It is a host for child programs: seeing `WindowsTerminal.exe` shows a Terminal session, not what a user ran inside it. Child process creation, command lines, script block logging, and network events are needed to assess activity. The exact stable Store identity is **9N0DX20HK701**, corroborated by the [product-linked install event and executable path](https://github.com/microsoft/terminal/issues/2429).

## Operating system support

- **Windows:** Microsoft [documents Store installation](https://learn.microsoft.com/en-us/windows/terminal/install) and default-terminal support on Windows 11 and supported Windows 10 builds. The reviewed endpoint artifacts are from the stable Store package, not the Preview package, portable ZIP, or third-party package-manager builds. Windows Terminal is not a native macOS or Linux application; it can host WSL shell sessions running Linux userland.

## Endpoint footprint

A [user-reported Store update failure in Microsoft's project tracker](https://github.com/microsoft/terminal/issues/2429) links `9N0DX20HK701-Microsoft.WindowsTerminal` to a `WindowsTerminal.exe` crash and the installed executable path `C:\Program Files\WindowsApps\Microsoft.WindowsTerminal_0.2.1831.0_x64__8wekyb3d8bbwe\WindowsTerminal.exe`. Microsoft's [installation guide](https://learn.microsoft.com/en-us/windows/terminal/install) independently identifies the stable package's settings root as `%LOCALAPPDATA%\Packages\Microsoft.WindowsTerminal_8wekyb3d8bbwe\LocalState`, distinct from `Microsoft.WindowsTerminalPreview_`. Generated presence detections pair the main executable name with the stable `Microsoft.WindowsTerminal_` install prefix; that avoids interpreting `wt.exe` aliases, Preview installations, or arbitrary renamed copies as this exact Store package. The issue's image path is historical; confirm the current package version and signature locally.

## Network telemetry

The Terminal host does not imply a fixed outbound destination. A child PowerShell, SSH, WSL, package manager, or cloud-shell session may contact different services according to the user's command. No domain was promoted to a Windows Terminal presence indicator. Correlate network events with the actual initiating child image and parent Terminal process tree; a Terminal host event alone is insufficient to attribute traffic.

## Signing certificates

The [Store identity and Microsoft source repository](https://github.com/microsoft/terminal) establish **Microsoft Corporation** as publisher, but no current installed package signature subject, serial, issuer, or fingerprint was sampled. This publisher name is not a measured code-signing certificate. Verify the installed stable package and signer on representative managed devices before making a signer rule.

## Company and iconography

Microsoft [dates its founding to 1975 in Albuquerque, New Mexico](https://news.microsoft.com/microsoft-50/), establishing **United States** origin. The project repository contains the Terminal brand assets; its dark terminal-window icon with a prompt glyph is useful for visual recognition but not an identity test. Store ID, package family, and signed installed image are stronger identifiers than a shortcut icon. The publicly developed Terminal project is separate from the older Windows Console Host (`conhost.exe`) and from the Preview Store package.

## Analyst notes

Windows Terminal can be the default terminal on supported Windows builds, so expected presence may be broad. A process/path hit is a software-presence lead and should not be classified as an attack. `wt.exe` is an app execution alias and does not necessarily identify the running image. For command execution investigations, pivot from Terminal's process tree to PowerShell, `cmd.exe`, WSL, SSH, and launched binaries, then apply command and network context. The July 2026 CVEs make installed version and update channel material for risk decisions.

## TPRM intake considerations

**Potential risk.** Terminal can launch arbitrary local and remote administration tools and display or store command history through its hosted shells. The product itself does not confer extra privilege, but it can make privileged sessions, clipboard paste, SSH, WSL, and cloud workflows easier to access. A security review should distinguish the host from the shell and from user scripts.

**Questions and evidence to request.** Identify managed deployment and update channel, allowed shells and profiles, administrative account policy, paste warning settings, logging of child commands and remote sessions, SSH key handling, WSL access, clipboard controls, installed version, and package signature. Review Terminal security updates separately from Windows OS and PowerShell patch levels.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 2.** The publisher's linked advisories assign these CVE IDs in the 2026-06-10 through 2026-12-10 UTC publication window; checked 2026-12-10T13:52:23Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-59117](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-59117) | 2026-07-16 | Integer overflow or wraparound in Windows Terminal can allow code execution over a network with user interaction; Microsoft lists app versions before 1.24.11321.0 as affected. [Vendor confirmation](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-59117) | 7.5 (v3.1, HIGH) |
| [CVE-2026-54124](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-54124) | 2026-07-14 | Integer overflow or wraparound in Windows Terminal can allow local code execution with user interaction; Microsoft lists app versions before 1.24.11321.0 as affected. [Vendor confirmation](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-54124) | 7.8 (v3.1, HIGH) |

## Threat intelligence and security research

[Microsoft Threat Intelligence's “TerminalFix campaign deploys a reverse tunnel through multistage intrusion”](https://www.microsoft.com/en-us/security/blog/2026/08/28/terminalfix-campaign-deploys-reverse-tunnel-through-multistage-intrusion/) (2026-08-28) reports fake CAPTCHA instructions that direct users to paste malicious PowerShell into Windows Terminal or PowerShell. The campaign later uses DLL sideloading and a reverse tunnel. This is a user-execution tactic, not exploitation of either Windows Terminal CVE; its attacker domains and payload files are not legitimate product network indicators. Hunt child PowerShell commands and subsequent behavior using the linked research.

## Sources

- [Microsoft Terminal repository and distribution guidance](https://github.com/microsoft/terminal) (First party)
- [Microsoft Store ID, observed stable executable and package path](https://github.com/microsoft/terminal/issues/2429) (Third-party issue report in first-party project)
- [Microsoft Windows Terminal installation and stable settings path](https://learn.microsoft.com/en-us/windows/terminal/install) (First party)
- [NVD Windows Terminal CPE keyword query](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Windows%20Terminal) (Third party)
- [NVD CVE-2026-54124](https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2026-54124) (Third party, Microsoft CNA record)
- [NVD CVE-2026-59117](https://nvd.nist.gov/vuln/detail/CVE-2026-59117) (Third party, Microsoft CNA record)
- [Microsoft TerminalFix research](https://www.microsoft.com/en-us/security/blog/2026/08/28/terminalfix-campaign-deploys-reverse-tunnel-through-multistage-intrusion/) (First party)
- [Microsoft founding history](https://news.microsoft.com/microsoft-50/) (First party)
