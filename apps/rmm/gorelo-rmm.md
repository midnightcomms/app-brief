---
title: Gorelo RMM
slug: gorelo-rmm
category: rmm
summary: MSP remote monitoring and management agent with scripting, patching, and remote control.
vendor: Gorelo
website: https://www.gorelo.io/remote-management
first_party_domains:
- gorelo.io
updated: '2026-12-07'
updated_utc: '2026-12-07T04:02:14Z'
supported_os:
- name: Windows
  scope: Vendor-supported agent on current Windows and Windows Server; independent sample corroborates Windows processes and install
    root.
  source: https://www.gorelo.io/remote-management
  source_party: first-party
- name: macOS
  scope: Vendor-supported Mac agent; specific current macOS executable/path was not independently established for this card.
  source: https://www.gorelo.io/remote-management
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: Gorelo.RemoteManagement.Agent.exe
    role: Windows RMM agent in independent sandbox install trace
    source: https://www.joesandbox.com/analysis/1797187/0/pdfexecutive#page=3
    source_party: third-party
  - value: Gorelo.RemoteManagement.Shell.exe
    role: Windows management shell component in independent sandbox install trace
    source: https://www.joesandbox.com/analysis/1797187/0/pdfexecutive#page=3
    source_party: third-party
  - value: Gorelo.Rmm.Setup.exe
    role: Observed setup program; installation event rather than persistent agent
    source: https://www.joesandbox.com/analysis/1797187/0/pdfexecutive#page=3
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Gorelo\
    role: Observed Windows agent installation tree in independent sandbox; actual installed subfolders may change
    source: https://www.joesandbox.com/analysis/1797187/0/pdfexecutive#page=3
    source_party: third-party
  domains:
  - value: app.gorelo.io
    role: Technician web dashboard; access is not proof of a local agent
    source: https://feedback.gorelo.io/changelog/release-notes-2026-11-20
    source_party: first-party
    detect: false
  - value: gorelo-rmm.azurewebsites.net
    role: Setup endpoint in LOLRMM research; independently recheck in live telemetry
    source: https://lolrmm.io/tools/gorelo-rmm/
    source_party: third-party
    detect: false
  certificates: []
recent_research:
- title: 'Unscheduled maintenance: Public API'
  url: https://status.gorelo.io/maintenance/1129513?mp=true
  published_utc: '2026-11-18'
  scope_note: Gorelo temporarily disabled its public API to patch nginx HTTP/2 vulnerabilities and explicitly stated RMM agents were
    unaffected; this is platform maintenance, not a confirmed Gorelo-agent CVE.
---

# Gorelo RMM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Gorelo+RMM). Live NVD CPE keyword search returned no exact application CPE. No product-specific CVEs can be attributed from a CPE match; continue vendor and advisory review.

## Application brief

Gorelo combines PSA service delivery, asset monitoring, patch management, remote scripting, and Gorelo Connect remote sessions. Its endpoint agents support Windows and macOS, while technicians initiate access from a browser or mobile client. Policy-driven agent plugins can run checks and scripts, so installation should be separated from evidence of a specific remote session. [Gorelo RMM overview](https://www.gorelo.io/remote-management) (first party).

## Endpoint footprint

An independent Joe Sandbox execution trace shows `Gorelo.Rmm.Setup.exe` deploying `Gorelo.RemoteManagement.Agent.exe` and `Gorelo.RemoteManagement.Shell.exe` under `C:\Program Files\Gorelo\`. LOLRMM provides deeper Windows paths including `Agent\RMMAgent\Gorelo.RemoteManagement.Agent\` and `Agent\Shell\Gorelo.RemoteManagement.Shell\`, plus installer handlers and plugin packages. Those deeper paths are version-specific research leads; the detection uses the corroborated root. The vendor confirms macOS support, but no Mac executable/path is promoted into a detection. [Joe Sandbox trace](https://www.joesandbox.com/analysis/1797187/0/pdfexecutive#page=3) and [LOLRMM lead](https://lolrmm.io/tools/gorelo-rmm/) (third party).

## Operating system support

Gorelo documents Windows, Windows Server, and macOS agents on OS versions supported by Microsoft or Apple. A mobile technician app and browser console are separate from the endpoint agent; Linux is not claimed as an agent platform. [Remote Management](https://www.gorelo.io/remote-management) and [agent installation](https://feedback.gorelo.io/en/help/articles/5974621-install-the-gorelo-agent) (first party).

## Network telemetry

The technician interface is `app.gorelo.io`; this is not an agent-presence indicator. LOLRMM reports setup and regional service endpoints including `gorelo-rmm.azurewebsites.net`, `gw.usw.gorelo.tech`, and `public.rmm.pod1.usw.gorelo.tech` on TCP 443. These addresses are context until process-attributed traffic and tenant region are verified. Gorelo says US and Australia data regions are available and remote sessions may be direct or relayed. [Vendor release notes](https://feedback.gorelo.io/changelog/release-notes-2026-11-20), [vendor RMM overview](https://www.gorelo.io/remote-management), and [LOLRMM lead](https://lolrmm.io/tools/gorelo-rmm/) (first, first, third party).

## Signing certificates

LOLRMM reports signer name `GORELO TECH, INC.` for one `Gorelo.Rmm.Setup.exe` sample and SHA-1 thumbprint `A607C45B264B698F88B0CFBB40553D223E8B7032`. This is installer-specific historical evidence, not a current certificate for every agent component. Verify Authenticode on agent and shell binaries before trust rules. [LOLRMM signing observation](https://lolrmm.io/tools/gorelo-rmm/) (third party).

## Company and iconography

Gorelo's history dates first development to April 2021, alpha release to November 2022, first customer to May 2023, and public launch to May 2025. LinkedIn lists the company as founded in 2023; its current legal terms identify Gorelo Tech Inc. as registered in Delaware, United States. Australian founder and development roots are described in a June 2026 trade interview. The vendor's Gorelo wordmark and gorilla-branded founder imagery are visual references, not endpoint identifiers. [Vendor history](https://www.gorelo.io/about), [legal terms](https://www.gorelo.io/terms) (first party), and [trade interview](https://www.techpartner.news/news/meettheaustraliantaking-onmsp-softwaresbig-guns-626517?edate=20260612&eid=4) (third party).

## Analyst notes

Correlate `Gorelo.RemoteManagement.Agent.exe` and `Gorelo.RemoteManagement.Shell.exe` under the Gorelo install tree with service registration, policy, tenant, and technician audit logs. Installation and a remote-control session are different claims. A self-published 2026 case report describes adversary use of Gorelo, but its incident details were not independently verified and are not used as detection indicators here.

## TPRM intake considerations

**Potential risk.** The platform can run commands, transfer files, control desktops, and manage patches across MSP clients. Tenant administration, co-managed roles, and plugins can cross organizational trust boundaries. Session data and ticket attachments may contain customer information.

**Questions and evidence to request.** Confirm legal contracting entity, US versus Australia data region, subprocessor list, SSO/MFA, granular tenant RBAC, remote-session approval and recording, script policy, endpoint agent signing, encryption, audit export, retention, incident notification, SOC 2 scope, backup and rollback, and customer offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:59:10Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Unscheduled maintenance: Public API](https://status.gorelo.io/maintenance/1129513?mp=true), published 2026-11-18 (first party). Gorelo temporarily disabled its public API to patch nginx HTTP/2 issues and stated that RMM agents were unaffected. This does not establish a Gorelo-agent vulnerability.

## Sources

- [LOLRMM Gorelo RMM entry](https://lolrmm.io/tools/gorelo-rmm/) (Third party; research lead)
- [Gorelo Remote Management](https://www.gorelo.io/remote-management) (First party)
- [Gorelo agent installation](https://feedback.gorelo.io/en/help/articles/5974621-install-the-gorelo-agent) (First party)
- [Joe Sandbox Windows sample report](https://www.joesandbox.com/analysis/1797187/0/pdfexecutive#page=3) (Third party)
- [Gorelo company history](https://www.gorelo.io/about) (First party)
- [Gorelo legal terms](https://www.gorelo.io/terms) (First party)
- [NVD CPE keyword search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Gorelo+RMM) (Third party; live API refresh pending)
