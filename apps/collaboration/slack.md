---
title: Slack
slug: slack
category: collaboration
summary: Workspace messaging, channels, huddles, files, and integrations.
vendor: Salesforce
website: https://slack.com/
chart_aliases:
- source_type: macos
  source_id: '803453959'
  name: Slack for Desktop
  identity_source: https://apps.apple.com/us/app/slack-for-desktop/id803453959
  corroboration_source: https://slack.com/downloads/mac
  scope_note: Slack's Mac download page links the exact App Store ID; historical Store
    and newer desktop observations support the Slack executable path, subject to installed-build verification.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:30:40Z'
supported_os:
- name: Windows
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://slack.com/help/articles/115002037526-System-requirements-for-using-Slack
- name: macOS
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://slack.com/help/articles/115002037526-System-requirements-for-using-Slack
- name: Linux
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://slack.com/help/articles/115002037526-System-requirements-for-using-Slack
- name: Android
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://slack.com/help/articles/115002037526-System-requirements-for-using-Slack
- name: iOS
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://slack.com/help/articles/115002037526-System-requirements-for-using-Slack
indicators:
  binaries:
  - value: slack.exe
    role: Windows application process
    source: https://github.com/ScoopInstaller/Extras/blob/master/bucket/slack.json
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Slack
      role: Slack desktop main executable observed for macOS version 4.53.292
      source: https://slack.green/en/blog/slack-desktop-command-line-arguments
      source_party: third-party
    paths:
    - value: /Applications/Slack.app/Contents/MacOS/Slack
      role: Slack desktop macOS version 4.53.292 executable; other installations may differ
      source: https://slack.green/en/blog/slack-desktop-command-line-arguments
      source_party: third-party
recent_research: []
---

# Slack

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Slack). NVD results refer to Slack integrations and the separate Nebula project, not the Slack collaboration client.

## Application brief

[Slack](https://slack.com/) is workspace messaging, channels, huddles, files, and integrations. The desktop client participates in enterprise messaging and can receive files and connect to third-party workflows. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The community package manifest identifies `slack.exe` on Windows. [Review the source](https://github.com/ScoopInstaller/Extras/blob/master/bucket/slack.json) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, an [independent examination of Slack 4.53.292](https://slack.green/en/blog/slack-desktop-command-line-arguments) identifies `Slack` at `/Applications/Slack.app/Contents/MacOS/Slack`. The [Homebrew cask for that release](https://formulae.brew.sh/cask/slack) corroborates the `Slack.app` installation target, but does not itself identify the binary inside the bundle. Slack's [first-party Mac download page](https://slack.com/downloads/mac) links the exact Mac App Store ID `803453959`. An [older Mac App Store crash report](https://gist.github.com/mmrobins/fd437d75cfb311819b14) independently pairs that App Item ID with `/Applications/Slack.app/Contents/MacOS/Slack` and `com.tinyspeck.slackmacgap`; it establishes package lineage, not the current build's hash or signer. Confirm the installed executable path and signature for App Store, Beta, or relocated installations.

Slack's [desktop update instructions](https://slack.com/help/articles/360048367814-Update-the-Slack-desktop-app) (First party) identify the Microsoft Store product `9WZDNCRDK3WP` and direct analysts to check for `Slack.exe` and `Update.exe` in Task Manager. `Update.exe` is an updater and is not included as a standalone product detection because that basename is shared by many applications. The instructions show a package-local data folder under `91750D7E.Slack_8she8kybcnzg4`; it is not a verified executable directory. Check the installed Store package ID when attributing a process hit.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Salesforce** brand. The [official product site](https://slack.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Overbroad app integrations, external channels, or retention settings can spread internal data. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Messages, files, huddle metadata, user directory details, and integration tokens. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
