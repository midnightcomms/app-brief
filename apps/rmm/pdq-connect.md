---
title: PDQ Connect
slug: pdq-connect
vendor: PDQ.com Corporation
website: https://www.pdq.com/pdq-connect/
summary: Cloud endpoint management agent for inventory, software deployment, commands, vulnerability work and remote
  support.
supported_os:
- name: Windows
  scope: 64-bit Windows 10 or later and Windows Server 2016 or later agent releases.
  source: https://connect.pdq.com/hc/en-us/articles/17222428848411-System-Requirements
  source_party: first-party
- name: macOS
  scope: Agent is supported on the last three major macOS releases; vendor feature parity varies by platform.
  source: https://connect.pdq.com/hc/en-us/articles/17222428848411-System-Requirements
  source_party: first-party
indicators:
  binaries:
  - value: pdq-connect-agent.exe
    role: Persistent Windows PDQ Connect agent
    source: https://connect.pdq.com/hc/en-us/articles/9015284670875-Installing-the-PDQ-Connect-Agent-Windows
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\PDQ\PDQConnectAgent\
    role: Windows agent executable directory
    source: https://connect.pdq.com/hc/en-us/articles/9015284670875-Installing-the-PDQ-Connect-Agent-Windows
    source_party: first-party
    detect: true
  - value: C:\ProgramData\PDQ\PDQConnectAgent\
    role: Agent data and task staging, not executable root
    source: https://connect.pdq.com/hc/en-us/articles/19197321496219-Output-logs
    source_party: first-party
    detect: false
  domains:
  - value: app.pdq.com
    role: Agent application endpoint over HTTPS/WSS
    source: https://connect.pdq.com/hc/en-us/articles/9518992071707-Network-Requirements
    source_party: first-party
    detect: true
  - value: websocket.app.pdq.com
    role: Agent WebSocket endpoint
    source: https://connect.pdq.com/hc/en-us/articles/9518992071707-Network-Requirements
    source_party: first-party
    detect: true
  certificates: []
recent_research:
- title: 'The dual-use dilemma: Rethinking detection for remote access tool abuse'
  url: https://www.zscaler.com/blogs/cybersecurity-best-practices/rmm-detection
  published_utc: '2026-06-17'
  scope_note: Zscaler describes historical PDQ Connect misuse and advises investigation of MSI origin, enrollment
    token and actions after installation.
- title: CSuite Targets US and EU with Session Theft and RMM Abuse, Expanding Fraud and Access Risk
  url: https://cyberpress.org/csuite-targets-us-and-eu-with-session-theft-and-rmm-abuse-expanding-fraud-and-access-risk/
  published_utc: '2026-09-29'
  scope_note: Coverage of ANY.RUN sandbox findings lists PDQ Connect among legitimate management tools seen in related
    CSuite activity; it does not attribute all samples to PDQ Connect.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:07:35Z'
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /Applications/PDQConnectAgent.app/
      role: Mac agent bundle; native process name not yet established
      source: https://connect.pdq.com/hc/en-us/articles/35129257971995-Uninstalling-the-PDQ-Connect-Agent-macOS
      source_party: first-party
      detect: false
    - value: /Applications/PDQConnectUpdater.app/
      role: Mac updater bundle
      source: https://connect.pdq.com/hc/en-us/articles/35129257971995-Uninstalling-the-PDQ-Connect-Agent-macOS
      source_party: first-party
      detect: false
    - value: /Library/Application Support/PDQConnectAgent/
      role: Mac agent support data
      source: https://connect.pdq.com/hc/en-us/articles/35129257971995-Uninstalling-the-PDQ-Connect-Agent-macOS
      source_party: first-party
      detect: false
    - value: /Library/LaunchDaemons/PDQConnectAgent.plist
      role: Mac launch daemon property list
      source: https://connect.pdq.com/hc/en-us/articles/35129257971995-Uninstalling-the-PDQ-Connect-Agent-macOS
      source_party: first-party
      detect: false
---

# PDQ Connect

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PDQ+Connect). The reviewed NVD search did not return an exact current CPE for the PDQ Connect endpoint component. This is a mapping gap, not a verified zero-vulnerability claim; sibling products and server components are excluded.

## Application brief

PDQ Connect uses an installed endpoint agent to link managed devices with PDQ's cloud console. Its [getting-started guide](https://connect.pdq.com/hc/en-us/articles/9382701653659-Getting-Started-with-PDQ) describes package deployment and automations; current [release notes](https://connect.pdq.com/hc/en-us/articles/10632822215835-Release-Notes) describe live shell and file access. On macOS, PDQ documents a smaller feature set than on Windows in its [feature matrix](https://connect.pdq.com/hc/en-us/articles/36186379281563-PDQ-Connect-for-macOS-Supported-Mac-Features). Installation requires a registration token that binds the agent to an organization.

## Endpoint footprint

The [Windows installer guide](https://connect.pdq.com/hc/en-us/articles/9015284670875-Installing-the-PDQ-Connect-Agent-Windows) identifies the `PDQConnectAgent` service and `C:\Program Files\PDQ\PDQConnectAgent\pdq-connect-agent.exe`. Its [log guide](https://connect.pdq.com/hc/en-us/articles/19197321496219-Output-logs) places downloads and task output under `C:\ProgramData\PDQ\PDQConnectAgent\`. The [Mac uninstall guide](https://connect.pdq.com/hc/en-us/articles/35129257971995-Uninstalling-the-PDQ-Connect-Agent-macOS) lists the `PDQConnectAgent.app` and updater bundles, support-data trees, and launch daemons. These are Mac installation evidence; the vendor pages do not state the native image names, so no Mac process template is generated.

## Network telemetry

PDQ's [current network requirements](https://connect.pdq.com/hc/en-us/articles/9518992071707-Network-Requirements) say the agent uses outbound 443 with WebSocket over HTTPS to `app.pdq.com` and `websocket.app.pdq.com`. Package files use separate storage hosts. The generated process-scoped network query is stronger evidence of agent activity than a bare DNS lookup, which can also be caused by console browsing. Compare the destination and registration token with the approved tenant.

## Signing certificates

[LOLRMM](https://lolrmm.io/tools/pdq-connect/) records `PDQ.com Corporation` on Windows samples, including historic signing material that should not be treated as a fixed allowlist. PDQ's [Mac installer guide](https://connect.pdq.com/hc/en-us/articles/35170295774107-Installing-the-PDQ-Connect-Agent-macOS) says the Mac agent is signed by Apple Developer `White Room Projects LLC`, a PDQ entity. No current full leaf certificate was independently extracted for either platform.

## Company and iconography

[PDQ's company history](https://www.pdq.com/about/) traces the business to 2001 in Utah, United States. PDQ publishes the Connect wordmark and product artwork on its [official product site](https://www.pdq.com/pdq-connect/); no logo file is copied into this repository. PDQ Connect is distinct from the older on-premises Deploy and Inventory products, so their files and CVEs are not automatically assigned to Connect.

## Analyst notes

Look for a new MSI installation followed by the agent service, inspect `C:\ProgramData\PDQ\PDQConnectAgent\token` where access is authorized, and compare the tenant with procurement records. Review deployment, live shell, package and remote desktop audit records. [Zscaler's analysis](https://www.zscaler.com/blogs/cybersecurity-best-practices/rmm-detection) emphasizes the origin of the MSI and post-enrollment actions because legitimate PDQ endpoints are shared by authorized and unauthorized deployments.

## TPRM intake considerations

**Risk scenario.** A validly signed agent enrolled to an unapproved PDQ organization can give an operator deployment and command capability; the signer alone cannot tell whether the tenant is authorized.

**Intake evidence to request.**

- Identify every tenant, registration-token distribution method, device approval policy, technician roles, MFA/SSO settings, and live shell or remote desktop permissions.
- Request audit retention/export, package provenance and signing, Mac/Windows feature differences, and evidence that agent updates are controlled.
- Document device inventory, package payloads, task output, remote session content, storage regions, retention and subcontractors.
- Test offboarding by revoking tokens and roles, removing agents and optional remote desktop components, and checking residual task data.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:58:20Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [The dual-use dilemma: Rethinking detection for remote access tool abuse](https://www.zscaler.com/blogs/cybersecurity-best-practices/rmm-detection) — 2026-06-17 UTC. Zscaler describes historical PDQ Connect misuse and advises investigation of MSI origin, enrollment token and actions after installation.
- [CSuite Targets US and EU with Session Theft and RMM Abuse, Expanding Fraud and Access Risk](https://cyberpress.org/csuite-targets-us-and-eu-with-session-theft-and-rmm-abuse-expanding-fraud-and-access-risk/) — 2026-09-29 UTC. Coverage of ANY.RUN sandbox findings lists PDQ Connect among legitimate management tools seen in related CSuite activity; it does not attribute all samples to PDQ Connect.

## Sources and credits

[LOLRMM](https://lolrmm.io/tools/pdq-connect/) supplied the RMM catalog lead. Product-specific endpoint and business facts are linked in the sections above; first-party and third-party provenance is marked in the structured inventory.
