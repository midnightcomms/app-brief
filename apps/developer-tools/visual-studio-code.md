---
title: Visual Studio Code
slug: visual-studio-code
category: developer-tools
summary: Extensible code editor with integrated terminal, debugging, source control, and remote development features.
vendor: Microsoft
website: https://code.visualstudio.com/
updated: '2026-12-25'
updated_utc: '2026-12-25T16:40:36Z'
supported_os:
- name: Windows
  scope: Desktop editor; feature and version support follow the linked vendor requirements.
  source: https://code.visualstudio.com/docs/supporting/requirements
- name: macOS
  scope: Desktop editor; feature and version support follow the linked vendor requirements.
  source: https://code.visualstudio.com/docs/supporting/requirements
- name: Linux
  scope: Desktop editor; feature and version support follow the linked vendor requirements.
  source: https://code.visualstudio.com/docs/supporting/requirements
indicators:
  binaries:
  - value: Code.exe
    role: Windows application process
    source: https://github.com/ScoopInstaller/Extras/blob/master/bucket/vscode.json
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Code
      role: Visual Studio Code stable macOS main executable from version 1.110 onward
      source: https://github.com/microsoft/vscode-test/blob/main/lib/util.ts
      source_party: first-party
    - value: Electron
      role: Historical Visual Studio Code macOS main executable before version 1.110; context only
      source: https://github.com/microsoft/vscode-test/blob/main/lib/util.ts
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/Visual Studio Code.app/Contents/MacOS/Code
      role: Current stable macOS executable from version 1.110 onward
      source: https://github.com/microsoft/shell-intune-samples/blob/master/macOS/Apps/Visual%20Studio%20Code/installVSCode.sh
      source_party: first-party
    - value: /Applications/Visual Studio Code.app/Contents/MacOS/Electron
      role: Historical pre-1.110 executable; generic name, context only
      source: https://github.com/microsoft/shell-intune-samples/blob/master/macOS/Apps/Visual%20Studio%20Code/installVSCode.sh
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: code
      role: VS Code executable launched by the Flathub wrapper
      source: https://github.com/flathub/com.visualstudio.code/blob/a4eed917606b3a410f100be715d96dfef1b7657e/code.sh
      source_party: third-party
    paths:
    - value: /app/extra/vscode/code
      role: VS Code executable path invoked by the Flathub wrapper
      source: https://github.com/flathub/com.visualstudio.code/blob/a4eed917606b3a410f100be715d96dfef1b7657e/code.sh
      source_party: third-party
recent_research: []
---

# Visual Studio Code

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:microsoft:visual_studio_code:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Visual+Studio+Code). The reviewed NVD application family identifies Visual Studio Code; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[Visual Studio Code](https://code.visualstudio.com/) is extensible code editor with integrated terminal, debugging, source control, and remote development features. Extensions and workspace tasks can execute code in the developer context and connect to remote environments. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The community package manifest identifies `Code.exe` on Windows. [Review the source](https://github.com/ScoopInstaller/Extras/blob/master/bucket/vscode.json) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, [Microsoft's VS Code test utility](https://github.com/microsoft/vscode-test/blob/main/lib/util.ts) documents the main stable executable rename from `Electron` to `Code` in version 1.110. A [Microsoft deployment script](https://github.com/microsoft/shell-intune-samples/blob/master/macOS/Apps/Visual%20Studio%20Code/installVSCode.sh) checks `/Applications/Visual Studio Code.app/Contents/MacOS/Code` and the historical `Electron` path. The `Code` image and path are the current detection; `Electron` is retained only as legacy context because its basename is generic. The `code` shell command under the app's `Resources/app/bin` directory is a CLI wrapper, not the main macOS process image. Insiders builds use another executable name.

The [Flathub manifest](https://github.com/flathub/com.visualstudio.code/blob/a4eed917606b3a410f100be715d96dfef1b7657e/com.visualstudio.code.yaml) (Third party) builds an unofficial Flatpak from Microsoft's DEB. Its [launcher script](https://github.com/flathub/com.visualstudio.code/blob/a4eed917606b3a410f100be715d96dfef1b7657e/code.sh) runs `code` from `/app/extra/vscode/code`. These are scoped to `com.visualstudio.code`; other Linux packages may use different paths. Correlate process evidence with the Flatpak app ID and package version.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Microsoft** brand. The [official product site](https://code.visualstudio.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Unreviewed extensions, repositories, and remote workspaces can access source code and local credentials. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Source files, extension data, settings sync, repository metadata, and terminal history. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 60.** CVEs published from 2026-06-25 through 2026-12-25 UTC and associated with the mapped CPE family; checked 2026-12-25T16:29:28Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-145694](https://nvd.nist.gov/vuln/detail/CVE-2026-145694) | 2026-12-08 | Improper neutralization of input during web page generation ('cross-site scripting') in Visual Studio Code allows an unauthorized attacker to disclose information locally. | 6.3 (v3.1, MEDIUM) |
| [CVE-2026-139932](https://nvd.nist.gov/vuln/detail/CVE-2026-139932) | 2026-12-08 | Incomplete comparison with missing factors in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 8.2 (v3.1, HIGH) |
| [CVE-2026-139931](https://nvd.nist.gov/vuln/detail/CVE-2026-139931) | 2026-12-08 | Improper control of generation of code ('code injection') in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-139930](https://nvd.nist.gov/vuln/detail/CVE-2026-139930) | 2026-12-08 | Incorrect authorization in Visual Studio Code allows an unauthorized attacker to bypass a security feature locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-139929](https://nvd.nist.gov/vuln/detail/CVE-2026-139929) | 2026-12-08 | Improper neutralization of special elements used in an os command ('os command injection') in Visual Studio Code allows an unauthorized attacker to execute code locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-122789](https://nvd.nist.gov/vuln/detail/CVE-2026-122789) | 2026-12-08 | Improper control of generation of code ('code injection') in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-70094](https://nvd.nist.gov/vuln/detail/CVE-2026-70094) | 2026-11-10 | Untrusted search path in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-121665](https://nvd.nist.gov/vuln/detail/CVE-2026-121665) | 2026-11-10 | Trust boundary violation in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-121664](https://nvd.nist.gov/vuln/detail/CVE-2026-121664) | 2026-11-10 | Improper neutralization of input during web page generation ('cross-site scripting') in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 8.3 (v3.1, HIGH) |
| [CVE-2026-121663](https://nvd.nist.gov/vuln/detail/CVE-2026-121663) | 2026-11-10 | Incomplete list of disallowed inputs in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-121662](https://nvd.nist.gov/vuln/detail/CVE-2026-121662) | 2026-11-10 | Improper neutralization of special elements used in a command ('command injection') in Visual Studio Code allows an unauthorized attacker to execute code locally. | 8.6 (v3.1, HIGH) |
| [CVE-2026-121661](https://nvd.nist.gov/vuln/detail/CVE-2026-121661) | 2026-11-10 | Incomplete list of disallowed inputs in Visual Studio Code allows an unauthorized attacker to bypass a security feature locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-121660](https://nvd.nist.gov/vuln/detail/CVE-2026-121660) | 2026-11-10 | Incomplete list of disallowed inputs in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-120782](https://nvd.nist.gov/vuln/detail/CVE-2026-120782) | 2026-11-10 | Improper control of generation of code ('code injection') in Visual Studio Code allows an unauthorized attacker to bypass a security feature locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-120780](https://nvd.nist.gov/vuln/detail/CVE-2026-120780) | 2026-11-10 | Improper access control in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 8.3 (v3.1, HIGH) |
| [CVE-2026-120779](https://nvd.nist.gov/vuln/detail/CVE-2026-120779) | 2026-11-10 | Improper control of generation of code ('code injection') in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 9.6 (v3.1, CRITICAL) |
| [CVE-2026-119985](https://nvd.nist.gov/vuln/detail/CVE-2026-119985) | 2026-11-10 | Incorrect authorization in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 8.3 (v3.1, HIGH) |
| [CVE-2026-119983](https://nvd.nist.gov/vuln/detail/CVE-2026-119983) | 2026-11-10 | Server-side request forgery (ssrf) in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-119982](https://nvd.nist.gov/vuln/detail/CVE-2026-119982) | 2026-11-10 | Incorrect authorization in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-119981](https://nvd.nist.gov/vuln/detail/CVE-2026-119981) | 2026-11-10 | Missing authentication for critical function in Visual Studio Code allows an authorized attacker to elevate privileges locally. | 7.0 (v3.1, HIGH) |
| [CVE-2026-119976](https://nvd.nist.gov/vuln/detail/CVE-2026-119976) | 2026-11-10 | External control of file name or path in Visual Studio Code - GitHub Pull Requests and Issues Extension allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-119975](https://nvd.nist.gov/vuln/detail/CVE-2026-119975) | 2026-11-10 | Improper neutralization of input during web page generation ('cross-site scripting') in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-114171](https://nvd.nist.gov/vuln/detail/CVE-2026-114171) | 2026-11-10 | User interface (ui) misrepresentation of critical information in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-102236](https://nvd.nist.gov/vuln/detail/CVE-2026-102236) | 2026-11-10 | Improper restriction of rendered ui layers or frames in Visual Studio Code allows an unauthorized attacker to bypass a security feature locally. | 8.6 (v3.1, HIGH) |
| [CVE-2026-102230](https://nvd.nist.gov/vuln/detail/CVE-2026-102230) | 2026-11-10 | Missing authorization in Visual Studio Code allows an unauthorized attacker to disclose information over a network. | 7.4 (v3.1, HIGH) |
| [CVE-2026-70098](https://nvd.nist.gov/vuln/detail/CVE-2026-70098) | 2026-10-13 | Missing authorization in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-69370](https://nvd.nist.gov/vuln/detail/CVE-2026-69370) | 2026-10-13 | Improper neutralization of special elements used in a command ('command injection') in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-102851](https://nvd.nist.gov/vuln/detail/CVE-2026-102851) | 2026-10-13 | Incorrect privilege assignment in Visual Studio Code allows an authorized attacker to bypass a security feature locally. | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-102238](https://nvd.nist.gov/vuln/detail/CVE-2026-102238) | 2026-10-13 | Improper limitation of a pathname to a restricted directory ('path traversal') in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 9.6 (v3.1, CRITICAL) |
| [CVE-2026-102235](https://nvd.nist.gov/vuln/detail/CVE-2026-102235) | 2026-10-13 | Improper encoding or escaping of output in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-102234](https://nvd.nist.gov/vuln/detail/CVE-2026-102234) | 2026-10-13 | Reliance on untrusted inputs in a security decision in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-102233](https://nvd.nist.gov/vuln/detail/CVE-2026-102233) | 2026-10-13 | Missing authorization in Visual Studio Code allows an unauthorized attacker to bypass a security feature locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-102232](https://nvd.nist.gov/vuln/detail/CVE-2026-102232) | 2026-10-13 | Incorrect authorization in Visual Studio Code allows an unauthorized attacker to bypass a security feature locally. | 7.0 (v3.1, HIGH) |
| [CVE-2026-102231](https://nvd.nist.gov/vuln/detail/CVE-2026-102231) | 2026-10-13 | Improper resolution of path equivalence in Visual Studio Code allows an unauthorized attacker to bypass a security feature locally. | 7.7 (v3.1, HIGH) |
| [CVE-2026-102229](https://nvd.nist.gov/vuln/detail/CVE-2026-102229) | 2026-10-13 | Improper limitation of a pathname to a restricted directory ('path traversal') in Visual Studio Code allows an authorized attacker to disclose information over a network. | 6.8 (v3.1, MEDIUM) |
| [CVE-2026-81383](https://nvd.nist.gov/vuln/detail/CVE-2026-81383) | 2026-09-08 | Use of incorrectly-resolved name or reference in Visual Studio Code allows an unauthorized attacker to disclose information over a network. | 7.4 (v3.1, HIGH) |
| [CVE-2026-81381](https://nvd.nist.gov/vuln/detail/CVE-2026-81381) | 2026-09-08 | Insufficiently protected credentials in GitHub Copilot and Visual Studio Code allows an unauthorized attacker to disclose information over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-81380](https://nvd.nist.gov/vuln/detail/CVE-2026-81380) | 2026-09-08 | Improper neutralization of special elements used in a command ('command injection') in GitHub Copilot and Visual Studio Code allows an unauthorized attacker to disclose information over a network. | 5.9 (v3.1, MEDIUM) |
| [CVE-2026-81379](https://nvd.nist.gov/vuln/detail/CVE-2026-81379) | 2026-09-08 | Not failing securely ('failing open') in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 8.2 (v3.1, HIGH) |
| [CVE-2026-81378](https://nvd.nist.gov/vuln/detail/CVE-2026-81378) | 2026-09-08 | Interpretation conflict in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 8.2 (v3.1, HIGH) |
| [CVE-2026-81377](https://nvd.nist.gov/vuln/detail/CVE-2026-81377) | 2026-09-08 | Improper limitation of a pathname to a restricted directory ('path traversal') in Visual Studio Code allows an unauthorized attacker to perform tampering over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-81376](https://nvd.nist.gov/vuln/detail/CVE-2026-81376) | 2026-09-08 | Incomplete comparison with missing factors in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 9.6 (v3.1, CRITICAL) |
| [CVE-2026-81357](https://nvd.nist.gov/vuln/detail/CVE-2026-81357) | 2026-09-08 | Server-side request forgery (ssrf) in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 8.2 (v3.1, HIGH) |
| [CVE-2026-81356](https://nvd.nist.gov/vuln/detail/CVE-2026-81356) | 2026-09-08 | Inconsistent interpretation of http requests ('http request/response smuggling') in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 8.2 (v3.1, HIGH) |
| [CVE-2026-78462](https://nvd.nist.gov/vuln/detail/CVE-2026-78462) | 2026-09-08 | Authorization bypass through user-controlled key in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-78461](https://nvd.nist.gov/vuln/detail/CVE-2026-78461) | 2026-09-08 | Improper limitation of a pathname to a restricted directory ('path traversal') in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 7.4 (v3.1, HIGH) |
| [CVE-2026-70334](https://nvd.nist.gov/vuln/detail/CVE-2026-70334) | 2026-09-08 | Incomplete list of disallowed inputs in Visual Studio Code allows an unauthorized attacker to bypass a security feature locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-70336](https://nvd.nist.gov/vuln/detail/CVE-2026-70336) | 2026-08-11 | Improper control of generation of code ('code injection') in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-70335](https://nvd.nist.gov/vuln/detail/CVE-2026-70335) | 2026-08-11 | Improper neutralization of special elements used in an os command ('os command injection') in GitHub Copilot and Visual Studio Code allows an unauthorized attacker to elevate privileges locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-69320](https://nvd.nist.gov/vuln/detail/CVE-2026-69320) | 2026-08-11 | Improper neutralization of special elements used in an os command ('os command injection') in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-69306](https://nvd.nist.gov/vuln/detail/CVE-2026-69306) | 2026-08-11 | Not failing securely ('failing open') in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 8.2 (v3.1, HIGH) |
| [CVE-2026-69278](https://nvd.nist.gov/vuln/detail/CVE-2026-69278) | 2026-08-11 | Incorrect authorization in Visual Studio Code allows an unauthorized attacker to bypass a security feature locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-59113](https://nvd.nist.gov/vuln/detail/CVE-2026-59113) | 2026-08-11 | Missing authorization in Visual Studio Code allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-58650](https://nvd.nist.gov/vuln/detail/CVE-2026-58650) | 2026-08-11 | Authorization bypass through user-controlled key in Visual Studio Code allows an unauthorized attacker to bypass a security feature locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-47285](https://nvd.nist.gov/vuln/detail/CVE-2026-47285) | 2026-08-11 | Improper neutralization of special elements used in a command ('command injection') in Visual Studio Code allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-57102](https://nvd.nist.gov/vuln/detail/CVE-2026-57102) | 2026-07-14 | Inclusion of functionality from untrusted control sphere in Visual Studio Code allows an unauthorized attacker to bypass a security feature over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-57101](https://nvd.nist.gov/vuln/detail/CVE-2026-57101) | 2026-07-14 | Improper neutralization of input during web page generation ('cross-site scripting') in Visual Studio Code allows an unauthorized attacker to bypass a security feature locally. | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-50520](https://nvd.nist.gov/vuln/detail/CVE-2026-50520) | 2026-07-14 | Improper neutralization of special elements used in a command ('command injection') in Visual Studio Code allows an unauthorized attacker to execute code locally. | 8.4 (v3.1, HIGH) |
| [CVE-2026-47282](https://nvd.nist.gov/vuln/detail/CVE-2026-47282) | 2026-07-14 | Insufficiently protected credentials in GitHub Copilot and Visual Studio Code allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-45496](https://nvd.nist.gov/vuln/detail/CVE-2026-45496) | 2026-07-14 | Improper limitation of a pathname to a restricted directory ('path traversal') in Visual Studio Code allows an unauthorized attacker to bypass a security feature locally. | 5.5 (v3.1, MEDIUM) |

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
