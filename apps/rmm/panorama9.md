---
title: Panorama9
slug: panorama9
vendor: Panorama9
website: https://panorama9.com/
summary: Cloud RMM agent for inventory, patching, monitoring, remote control and tasks.
category: rmm
supported_os:
- name: Windows
  scope: P9 Agent and Updater services.
  source: https://support.panorama9.com/en/articles/1859600-does-the-p9-agent-run-as-a-service-daemon
  source_party: first-party
- name: macOS
  scope: P9 launchd agent and updater.
  source: https://support.panorama9.com/en/articles/1859600-does-the-p9-agent-run-as-a-service-daemon
  source_party: first-party
- name: Linux
  scope: P9 non-privileged daemon.
  source: https://support.panorama9.com/en/articles/1859600-does-the-p9-agent-run-as-a-service-daemon
  source_party: first-party
indicators:
  binaries:
  - value: Panorama9.Agent.Service.exe
    role: Windows agent executable in vendor deployment script; older documented layout
    source: https://panorama9.zendesk.com/hc/en-us/articles/203586408-Installing-P9-agents-in-your-network
    source_party: first-party
  - value: p9-connect.exe
    role: Optional Windows remote-control component
    source: https://support.panorama9.com/en/articles/1859564-configure-the-p9-agent-for-microsoft-windows
    source_party: first-party
    detect: false
  - value: Panorama9.Agent.ConfigTool.exe
    role: Windows enrollment/configuration utility, not persistent agent
    source: https://support.panorama9.com/en/articles/1859564-configure-the-p9-agent-for-microsoft-windows
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Panorama9\
    role: Vendor Windows agent folder; 32-bit install may use Program Files (x86)
    source: https://support.panorama9.com/en/articles/1859564-configure-the-p9-agent-for-microsoft-windows
    source_party: first-party
  domains:
  - value: trusted.panorama9.com
    role: Vendor troubleshooting lists P9 agent cloud connection
    source: https://support.panorama9.com/en/articles/1859599-the-p9-agent-is-installed-but-i-don-t-see-the-device-in-the-dashboard
    source_party: first-party
  - value: changes.panorama9.com
    role: LOLRMM-listed update host; current role unverified
    source: https://lolrmm.io/tools/panorama9/
    source_party: third-party
    detect: false
  - value: panorama9.com
    role: Vendor website/console family; context only
    source: https://lolrmm.io/tools/panorama9/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Panorama9
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:48:04Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:48:04Z'
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /Library/Panorama9/
      role: Vendor Mac agent/configuration directory
      source: https://support.panorama9.com/en/articles/1859565-configure-the-p9-agent-for-macos
      source_party: first-party
    - value: /Library/LaunchDaemons/com.panorama9.daemon.plist
      role: Mac agent launchd definition
      source: https://support.panorama9.com/en/articles/1859565-configure-the-p9-agent-for-macos
      source_party: first-party
    - value: /Library/LaunchDaemons/com.panorama9.updater.plist
      role: Mac updater launchd definition
      source: https://support.panorama9.com/en/articles/1859600-does-the-p9-agent-run-as-a-service-daemon
      source_party: first-party
  Linux:
    processes:
    - value: p9-agent
      role: Linux non-privileged daemon name
      source: https://support.panorama9.com/en/articles/1859600-does-the-p9-agent-run-as-a-service-daemon
      source_party: first-party
    paths: []
---

# Panorama9

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Panorama9). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

Panorama9 installs a cloud-connected agent for device inventory, alerting, patch management and remote tasks. Windows uses separate Agent and Updater services, macOS uses launchd definitions, and Linux uses a non-privileged daemon. The console can schedule scripts and remote-control actions, so scope a finding to the agent role and operator activity.

## Endpoint footprint

Vendor deployment material names Windows `Panorama9.Agent.Service.exe` under the Panorama9 Program Files folder; it is an older documented layout that should be checked against the current build. The Windows configuration guide names optional `p9-connect.exe` and a config utility. Mac support documents `/Library/Panorama9` plus agent/updater launchd plists. Linux support names `p9-agent` as a daemon, without a verified binary path.

## Operating system support

- **Windows:** P9 Agent and Updater services. ([source](https://support.panorama9.com/en/articles/1859600-does-the-p9-agent-run-as-a-service-daemon), First party).
- **macOS:** P9 launchd agent and updater. ([source](https://support.panorama9.com/en/articles/1859600-does-the-p9-agent-run-as-a-service-daemon), First party).
- **Linux:** P9 non-privileged daemon. ([source](https://support.panorama9.com/en/articles/1859600-does-the-p9-agent-run-as-a-service-daemon), First party).

## Network telemetry

The vendor troubleshooting guide asks administrators to allow `trusted.panorama9.com` on ports 443 and 80 for agent communication. LOLRMM also lists `changes.panorama9.com`, but its present role was not corroborated. The base website is context only.

## Signing certificates

No current Panorama9 Windows or Mac signer/certificate was verified from product-scoped samples. Inspect installed agent and updater signatures before writing a signer rule.

## Company and iconography

Panorama9 originated from a Danish company registered in 2011, while the current product site says the brand is owned by AnyTech365 and lists US and Spanish contact offices. The original blue/green Panorama9 mark remains on the site; legal ownership and data-controller terms should be checked for the contracted edition.

## Analyst notes

Pair the Windows service or Mac launchd path with cloud egress and tenant enrollment. Review high-privilege scripts and remote-control tasks from the P9 console. A DNS hit to `trusted.panorama9.com` indicates possible agent traffic but is not enough to name the operator or prove approved installation.

## TPRM intake considerations

Ask for current contracting entity, customer data controller, agent update signing, script/task approval, privilege model, MFA, remote-control consent, inventory and event retention, tenant export, regional cloud hosting and agent offboarding. Confirm how the AnyTech365 ownership affects subprocessors and incident notification.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:48:04Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://panorama9.com/) (First party)
- [Product or indicator evidence](https://panorama9.com/team.html) (First party)
- [Product or indicator evidence](https://www.paqle.dk/p/panorama9-a-s/582253) (Third party)
- [Product or indicator evidence](https://support.panorama9.com/en/articles/2960354-run-scripts-or-install-applications-on-devices-p9-tasks-feature) (First party)
- [Product or indicator evidence](https://support.panorama9.com/en/articles/1859600-does-the-p9-agent-run-as-a-service-daemon) (First party)
- [Product or indicator evidence](https://panorama9.zendesk.com/hc/en-us/articles/203586408-Installing-P9-agents-in-your-network) (Third party)
- [Product or indicator evidence](https://support.panorama9.com/en/articles/1859564-configure-the-p9-agent-for-microsoft-windows) (First party)
- [Product or indicator evidence](https://support.panorama9.com/en/articles/1859599-the-p9-agent-is-installed-but-i-don-t-see-the-device-in-the-dashboard) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/panorama9/) (Third party)
- [Product or indicator evidence](https://support.panorama9.com/en/articles/1859565-configure-the-p9-agent-for-macos) (First party)
- [LOLRMM Panorama9 record](https://lolrmm.io/tools/panorama9/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
