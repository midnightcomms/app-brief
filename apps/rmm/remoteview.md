---
title: RemoteView
slug: remoteview
vendor: RSUPPORT Co., Ltd.
website: https://www.rview.com/
summary: Enrolled remote host agent for persistent desktop access and administration.
category: rmm
supported_os:
- name: Windows
  scope: RemoteView Windows host agent and web/launcher viewer.
  source: https://files.rsupport.com/en/remoteview/documents/user-guides/RemoteView-Enterprise-User-Guide-en.pdf
  source_party: first-party
- name: macOS
  scope: RemoteView macOS host agent with screen and accessibility permissions.
  source: https://files.rsupport.com/en/remoteview/documents/user-guides/RemoteView-macOS-user-guide-en.pdf
  source_party: first-party
indicators:
  binaries:
  - value: rvagent.exe
    role: Windows host agent; vendor notes process rename can be enabled
    source: https://files.rsupport.com/jp/remoteview/documents/user-guides/remoteview6.0-enterprise-userguide-jp.pdf
    source_party: first-party
  - value: remoteview.exe
    role: LOLRMM-observed Windows image; role/version not confirmed
    source: https://lolrmm.io/tools/remoteview/
    source_party: third-party
    detect: false
  - value: rv.exe
    role: LOLRMM-observed short Windows name; role/version not confirmed
    source: https://lolrmm.io/tools/remoteview/
    source_party: third-party
    detect: false
  paths: []
  domains:
  - value: rview.com
    role: RemoteView vendor/console domain, context only
    source: https://lolrmm.io/tools/remoteview/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RemoteView
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:47:34Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:47:34Z'
platform_indicators:
  macOS:
    processes:
    - value: RVmacRXHost
      role: macOS screen/accessibility host component named in installation guide
      source: https://files.rsupport.com/en/remoteview/documents/user-guides/RemoteView-macOS-install-guide-en.pdf
      source_party: first-party
    paths:
    - value: /Applications/RSupport/RemoteView/
      role: Vendor Mac agent application folder
      source: https://files.rsupport.com/en/remoteview/documents/user-guides/RemoteView-macOS-user-guide-en.pdf
      source_party: first-party
---

# RemoteView

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RemoteView). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

RemoteView enrolls a PC or Mac host in an RSUPPORT remote-access console. Authorized users can start desktop sessions and, depending on role, transfer files or run control tasks. Its Windows product manual documents an option to rename the process during a connection, so static filename hunts are inherently incomplete.

## Endpoint footprint

A vendor RemoteView manual identifies `rvagent.exe` as the default Windows agent process and notes that a setting can change the process name during remote control. The Mac installation guide names `RVmacRXHost` as a privacy-permission target, and the Mac user guide locates the application under `/Applications/RSupport/RemoteView`. LOLRMM records shorter Windows names, but their precise roles were not corroborated.

## Operating system support

- **Windows:** RemoteView Windows host agent and web/launcher viewer. ([source](https://files.rsupport.com/en/remoteview/documents/user-guides/RemoteView-Enterprise-User-Guide-en.pdf), First party).
- **macOS:** RemoteView macOS host agent with screen and accessibility permissions. ([source](https://files.rsupport.com/en/remoteview/documents/user-guides/RemoteView-macOS-user-guide-en.pdf), First party).

## Network telemetry

RemoteView uses its web console and remote-session infrastructure, but no current agent-exclusive FQDN was verified. Treat `rview.com` as context and tie outbound traffic to the installed host or a documented session.

## Signing certificates

A current host binary certificate was not independently verified. RSUPPORT branding and installer UAC text are not enough to infer the exact signer of each installed Windows and Mac component.

## Company and iconography

RSUPPORT states it was established in South Korea in 2001. RemoteView’s official guides show an RV badge and RSUPPORT branding; the 2001 date belongs to the company, not this product release.

## Analyst notes

Review host enrollment, account role, MFA, access-ID policy, file transfer, remote process actions and session logs. A renamed Windows process can evade a filename-only hunt, so pair service/path evidence and console records with connection telemetry.

## TPRM intake considerations

Ask for tenant isolation, technician MFA, host consent and unattended-access rules, screen/file permissions, session recordings, retention/export, relay region, agent update signing, Mac privacy approval and offboarding of dormant agents.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:47:34Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://www.rview.com/) (First party)
- [Product or indicator evidence](https://www.rsupport.com/en-us/company/history/) (First party)
- [Product or indicator evidence](https://files.rsupport.com/en/remoteview/documents/user-guides/RemoteView-macOS-install-guide-en.pdf) (First party)
- [Product or indicator evidence](https://files.rsupport.com/jp/remoteview/documents/user-guides/remoteview6.0-enterprise-userguide-jp.pdf) (First party)
- [Product or indicator evidence](https://files.rsupport.com/en/remoteview/documents/user-guides/RemoteView-Enterprise-User-Guide-en.pdf) (First party)
- [Product or indicator evidence](https://files.rsupport.com/en/remoteview/documents/user-guides/RemoteView-macOS-user-guide-en.pdf) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/remoteview/) (Third party)
- [LOLRMM RemoteView record](https://lolrmm.io/tools/remoteview/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
