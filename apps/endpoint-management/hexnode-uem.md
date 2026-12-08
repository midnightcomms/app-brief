---
title: Hexnode UEM
slug: hexnode-uem
vendor: Mitsogo Inc.
website: https://www.hexnode.com/mobile-device-management/
summary: Unified endpoint management with installed agents for policy, application deployment, remote actions, and patching.
category: endpoint-management
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:24Z'
supported_os:
- name: Windows
  scope: Windows 10/11 desktop management with the Hexnode Agent; the Remote Assist app is a separate optional component.
  source: https://www.hexnode.com/mobile-device-management/help/hexnode-mdm-architecture/
  source_party: first-party
- name: macOS
  scope: macOS management with Hexnode agent and Apple MDM controls; exact macOS compatibility varies by agent release.
  source: https://www.hexnode.com/mobile-device-management/help/macos-device-management/
  source_party: first-party
- name: Linux
  scope: Linux agent for Ubuntu, Debian, Fedora and Linux Mint; some functions require a desktop session.
  source: https://www.hexnode.com/mobile-device-management/help/mdm-for-linux/
  source_party: first-party
indicators:
  binaries:
  - value: HexnodeAgent.exe
    role: Windows Hexnode Agent for remote actions, app deployment and device management; require the documented installation path for attribution.
    source: https://www.hexnode.com/mobile-device-management/help/how-to-fix-remote-view-issues-on-windows-10/
    source_party: first-party
  paths:
  - value: C:\Hexnode\Hexnode Agent\Current\
    role: Vendor-documented Windows Hexnode Agent installation directory.
    source: https://www.hexnode.com/mobile-device-management/help/how-to-fix-remote-view-issues-on-windows-10/
    source_party: first-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: hexnodeagentd
      role: Hexnode macOS management daemon documented in the publisher's privacy-control guide.
      source: https://www.hexnode.com/mobile-device-management/help/fix-common-issues-while-executing-custom-scripts-on-mac/
      source_party: first-party
    paths:
    - value: /Library/Application Support/HexnodeMDM/hexnodeagentd
      role: Publisher-documented macOS agent daemon path.
      source: https://www.hexnode.com/mobile-device-management/help/fix-common-issues-while-executing-custom-scripts-on-mac/
      source_party: first-party
  Linux:
    processes: []
    paths:
    - value: /run/mdm_agent/agent.sock
      role: Local Hexnode Linux agent IPC socket; inventory context rather than executable path.
      source: https://www.hexnode.com/mobile-device-management/help/hexnode-mdm-architecture/
      source_party: first-party
      detect: false
recent_research:
- title: 'Managed for Malice: How Attackers Turn MDM into Remote Access'
  url: https://www.huntress.com/blog/attackers-turn-mdm-into-remote-access
  published_utc: '2026-10-28'
  scope_note: Huntress observed adversary enrollment in an attacker-controlled Hexnode tenant to reinstall rogue ScreenConnect. This is abuse of legitimate MDM, not a reported Hexnode vulnerability.
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Hexnode%20UEM
  scope_note: The NVD CPE API was inaccessible during this review. No exact CPE for the UEM agents or product-specific six-month CVE count was established; absence of a mapping is not a zero-vulnerability assertion.
cve_snapshot:
  checked_utc: '2026-12-08T22:11:28Z'
  window_start_utc: '2026-06-08'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# Hexnode UEM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Hexnode%20UEM). The NVD CPE API was inaccessible during this review. No exact UEM agent CPE or product-specific six-month CVE count was verified.

## Application brief

[Hexnode UEM](https://www.hexnode.com/mobile-device-management/) is Mitsogo's unified endpoint management platform. A central console enrolls computers and applies policies, deploys software and patches, runs scripts, records inventory, and issues remote actions. The [publisher's architecture guide](https://www.hexnode.com/mobile-device-management/help/hexnode-mdm-architecture/) describes native management combined with installed agents: Windows uses the Hexnode Agent for actions beyond the native MDM control plane, while Linux runs a persistent systemd agent with MQTT notifications and HTTPS polling. On macOS, the agent supplements Apple's management framework. Optional Hexnode Remote Assist is a separate component and should not be inferred from the core agent alone.

## Endpoint footprint

The [publisher's Windows remote-view troubleshooting guide](https://www.hexnode.com/mobile-device-management/help/how-to-fix-remote-view-issues-on-windows-10/) specifies `C:\Hexnode\Hexnode Agent\Current\HexnodeAgent.exe`; this exact process and directory are the Windows presence pair. That guide also distinguishes the separate Remote Assist app under `C:\Hexnode\Hexnode Remote Assist\Current\`, so presence of one does not prove the other. The [publisher's Mac agent privacy guide](https://www.hexnode.com/mobile-device-management/help/fix-common-issues-while-executing-custom-scripts-on-mac/) identifies `/Library/Application Support/HexnodeMDM/hexnodeagentd` and bundle identifier `com.hexnode.hexnodeagentd`. The [Linux architecture guide](https://www.hexnode.com/mobile-device-management/help/hexnode-mdm-architecture/) documents `/run/mdm_agent/agent.sock` for local IPC, but does not establish the current executable basename; Linux socket presence is inventory context and no Linux process detection is emitted.

## Operating system support

- **Windows:** Hexnode Agent on supported Windows desktops; remote assist requires its own app ([architecture](https://www.hexnode.com/mobile-device-management/help/hexnode-mdm-architecture/), first party).
- **macOS:** Hexnode agent and Apple MDM controls; the documented `hexnodeagentd` path is macOS-specific ([Mac guide](https://www.hexnode.com/mobile-device-management/help/fix-common-issues-while-executing-custom-scripts-on-mac/), first party).
- **Linux:** Ubuntu, Debian, Fedora, and Linux Mint agent support; headless behavior depends on the requested feature ([Linux management guide](https://www.hexnode.com/mobile-device-management/help/mdm-for-linux/), first party).

## Network telemetry

The [publisher's architecture and port matrix](https://www.hexnode.com/mobile-device-management/help/hexnode-mdm-architecture/) describe tenant-specific HTTPS communication on TCP 443, Windows Push Notification Services, and Linux MQTT push on TCP 1883 or 8883 with HTTPS polling fallback. Linux software downloads may use region-specific Amazon S3 endpoints. These destinations are shared or tenant-specific, so this brief does not turn `hexnode.com`, generic Microsoft/S3 hosts, or bare ports into detection indicators. Tie process-bound traffic to the enrolled tenant and approved device record.

## Signing certificates

The [publisher's Mac privacy-control example](https://www.hexnode.com/mobile-device-management/help/fix-common-issues-while-executing-custom-scripts-on-mac/) gives Apple code-signing Team ID **BX6L6CPUN8** for `com.hexnode.hexnodeagentd`. That is a team identifier and code requirement, not a release-specific certificate fingerprint. A current Windows Authenticode signer or leaf certificate for `HexnodeAgent.exe` was not verified. Inspect the collected package signature before building signer allowlists.

## Company and iconography

[Mitsogo's legal terms](https://www.hexnode.com/legal/saas-terms/) identify Mitsogo Inc., a Delaware company doing business as Hexnode, with a San Francisco address. A [publisher company overview](https://www.hexnode.com/resources/wp-content/uploads/2021/10/Hexnode_UEM.pdf) states it was founded in **2013** and headquartered in San Francisco, United States. Hexnode uses its branded wordmark and platform icons in that overview; no logo file is copied into this catalog. The company and product names should not be mistaken for a verified binary signer.

## Analyst notes

[Huntress reported](https://www.huntress.com/blog/attackers-turn-mdm-into-remote-access) an October 2026 case in which a fake document installer placed legitimate Hexnode management components under an attacker-controlled tenant; the attacker then used that management channel to reinstall rogue ScreenConnect. The presence hunt therefore answers **which endpoints have an agent**, while tenant authorization and enrollment provenance determine whether that presence is expected. Do not use the incident's lookalike installer name as a normal Hexnode binary indicator.

## TPRM intake considerations

Request the approved tenant identifier, enrollment methods, administrators and MFA, role boundaries for scripts and software deployment, remote-assist approval, emergency access, audit export, device inventory fields, regional data flows, retention, subprocessors, update-signing practice, incident notice, and offboarding steps. Test whether unauthorized enrollment can be blocked or promptly detected and whether removal of a secondary remote-support tool also revokes the management channel. Review endpoint privilege levels and Linux MQTT/HTTPS egress in the proposed network design.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:11:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Managed for Malice: How Attackers Turn MDM into Remote Access](https://www.huntress.com/blog/attackers-turn-mdm-into-remote-access) — Huntress, 2026-10-28. Reports attacker-controlled Hexnode enrollment followed by rogue ScreenConnect deployment; no flaw in Hexnode itself was alleged.

## Sources and credits

- [Hexnode architecture and network port matrix](https://www.hexnode.com/mobile-device-management/help/hexnode-mdm-architecture/) (First party)
- [Windows Hexnode Agent and Remote Assist paths](https://www.hexnode.com/mobile-device-management/help/how-to-fix-remote-view-issues-on-windows-10/) (First party)
- [Mac `hexnodeagentd` path and code requirement](https://www.hexnode.com/mobile-device-management/help/fix-common-issues-while-executing-custom-scripts-on-mac/) (First party)
- [Linux management support](https://www.hexnode.com/mobile-device-management/help/mdm-for-linux/) (First party)
- [Mitsogo legal identity](https://www.hexnode.com/legal/saas-terms/) (First party)
- [Publisher company overview](https://www.hexnode.com/resources/wp-content/uploads/2021/10/Hexnode_UEM.pdf) (First party)
- [Huntress 2026 incident research](https://www.huntress.com/blog/attackers-turn-mdm-into-remote-access) (Third party)
