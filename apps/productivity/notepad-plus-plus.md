---
title: Notepad++
slug: notepad-plus-plus
category: productivity
summary: Windows text and source editor with plugins, macros, and session restore.
vendor: Notepad++
website: https://notepad-plus-plus.org/
updated: '2026-12-05'
updated_utc: '2026-12-05T23:06:58Z'
supported_os:
- name: Windows
  scope: Desktop editor; feature and version support follow the linked vendor requirements.
  source: https://notepad-plus-plus.org/downloads/
indicators:
  binaries:
  - value: notepad++.exe
    role: Windows application process
    source: https://github.com/ScoopInstaller/Extras/blob/master/bucket/notepadplusplus.json
  paths: []
  domains: []
  certificates: []
recent_research:
- title: Heap disclosure via unchecked clipboard length in Paste Binary
  url: https://github.com/notepad-plus-plus/notepad-plus-plus/security/advisories/GHSA-h5cv-65m7-x97v
  published_utc: '2026-11-06'
  scope_note: A project security advisory reports a local clipboard length validation issue affecting Notepad++ through 8.9.8;
    the reported Paste Binary path requires user action.
---

# Notepad++

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:notepad-plus-plus:notepad\+\+:*:*:*:*:*:*:*:*`, `cpe:2.3:a:don_ho:notepad\+\+:*:*:*:*:*:*:*:*`, `cpe:2.3:a:notepad_plus_plus:notepad\+\+:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Notepad%2B%2B). Three NVD vendor spellings refer to the Notepad++ editor; duplicate CVEs are counted once.

## Application brief

[Notepad++](https://notepad-plus-plus.org/) is windows text and source editor with plugins, macros, and session restore. It can open configuration files, scripts, and logs and can be extended through third-party plugins. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The community package manifest identifies `notepad++.exe` on Windows. [Review the source](https://github.com/ScoopInstaller/Extras/blob/master/bucket/notepadplusplus.json) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Notepad++** brand. The [official product site](https://notepad-plus-plus.org/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Plugins and locally cached editing sessions can expose secrets or sensitive file contents. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Opened files, session backups, plugin configuration, and recently used paths. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 6.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-52885](https://nvd.nist.gov/vuln/detail/CVE-2026-52885) | 2026-06-26 | Notepad++ is a free and open-source source code editor. Prior to 8.9.6.4, NppCommands.cpp checks the HMAC of the on-disk shortcuts.xml at the moment a user command fires (Time-of-Check). However, the command payload is taken from the in-memory _userCommands vector, which is populated at application startup and never re-synchronized with the on-disk file… | 7.5 (v4.0, HIGH) |
| [CVE-2026-52884](https://nvd.nist.gov/vuln/detail/CVE-2026-52884) | 2026-06-26 | Notepad++ is a free and open-source source code editor. In v8.9.6.1, isInTrustedDirectory() does NOT canonicalize the path before checking. It uses a prefix-based check (PathIsPrefix() or equivalent) that matches paths starting with trusted directory strings. A path traversal using ..\\..\\ after a trusted directory prefix passes the check while resolving… | 7.8 (v3.1, HIGH) |
| [CVE-2026-48800](https://nvd.nist.gov/vuln/detail/CVE-2026-48800) | 2026-06-26 | Notepad++ is a free and open-source source code editor. Prior to 8.9.6.1, the &lt;Command&gt; tag text content inside &lt;UserDefinedCommands&gt; in shortcuts.xml is read by NppXml::value(aNode) (Parameters.cpp:3658) in the feedUserCmds() function and stored in UserCommand._cmd without any validation. When the user clicks the corresponding entry in the Run menu,… | 7.8 (v3.1, HIGH) |
| [CVE-2026-48778](https://nvd.nist.gov/vuln/detail/CVE-2026-48778) | 2026-06-26 | Notepad++ is a free and open-source source code editor. Prior to 8.9.6.1, the &lt;GUIConfig name="commandLineInterpreter"&gt; tag in config.xml is read by NppXml::value() (Parameters.cpp:6430) and stored in _nppGUI._commandLineInterpreter without any validation, whitelist, or digital signature check. When the user triggers IDM_FILE_OPEN_CMD (File → Open… | 7.8 (v3.1, HIGH) |
| [CVE-2026-48770](https://nvd.nist.gov/vuln/detail/CVE-2026-48770) | 2026-06-26 | Notepad++ is a free and open-source source code editor. Prior to 8.9.6.1, a local process in the same interactive Windows session can send a malformed WM_COPYDATA message to Notepad++ using the COPYDATA_FULL_CMDLINE path. The handler appears to process COPYDATASTRUCT.lpData as an unbounded NUL-terminated wchar_t* instead of enforcing… | 5.0 (v3.1, MEDIUM) |
| [CVE-2026-46710](https://nvd.nist.gov/vuln/detail/CVE-2026-46710) | 2026-06-26 | Notepad++ is a free and open-source source code editor. From 8.9.4 until 8.9.6, Notepad++ contains a local privilege escalation vulnerability in the installer. During installation, the installer invokes powershell.exe without using an absolute path after setting the working directory to the installation contextMenu directory. If an attacker can pre-place… | 7.5 (v4.0, HIGH) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [Heap disclosure via unchecked clipboard length in Paste Binary](https://github.com/notepad-plus-plus/notepad-plus-plus/security/advisories/GHSA-h5cv-65m7-x97v) — 2026-11-06 UTC. A project security advisory reports a local clipboard length validation issue affecting Notepad++ through 8.9.8; the reported Paste Binary path requires user action.
