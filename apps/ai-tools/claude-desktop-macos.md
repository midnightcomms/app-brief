---
title: Claude Desktop for macOS
slug: claude-desktop-macos
category: ai-tools
summary: Anthropic's macOS client for Claude chat, Cowork, Code sessions, and local integrations.
vendor: Anthropic
website: https://claude.com/download
updated: '2026-12-07'
updated_utc: '2026-12-07T01:02:06Z'
supported_os:
- name: macOS
  scope: Native Claude Desktop; Anthropic lists macOS 13 or later and a universal Intel/Apple Silicon PKG.
  source: https://support.claude.com/en/articles/10065433-install-claude-desktop
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains:
  - value: claude.ai
    role: Shared Claude service and browser entry host; context only, not desktop installation evidence
    source: https://support.claude.com/en/articles/13198485-enforce-network-level-access-control-with-tenant-restrictions
    source_party: first-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Claude
      role: Native Claude Desktop main process observed in a macOS diagnostic report
      source: https://github.com/anthropics/claude-code/issues/63330
      source_party: third-party
    - value: Claude Helper
      role: Electron helper observed beside the main app; shared helper name, context only
      source: https://github.com/anthropics/claude-code/issues/45962
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Claude.app/Contents/MacOS/Claude
      role: Native executable in the documented system Applications installation; corroborate bundle ID and signer
      source: https://github.com/anthropics/claude-code/issues/63330
      source_party: third-party
    - value: /Applications/Claude.app
      role: Anthropic-documented system installation bundle; directory context only
      source: https://support.claude.com/en/articles/12611117-deploy-claude-desktop-for-macos
      source_party: first-party
      detect: false
recent_research:
- title: 'Claude Desktop (macOS): opening a malicious file from a Cowork folder could run commands on the host'
  url: https://github.com/anthropics/claude-code/security/advisories/GHSA-v234-4jrq-mgg6
  published_utc: '2026-09-25'
  scope_note: Anthropic reports that Mac Desktop 1.1.3918 to before 1.15962.0 could open an executable file type from a Cowork shared folder and run host commands; fixed in 1.15962.0. The advisory has no assigned CVE.
- title: 'INC-2026-001: Fake Claude for Mac Malvertising Leads to a macOS Infostealer Compromise'
  url: https://www.sophos.com/en-us/trust/root-cause-analyses/inc-2026-001
  published_utc: '2026-10-01'
  scope_note: Sophos investigated a sponsored-search lure impersonating a Mac Claude download that led to a terminal-based infostealer; it did not establish compromise of Anthropic's genuine installer.
---

# Claude Desktop for macOS

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:anthropic:claude_desktop:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Claude%20Desktop). NVD CPE search returns versioned a:anthropic:claude_desktop entries. Match the installed macOS build and affected feature before interpreting a CVE; older Windows-only records, Claude Code-only flaws, and unrelated Claude-named tools are excluded. Recent product-mentioned records are not fully indexed under this CPE family.

## Application brief

[Claude Desktop](https://support.claude.com/en/articles/10065433-install-claude-desktop) is Anthropic's native interface for Claude chat. Paid-plan features can run Claude Code sessions and Cowork tasks, while desktop extensions and local MCP servers can launch additional tools or access local files and services. Anthropic offers a universal macOS [PKG for managed deployment and a DMG for drag-and-drop installation](https://support.claude.com/en/articles/12611117-deploy-claude-desktop-for-macos). Cowork is installed with the desktop client. Presence of the app alone does not establish which account, feature, connector, local file, or model was used.

## Operating system support

Anthropic's current [install guide](https://support.claude.com/en/articles/10065433-install-claude-desktop) lists Claude Desktop for **macOS 13 or later** and separately lists Windows and Linux beta. This card is scoped to the native Mac client. The existing web Claude card describes browser access, and the Windows card covers a separate MSIX package. The lowercase `claude` command-line executable is Claude Code, a distinct endpoint identity even when a copy is launched through Desktop's Code tab.

## Endpoint footprint

**macOS inventory.** Anthropic's [deployment guide](https://support.claude.com/en/articles/12611117-deploy-claude-desktop-for-macos) documents both system `/Applications/Claude.app` and user `~/Applications/Claude.app` installation locations. A [user-submitted Mac diagnostic report](https://github.com/anthropics/claude-code/issues/63330) in Anthropic's issue tracker records process **`Claude`**, executable **`/Applications/Claude.app/Contents/MacOS/Claude`**, bundle ID **`com.anthropic.claudefordesktop`**, and team ID **`Q6L2SF6YDW`** for one installed build. Anthropic independently documents that [bundle preference domain](https://support.claude.com/en/articles/12622667-enterprise-configuration-for-claude-desktop). The exact executable path is a detection lead for system installs; user installs resolve under each account's home directory and should be checked by bundle ID, process tree, and signer. An app moved elsewhere may also run outside both paths.

The Mac app can spawn Electron helpers. A [process listing](https://github.com/anthropics/claude-code/issues/45962) records `Claude Helper`, `Claude Helper (Renderer)`, and `Claude Helper (GPU)`; helper names are context only because they are not sufficient standalone product identifiers. Anthropic documents [logs under `~/Library/Logs/Claude`](https://support.claude.com/en/articles/10949351-getting-started-with-local-mcp-servers-on-claude-desktop) and [Cowork session data under `~/Library/Application Support/Claude`](https://support.claude.com/en/articles/13947068-assign-tasks-from-anywhere-in-claude-cowork). These are user data locations, not executable-path detections. A [separate report](https://github.com/anthropics/claude-code/issues/90748) observes a versioned Desktop-bundled Claude Code binary under `~/Library/Application Support/Claude/claude-code/<version>/claude.app/Contents/MacOS/claude`; do not equate that lowercase child process with the Desktop main image.

## Network telemetry

Anthropic's [tenant-restriction guidance](https://support.claude.com/en/articles/13198485-enforce-network-level-access-control-with-tenant-restrictions) covers Claude web and desktop traffic at `claude.ai`, `api.anthropic.com`, `claude.com`, and `anthropic.com`. These hosts are shared across products and are not Mac installation indicators. Pivot from the `Claude` process and its bundle or signer to observed remote host, URL, IP, port, and account context. Local MCP servers may make their own connections from child processes, while [remote connectors are brokered by Anthropic's servers](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp); a missing endpoint connection does not rule out remote connector use. Update and Cowork traffic vary by configuration, so no comprehensive static domain allowlist is asserted here.

## Signing certificates

A [user-submitted 2026 Mac build report](https://github.com/anthropics/claude-code/issues/54908) records **`Developer ID Application: Anthropic PBC (Q6L2SF6YDW)`** for a valid notarized Claude Desktop bundle. The [separate diagnostic report](https://github.com/anthropics/claude-code/issues/63330) corroborates the team ID and desktop bundle identifier. These are observed signer attributes for reported builds, not a verified leaf certificate serial or SHA-256 fingerprint for every current PKG, DMG, or helper. Verify the installed bundle's code signature, notarization, team, identifier, and package source locally. Claude Code binaries can share the Anthropic team ID, so signer alone cannot distinguish the Mac desktop client.

## Company and iconography

[Anthropic](https://www.wikidata.org/wiki/Q116758847) (Third party) is recorded as founded in **2021** in the **United States**. A [company SEC filing](https://www.sec.gov/Archives/edgar/data/2130357/000162828026072484/) identifies Anthropic, PBC and a San Francisco address; contracting entity and regional terms should be checked during procurement. The [official download page](https://claude.com/download) is the current reference for Claude Desktop's name, icon, and wordmark. Neither visual branding nor a copied app icon proves package authenticity.

## Analyst notes

The main Mac image is `Claude`, capitalized; the lowercase `claude` executable under the versioned `claude-code` data path is a different product component. Process-name matches should be corroborated with the bundle ID, resolved path, team ID, signature state, hash, and install route. The [September 2026 Anthropic advisory](https://github.com/anthropics/claude-code/security/advisories/GHSA-v234-4jrq-mgg6) is macOS specific and has no CVE; it should not be counted as an NVD CVE. NVD's June Cowork image-integrity record and October plugin-flow record have different affected components and version boundaries. A [Sophos investigation](https://www.sophos.com/en-us/trust/root-cause-analyses/inc-2026-001) shows that a fake Mac download can be promoted by an ad and lead to a stealer without implicating the genuine client.

## TPRM intake considerations

**Potential risk.** The client can receive sensitive prompts and files, mount local Cowork folders, start Code sessions, and invoke local MCP servers or desktop extensions. These operations expand the app's data and execution scope beyond browser chat. The 2026 Mac Cowork advisory illustrates a host-execution boundary that depends on client and VM update state; require version evidence for managed installations. Counterfeit installers add a software-provenance risk.

**Questions and evidence to request.** Identify the business owner, approved account and tenant, permitted data classes, local folder scopes, connector inventory, MCP servers, desktop extensions, Code and Cowork permissions, and whether artifacts can be installed as separate apps. Record the official PKG/DMG source, MDM package receipt or install route, app version, signature and team ID, auto-update policy, patch SLA, and removal process. Review SSO/MFA, audit and compliance exports, retention and deletion, training terms, data residency, DPA, subprocessors, incident notification, and backup arrangements. Anthropic's [enterprise policy reference](https://support.claude.com/en/articles/12622667-enterprise-configuration-for-claude-desktop) documents controls for workspace folders, extensions, local MCP servers, Code, Cowork, and organization sign-in; verify the effective policy on the managed device.

## CVEs published in the past six months

**Verified NVD product mentions: at least 2.** These CVEs were published from 2026-06-06 through 2026-12-06 UTC and mention this product explicitly; checked 2026-12-06T21:35:16Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-86063](https://nvd.nist.gov/vuln/detail/CVE-2026-86063) | 2026-10-13 | Before Claude Code 2.1.179, the shared Claude Code and Claude Desktop plugin installation flow could resolve a SHA-shaped Git branch instead of the pinned commit, allowing a malicious plugin repository to supply different code when a user installed it. | 7.5 (v4.0, HIGH) |
| [CVE-2026-7574](https://nvd.nist.gov/vuln/detail/CVE-2026-7574) | 2026-06-24 | Claude Desktop Cowork VM images observed in macOS builds 1.1348.0 through 1.2278.0 were trusted using file presence and a version marker without validating image content; a local attacker could replace the image and persist code in the VM with access to host-mounted directories. A fixed Desktop version was not verified in this NVD record. | 8.7 (v3.1, HIGH) |

## Threat intelligence and security research

- [Claude Desktop (macOS): opening a malicious file from a Cowork folder could run commands on the host](https://github.com/anthropics/claude-code/security/advisories/GHSA-v234-4jrq-mgg6) — Anthropic, 2026-09-25 (First party). A Mac Cowork file-opening guard omitted an executable file type; fixed in Desktop 1.15962.0. The advisory reports CVSS 8.5 v4.0 and no assigned CVE.
- [INC-2026-001: Fake Claude for Mac Malvertising Leads to a macOS Infostealer Compromise](https://www.sophos.com/en-us/trust/root-cause-analyses/inc-2026-001) — Sophos, 2026-10-01 (Third party). A sponsored-search lure impersonated the Mac download and induced a terminal command that installed an infostealer; the genuine Anthropic package was not shown to be compromised.

## Sources

- [Claude Desktop install and system requirements](https://support.claude.com/en/articles/10065433-install-claude-desktop) (First party)
- [Claude Desktop macOS PKG, DMG, and installation locations](https://support.claude.com/en/articles/12611117-deploy-claude-desktop-for-macos) (First party)
- [Claude Desktop Mac policy bundle domain and controls](https://support.claude.com/en/articles/12622667-enterprise-configuration-for-claude-desktop) (First party)
- [Observed Mac main process, path, bundle ID, and team ID](https://github.com/anthropics/claude-code/issues/63330) (Third party, user-submitted)
- [Observed Mac Electron helper processes](https://github.com/anthropics/claude-code/issues/45962) (Third party, user-submitted)
- [Observed Mac Developer ID signer](https://github.com/anthropics/claude-code/issues/54908) (Third party, user-submitted)
- [Observed Desktop-bundled Claude Code executable](https://github.com/anthropics/claude-code/issues/90748) (Third party, user-submitted)
- [Anthropic Mac MCP logs and local server behavior](https://support.claude.com/en/articles/10949351-getting-started-with-local-mcp-servers-on-claude-desktop) (First party)
- [Anthropic Mac Cowork session-data location](https://support.claude.com/en/articles/13947068-assign-tasks-from-anywhere-in-claude-cowork) (First party)
- [Anthropic network tenant restriction hosts](https://support.claude.com/en/articles/13198485-enforce-network-level-access-control-with-tenant-restrictions) (First party)
- [Anthropic remote versus local MCP connector paths](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) (First party)
- [Anthropic company entry](https://www.wikidata.org/wiki/Q116758847) (Third party)
- [Anthropic SEC filing](https://www.sec.gov/Archives/edgar/data/2130357/000162828026072484/) (Third-party host, company filing)
- [Anthropic Mac Cowork security advisory](https://github.com/anthropics/claude-code/security/advisories/GHSA-v234-4jrq-mgg6) (First party)
- [Sophos fake Claude for Mac investigation](https://www.sophos.com/en-us/trust/root-cause-analyses/inc-2026-001) (Third party)
- [NVD Claude Desktop CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Claude%20Desktop) (Third party)
- [NVD Claude Desktop CVE search](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=Claude%20Desktop) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
