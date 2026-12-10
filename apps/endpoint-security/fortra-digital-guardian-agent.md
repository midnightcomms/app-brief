---
title: Fortra Digital Guardian Agent
slug: fortra-digital-guardian-agent
category: endpoint-security
summary: Endpoint DLP and system-activity sensor, now sold as Fortra DLP, on Windows, macOS, and Linux.
vendor: Fortra
website: https://www.fortra.com/digital-guardian
supported_os:
- name: Windows
  scope: Digital Guardian Agent for Windows, including newer ARM package family.
  source: https://hstechdocs.helpsystems.com/releasenotes/Content/_ProductLinePages/Digital_Guardian.htm
  source_party: first-party
- name: macOS
  scope: Digital Guardian Agent for Mac.
  source: https://hstechdocs.helpsystems.com/releasenotes/Content/_ProductLinePages/Digital_Guardian.htm
  source_party: first-party
- name: Linux
  scope: Digital Guardian Agent for Linux.
  source: https://hstechdocs.helpsystems.com/releasenotes/Content/_ProductLinePages/Digital_Guardian.htm
  source_party: first-party
indicators:
  binaries:
  - value: DgAgent.exe
    role: Windows core agent service
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: first-party
  - value: DgService.exe
    role: Windows service helper
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: first-party
  - value: DgWip.exe
    role: Optional web inspection proxy
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: first-party
    detect: false
  - value: DgUpdate.exe
    role: Update helper
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: first-party
    detect: false
  - value: DgPrompt.exe
    role: User prompt helper
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: first-party
    detect: false
  - value: DgScan.exe
    role: Content scan helper
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: first-party
    detect: false
  - value: DgAdmin.exe
    role: Administration helper
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: first-party
    detect: false
  - value: DGFolderScan.exe
    role: Folder scanner
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: first-party
    detect: false
  - value: DgProbe.exe
    role: Probe helper
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: first-party
    detect: false
  - value: DGCipher.exe
    role: Encryption helper
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: first-party
    detect: false
  - value: dgc.exe
    role: Agent control CLI from 8.0+
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: first-party
    detect: false
  - value: DG-Diag.exe
    role: Diagnostic helper
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\DGAgent\
    role: Default Windows DG Agent directory
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: first-party
  - value: C:\ProgramData\DGAgent\
    role: Windows data and logs; context only
    source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: dgdaemon
      role: Mac DG Agent daemon
      source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
      source_party: first-party
    paths:
    - value: /usr/local/dgagent/dgdaemon.app
      role: Mac daemon app bundle for version 7.7+; match package contents
      source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
      source_party: first-party
    - value: /usr/local/dgagent/
      role: Mac agent directory; context only
      source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: dgdaemon
      role: Linux DG Agent daemon
      source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
      source_party: first-party
    paths:
    - value: /dgagent/dgdaemon
      role: Linux DG Agent executable
      source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
      source_party: first-party
    - value: /dgagent/
      role: Linux agent data and utilities; context only
      source: https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-10'
updated_utc: '2026-12-10T15:44:34Z'
---

# Fortra Digital Guardian Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Digital%20Guardian%20Agent). No exact NVD CPE for the Digital Guardian endpoint agent was established; DLP platform and server issues must not be transferred to the agent.

## Application brief

[Fortra Digital Guardian](https://www.fortra.com/digital-guardian) is an endpoint DLP sensor that records user, file, and system activity and applies data-protection policy. Fortra now markets the former Digital Guardian product line as Fortra DLP. This brief covers the installed DG Agent, not the separate DG Management Console, Analytics and Reporting Cloud, network appliance, or other Fortra products.

## Endpoint footprint

The [publisher's Security Application Exclusions PDF](https://s3.us-east-1.amazonaws.com/hstechdocs.helpsystems.com/kbfiles/digitalguardian/PDF/SecurityApplicationExclusions_v9.5.pdf) identifies the Windows install directory `C:\Program Files\DGAgent\` and core `DgAgent.exe` plus `DgService.exe`. It also lists feature or maintenance helpers `DgWip.exe` (web inspection proxy), `DgUpdate.exe`, `DgPrompt.exe`, `DgScan.exe`, `DgAdmin.exe`, `DGFolderScan.exe`, `DgProbe.exe`, `DGCipher.exe`, `dgc.exe`, and `DG-Diag.exe`; they are inventory context, not required for every deployment. The [current Windows notes](https://hstechdocs.helpsystems.com/releasenotes/Content/_ProductPages/Digital%20Guardian/Digital%20Guardian_windows_agent.htm) describe separate content-inspection workers in version 12, so process inventories should be rechecked by release.

For macOS the same exclusion document names the `dgdaemon` application bundle at `/usr/local/dgagent/dgdaemon.app` for version 7.7 and newer. Bundle contents and the actual daemon image may vary; verify package contents before writing an image-specific rule. For Linux, it gives `/dgagent/dgdaemon` and several optional components under `/dgagent/`. The [release-note index](https://hstechdocs.helpsystems.com/releasenotes/Content/_ProductLinePages/Digital_Guardian.htm) confirms active Windows, Mac, and Linux agent families.

## Network telemetry

The DG Agent sends activity and policy status to the organization's configured Digital Guardian management and analytics environment; [Fortra's product description](https://www.fortra.com/digital-guardian) distinguishes endpoint telemetry from ARC and network appliances. `DgWip.exe`/`dgwipd` can proxy web traffic when enabled, so correlate process-linked connections with actual DGMC/ARC destinations and site policy. No fixed management hostname was verified for all tenants; no broad Fortra domain is used as a network detector.

## Signing certificates

[Fortra's technical overview](https://static.fortra.com/digital-guardian/pdfs/white-paper/fta-dg-tech-overview-wp.pdf) says DG components are signed and their signatures are checked at startup and update. The reviewed source does not give a current signer subject, serial, fingerprint, or macOS Team ID. The [2026 Windows release notes](https://hstechdocs.helpsystems.com/releasenotes/Content/_ProductPages/Digital%20Guardian/Digital%20Guardian_windows_agent.htm) mention provider metadata `Digital Guardian, Inc.` for a driver, but provider metadata is not a verified code-signing subject. Inspect an installed package before creating a signer rule.

## Company and iconography

[Fortra's company reference](https://www.fortra.com/ai-info) traces the parent company to Help/38 in 1982 in Minnesota and says it was renamed Fortra in 2022; [the acquisition announcement](https://www.fortra.com/resources/press-releases/helpsystems-acquires-enterprise-data-loss-prevention-leader-digital-guardian) dates its purchase of Digital Guardian to 2021. The current [Fortra DLP page](https://www.fortra.com/digital-guardian) presents the brand and iconography. DG Agent can operate without a prominent desktop icon, so use service and package evidence instead of UI art for presence.

## Analyst notes

Record whether the product is an endpoint agent or a DGMC/ARC server role. The 2024 exclusion document is a detailed binary inventory, while newer 2026 release notes show additional workers and changed controls; validate package version before assuming every listed helper is installed. A matching `DGAgent` folder alone can be stale after uninstall.

## TPRM intake considerations

**Potential risk.** The privileged agent can observe sensitive file, clipboard, browser, and removable-media actions, and optional web inspection can affect user traffic. Collection breadth, enforcement policy, and cloud versus on-prem management determine data exposure.

**Questions and evidence to request.** Map enabled modules, endpoint event and content capture, storage region, ARC/DGMC tenancy, retention, admin roles, policy testing and exception change control, signed update process, outage behavior, network interception, support access, incident notice, and data deletion on contract exit.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:44:34Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-scoped security or malware research with an exact publication date was established in the six-month review window. The [publisher's Windows agent release history](https://hstechdocs.helpsystems.com/releasenotes/Content/_ProductPages/Digital%20Guardian/Digital%20Guardian_windows_agent.htm) records several 2026 security and policy fixes by month, including November 2026, but does not give a day for these releases.
