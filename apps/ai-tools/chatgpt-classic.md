---
title: ChatGPT Classic
slug: chatgpt-classic
category: ai-tools
summary: Legacy Microsoft Store ChatGPT desktop client for conversation, voice, and a companion window, separate from OpenAI's newer Codex-backed Windows app.
vendor: OpenAI
website: https://help.openai.com/en/articles/9982051-using-the-chatgpt-windows-app
updated: '2026-12-07'
updated_utc: '2026-12-07T01:03:00Z'
supported_os:
- name: Windows
  scope: Legacy ChatGPT Classic Microsoft Store MSIX, product 9NT1R1C2HH7J; distinct from current OpenAI.Codex Store product 9PLM9XGG6VKS.
  source: https://help.openai.com/en/articles/9982051-using-the-chatgpt-windows-app
  source_party: first-party
indicators:
  binaries:
  - value: ChatGPT Classic.exe
    role: Main process observed in a clean test of the exact legacy Store product
    source: https://mole.fit/windows/tested-apps/chatgpt
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\OpenAI.ChatGPT-Desktop_
    role: Versioned legacy Store package root prefix, observed with ChatGPT Classic.exe
    source: https://www.freefixer.com/library/file/ChatGPT%20Classic.exe-323470/
    source_party: third-party
  domains:
  - value: chatgpt.com
    role: Shared ChatGPT web service; also used by browsers and the newer app, so context only
    detect: false
    source: https://chatgpt.com/
    source_party: first-party
  certificates: []
recent_research: []
---

# ChatGPT Classic

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ChatGPT+Classic). No exact CPE was verified for the legacy ChatGPT Classic Store package; third-party wrappers and the newer Windows app are excluded.

## Application brief

[OpenAI's Windows help article](https://help.openai.com/en/articles/9982051-using-the-chatgpt-windows-app) explicitly identifies these instructions as covering **ChatGPT Classic for Windows** and gives Store product ID `9NT1R1C2HH7J`. The older desktop client offers ChatGPT conversations and a companion window through a Windows application. It does not establish local Codex agent execution; OpenAI's [current Windows deployment guide](https://learn.chatgpt.com/docs/enterprise/windows-deployment) maps a different Store ID, `9PLM9XGG6VKS`, to the newer `OpenAI.Codex` package. The two packages can coexist and need separate detection logic.

## Endpoint footprint

In a [September 2026 clean Windows test](https://mole.fit/windows/tested-apps/chatgpt) (Third party), the exact Store ID `9NT1R1C2HH7J` ran four `ChatGPT Classic.exe` processes and created `%LOCALAPPDATA%\Packages\OpenAI.ChatGPT-Desktop_2p2nqsd0c76g0` for settings/cache. A [file inventory](https://www.freefixer.com/library/file/ChatGPT%20Classic.exe-323470/) (Third party) places `ChatGPT Classic.exe` in `C:\Program Files\WindowsApps\OpenAI.ChatGPT-Desktop_1.2026.190.0_x64__2p2nqsd0c76g0\app\`. The detection uses the version-independent `OpenAI.ChatGPT-Desktop_` root. The per-user package folder is useful during an authorized investigation but is not a process image path and is not a standalone detector.

The [Mole test](https://mole.fit/windows/tested-apps/chatgpt) observed a startup entry, a `chatgpt` URI registration, and a Windows firewall rule named `ChatGPT Classic`; those are corroborating artifacts, not proof of signed-in use. `ChatGPT.exe` in an `OpenAI.Codex_` folder belongs to the separate current client and is deliberately excluded from this profile.

## Operating system support

This profile covers the legacy [Windows Store package](https://help.openai.com/en/articles/9982051-using-the-chatgpt-windows-app). ChatGPT web access and the current Windows and macOS desktop products have distinct binaries and presence signals. The Store product ID and AppX package family should be checked together when comparing inventory across versions.

## Network telemetry

`chatgpt.com` is the official service entry point but is also visited by ordinary browsers and other OpenAI clients. It is context only, not an attribution rule for the Classic process. Correlate `ChatGPT Classic.exe` process-bound network events with authenticated proxy logs and package identity. The reviewed sources do not support a complete, version-stable hostname allowlist for this client.

## Signing certificates

A [third-party file inventory](https://www.freefixer.com/library/file/ChatGPT%20Classic.exe-323470/) reports its observed version 1.2026.190 `ChatGPT Classic.exe` as unsigned. That is a file-level observation and does not establish the signing state of the Store MSIX container or every release. No certificate subject, serial, fingerprint, or current installer signer for the package was verified. Assess the installed package signature and hash before policy use.

## Company and iconography

[OpenAI's 2015 founding and San Francisco origin](https://openai.com/global-affairs/testimony-of-sam-altman-before-the-us-senate/) are documented by the company. Its [structure page](https://openai.com/our-structure/) describes the nonprofit/public-benefit-corporation arrangement; the contracting entity for an organization depends on its service agreement. The [Store listing](https://www.microsoft.com/en-us/p/chatgpt-classic/9nt1r1c2hh7j) and OpenAI help article are the references for the Classic icon and name. They should not be replaced with the current Codex-backed app's package artwork.

## Analyst notes

Use the `OpenAI.ChatGPT-Desktop` package family and `ChatGPT Classic.exe` path to distinguish this client from the newer `OpenAI.Codex` package. A `chatgpt.com` DNS hit alone can be browser traffic. Presence does not prove login, content transfer, or local agent execution. A copied executable or counterfeit installer can share the same name; verify package registration, signer, hash, source, and user context.

## TPRM intake considerations

**Potential risk.** Classic can display and submit prompts, files, and conversation content to an external service. Its local cache and startup behavior need endpoint review. The newer Windows app has additional local development and agent capabilities that should not be imputed to Classic based on a name match.

**Questions and evidence to request.** Identify the business owner, account tier, approved users and data classes, SSO/MFA controls, retention and training settings, audit export, privacy terms, subprocessors, region, and incident notification. Confirm whether Classic remains supported for the organization, its update channel, approved Store ID, package family, signature, version, and offboarding of local cache and user access. Review connected services and file-upload policy with the actual tenant configuration rather than the public Store listing alone.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware research from the past six months was verified as specifically involving the official ChatGPT Classic Store package. Reports about counterfeit ChatGPT installers or the newer Codex-backed desktop client are outside this package's scope unless the exact identity is established.

## Sources

- [OpenAI ChatGPT Classic Windows help and Store ID](https://help.openai.com/en/articles/9982051-using-the-chatgpt-windows-app) (First party)
- [Current Windows app deployment and separate ID](https://learn.chatgpt.com/docs/enterprise/windows-deployment) (First party)
- [Clean test of Classic process and user-data folder](https://mole.fit/windows/tested-apps/chatgpt) (Third party)
- [Classic executable path and file-level signature observation](https://www.freefixer.com/library/file/ChatGPT%20Classic.exe-323470/) (Third party)
- [OpenAI company origin](https://openai.com/global-affairs/testimony-of-sam-altman-before-the-us-senate/) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ChatGPT+Classic) (Third party)
