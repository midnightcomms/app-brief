---
title: NetLock RMM
slug: netlock-rmm
vendor: 0x101 Cyber Security
website: https://www.netlockrmm.com/
summary: Open-source RMM with separate communication, remote-control, health and user-session agents, available
  self-hosted or as a cloud service.
supported_os:
- name: Windows
  scope: Vendor deployment guide offers win-x64 and win-arm64 agents.
  source: https://docs.netlockrmm.com/docs/part-iii/how-to-deploy-your-first-agent
  source_party: first-party
- name: macOS
  scope: Vendor deployment guide offers osx-x64 and osx-arm64 agents.
  source: https://docs.netlockrmm.com/docs/part-iii/how-to-deploy-your-first-agent
  source_party: first-party
- name: Linux
  scope: Vendor deployment guide offers linux-x64 and linux-arm64 agents.
  source: https://docs.netlockrmm.com/docs/part-iii/how-to-deploy-your-first-agent
  source_party: first-party
indicators:
  binaries:
  - value: NetLock_RMM_Agent_Comm.exe
    role: Windows communication service executable
    source: https://docs.netlockrmm.com/docs/part-iii/how-to-run-only-signed-scripts
    source_party: first-party
    detect: true
  - value: NetLock_RMM_User_Process.exe
    role: Windows signed-in user remote-control helper
    source: https://lolrmm.io/tools/netlock-rmm/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\0x101 Cyber Security\NetLock RMM\Comm Agent\
    role: Windows communication agent program directory
    source: https://docs.netlockrmm.com/docs/part-iii/how-to-run-only-signed-scripts
    source_party: first-party
    detect: true
  - value: C:\Program Files\0x101 Cyber Security\NetLock RMM\UserAgent\
    role: Windows user-session helper directory
    source: https://lolrmm.io/tools/netlock-rmm/
    source_party: third-party
    detect: false
  - value: C:\ProgramData\0x101 Cyber Security\NetLock RMM\Comm Agent\
    role: Windows communication data and logs
    source: https://docs.netlockrmm.com/docs/part-iii/how-to-debug-an-agent
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research:
- title: SHAPEFILE.exe — Malware Analysis
  url: https://jordansec.org/blogs/shapefileexe-malware-analysis/
  published_utc: '2026-10-27'
  scope_note: JordanSEC analyzed an attacker-configured NetLock RMM installer that enrolled a Windows host to an attacker-controlled backend; its domain and hashes are campaign-specific.
- title: Volant Manticore - KuboShell over Pinata's IPFS service, the Homa PowerShell-to-JScript framework and RMM installers against Cyprus and Saudi Arabia
  url: https://tti.truv.is/reports/TT-20261128-274-volant-manticore-kuboshell-ipfs-c2-homa-framework.html
  published_utc: '2026-11-28'
  scope_note: TRUV.IS summarizes Check Point research that found NetLock RMM installers in an Iran-nexus intrusion cluster; it distinguishes legitimate product artifacts from campaign IOCs.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:07:35Z'
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /usr/local/bin/0x101_Cyber_Security/NetLock_RMM/
      role: Mac agent application root; native process image not established
      source: https://docs.netlockrmm.com/docs/part-iii/how-to-debug-an-agent
      source_party: first-party
      detect: false
    - value: /Library/Application Support/0x101 Cyber Security/NetLock RMM/Comm Agent/
      role: Mac communication agent data
      source: https://docs.netlockrmm.com/docs/part-iii/how-to-debug-an-agent
      source_party: first-party
      detect: false
  Linux:
    processes: []
    paths:
    - value: /usr/0x101_Cyber_Security/Netlock_RMM/
      role: Linux agent program root; native process image not established
      source: https://lolrmm.io/tools/netlock-rmm/
      source_party: third-party
      detect: false
    - value: /var/0x101 Cyber Security/NetLock RMM/Comm Agent/
      role: Linux communication agent data
      source: https://docs.netlockrmm.com/docs/part-iii/how-to-debug-an-agent
      source_party: first-party
      detect: false
---

# NetLock RMM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NetLock+RMM). The reviewed NVD search did not return an exact current CPE for the NetLock RMM endpoint component. This is a mapping gap, not a verified zero-vulnerability claim; sibling products and server components are excluded.

## Application brief

NetLock RMM is a self-hosted or cloud remote management platform. Its [agent debug guide](https://docs.netlockrmm.com/docs/part-iii/how-to-debug-an-agent) separates `Comm Agent` for server connection, policies, jobs and sensors; `Remote Agent` for control sessions; `Health Agent` to supervise the others; and a user-session process for screen and input handling. The [deployment guide](https://docs.netlockrmm.com/docs/part-iii/how-to-deploy-your-first-agent) issues per-tenant installation material for Windows, macOS and Linux. These functions create a privileged control plane across the managed fleet.

## Endpoint footprint

The [AllSigned guide](https://docs.netlockrmm.com/docs/part-iii/how-to-run-only-signed-scripts) names `C:\Program Files\0x101 Cyber Security\NetLock RMM\Comm Agent\NetLock_RMM_Agent_Comm.exe`. The [debug guide](https://docs.netlockrmm.com/docs/part-iii/how-to-debug-an-agent) gives Windows service names, Linux `netlock-rmm-agent-*` systemd units, Mac `com.netlock.rmm.agent.*` launchd labels and their data/log directories. The [uninstall guide](https://docs.netlockrmm.com/docs/part-iii/how-to-uninstall-an-agent) confirms program roots on all three systems. Mac and Linux executable image names were not established by those sources, so their paths and service labels are shown for analyst context without generating unsourced process hunts.

## Network telemetry

NetLock agents contact the server URL embedded in their tenant-specific installer, and [troubleshooting](https://docs.netlockrmm.com/docs/part-v/x3-troubleshooting) directs operators to verify the configured host, port and TLS chain. No global NetLock destination proves enrollment. Investigate the communication service's actual `RemoteUrl` or socket destination against the organization's approved console URL and deployment manifest.

## Signing certificates

The vendor says its built-in Windows scripts ship under the Comm Agent tree with a NetLock RMM code-signing certificate in the [AllSigned documentation](https://docs.netlockrmm.com/docs/part-iii/how-to-run-only-signed-scripts), but it does not publish a subject, leaf fingerprint or validity dates for the installed agent binary. No signer-name detection is generated. Validate a specific agent package and its Authenticode or macOS notarization before approval.

## Company and iconography

The [publisher's history](https://netlockrmm.com/de/company/about) says 0x101 Cyber Security was established in 2022 in Kerpen, Germany, and NetLock RMM was publicly released later. The [official product website](https://www.netlockrmm.com/) is the source for the current logo and product identity; no brand asset is copied into this catalog. Self-hosted and cloud deployments have materially different hosting and data processing boundaries.

## Analyst notes

Check the `NetLock_RMM_Agent_Comm` service and executable on Windows, `netlock-rmm-agent-comm` on Linux, or `com.netlock.rmm.agent.comm` on Mac. The [debug guide](https://docs.netlockrmm.com/docs/part-iii/how-to-debug-an-agent) identifies Comm, Remote and Health logs and notes debug logs can grow without rotation; only enable debug capture when authorized. Verify tenant enrollment, server certificate, active remote sessions and jobs before deciding whether presence is expected. [JordanSEC's October case study](https://jordansec.org/blogs/shapefileexe-malware-analysis/) shows why an attacker-configured installer must be distinguished from an approved NetLock tenant.

## TPRM intake considerations

**Risk scenario.** Compromise of a NetLock server or technician account can dispatch jobs and remote-control sessions to a fleet. An installer carrying a reusable server configuration can enroll devices into the wrong tenant if distribution is uncontrolled.

**Intake evidence to request.**

- State whether the server is self-hosted or vendor hosted, its URL, TLS configuration, network location, backup ownership and incident responsibility.
- Demonstrate MFA, technician roles, device authorization queue, remote-session approval, job audit export and package/integrity controls.
- Scope telemetry, scripts, clipboard/screen data, retention, residency and subcontractors; review privileged service permissions on each OS.
- Revoke installer material and technician access at offboarding, uninstall all agent components, and delete residual device records and task data.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:58:20Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [SHAPEFILE.exe — Malware Analysis](https://jordansec.org/blogs/shapefileexe-malware-analysis/) — 2026-10-27 UTC. JordanSEC analyzed an attacker-configured NetLock RMM installer that enrolled a Windows host to an attacker-controlled backend. Its domain and hashes are campaign-specific.
- [Volant Manticore - KuboShell over Pinata's IPFS service, the Homa PowerShell-to-JScript framework and RMM installers against Cyprus and Saudi Arabia](https://tti.truv.is/reports/TT-20261128-274-volant-manticore-kuboshell-ipfs-c2-homa-framework.html) — 2026-11-28 UTC. TRUV.IS summarizes Check Point research that found NetLock RMM installers in an Iran-nexus intrusion cluster. This is a report about observed misuse, not a vendor compromise claim.

## Sources and credits

[LOLRMM](https://lolrmm.io/tools/netlock-rmm/) supplied the RMM catalog lead. Product-specific endpoint and business facts are linked in the sections above; first-party and third-party provenance is marked in the structured inventory.
