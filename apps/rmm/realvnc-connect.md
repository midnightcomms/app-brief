---
title: RealVNC Connect (Server)
slug: realvnc-connect
vendor: RealVNC Limited
website: https://www.realvnc.com/en/connect/
summary: Cross-platform remote desktop host with cloud-brokered or direct VNC sessions.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:02:58Z'
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:realvnc:vnc_server:*:*:*:*:*:*:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RealVNC%20Connect%20%28Server%29
  scope_note: The NVD family maps RealVNC Server, particularly older v7 naming; it does not by itself cover every
    Connect v8 app, Viewer or OEM edition.
cve_snapshot:
  cves:
  - id: CVE-2026-137738
    published_utc: '2026-11-20'
    summary: Pre-authentication UDP connection memory-safety flaw can allow remote code execution or denial of service
      in affected RealVNC Server, Viewer and Connect editions.
    score: 9.8
    score_version: '3.1'
    severity: CRITICAL
    scope_note: RealVNC Server 6.4.0–7.19.0 and RealVNC Connect App through 8.6.1; fixed in Server 7.19.1 and Connect
      App 8.6.2.
    evidence_url: https://help.realvnc.com/hc/en-us/articles/40824627217949-Security-Advisory-UDP-based-connection-vulnerability
  checked_utc: '2026-12-07T17:02:58Z'
  window_start_utc: '2026-06-07'
  cve_basis: vendor-advisory
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
supported_os:
- name: Windows
  scope: RealVNC Server service host.
  source: https://help.realvnc.com/hc/en-us/articles/360002253218-Starting-and-Stopping-RealVNC-Connect
  source_party: first-party
- name: macOS
  scope: RealVNC Server host package and service.
  source: https://help.realvnc.com/hc/en-us/articles/360002253198-Installing-and-Removing-RealVNC-Connect-Advanced-users
  source_party: first-party
- name: Linux
  scope: RealVNC Server service and user-mode host.
  source: https://help.realvnc.com/hc/en-us/articles/360002251417-RealVNC-Connect-Programs-Linux
  source_party: first-party
recent_research:
- title: 'Security Advisory: UDP-based connection vulnerability'
  url: https://help.realvnc.com/hc/en-us/articles/40824627217949-Security-Advisory-UDP-based-connection-vulnerability
  published_utc: '2026-11-20'
  scope_note: Publisher advisory RVNC-2026-001 covers affected desktop Server, Viewer and Connect editions and fixed
    versions.
indicators:
  binaries:
  - value: vncserver.exe
    role: RealVNC Server Windows service/user-mode host image; generic name should be path-guarded.
    source: https://help.realvnc.com/hc/en-us/articles/360002253218-Starting-and-Stopping-RealVNC-Connect
    source_party: first-party
  - value: vncviewer.exe
    role: RealVNC Viewer operator-side client; not host enrollment.
    source: https://help.realvnc.com/hc/en-us/articles/360002253218-Starting-and-Stopping-RealVNC-Connect
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\RealVNC\VNC Server\vncserver.exe
    role: RealVNC Server v7 default Windows path; newer Connect v8 layout differs.
    source: https://help.realvnc.com/hc/en-us/articles/360003301217-Using-RealVNC-Connect-to-control-a-Windows-user-s-Remote-Desktop-RDP-session
    source_party: first-party
  domains:
  - value: '*.services.vnc.com'
    role: Vendor cloud service wildcard; shared across Viewer, Server and On-Demand Assist.
    source: https://help.realvnc.com/hc/en-us/articles/360002253158-Network-Access-Requirements
    source_party: first-party
  - value: connect-api.services.vnc.com
    role: RealVNC Connect API gateway; shared platform service.
    source: https://help.realvnc.com/hc/en-us/articles/360002253158-Network-Access-Requirements
    source_party: first-party
    detect: false
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: vncserver
      role: RealVNC Server macOS host service binary.
      source: https://help.realvnc.com/hc/en-us/articles/6449870411037-Can-I-launch-RealVNC-Viewer-from-a-link-on-a-web-page-or-program-using-URIs
      source_party: first-party
    paths:
    - value: /Library/vnc/vncserver
      role: Vendor documented macOS server executable path.
      source: https://help.realvnc.com/hc/en-us/articles/6449870411037-Can-I-launch-RealVNC-Viewer-from-a-link-on-a-web-page-or-program-using-URIs
      source_party: first-party
  Linux:
    processes:
    - value: vncserver-x11-serviced
      role: Linux service-mode RealVNC Server daemon.
      source: https://help.realvnc.com/hc/en-us/articles/360002251417-RealVNC-Connect-Programs-Linux
      source_party: first-party
    paths:
    - value: /usr/bin/vncserver-x11-serviced
      role: Vendor says Linux binaries install under /usr/bin or /usr/local/bin; verify actual package path.
      source: https://help.realvnc.com/hc/en-us/articles/360002253218-Starting-and-Stopping-RealVNC-Connect
      source_party: first-party
      detect: false
---

# RealVNC Connect (Server)

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:realvnc:vnc_server:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RealVNC%20Connect%20%28Server%29). The NVD family maps RealVNC Server, particularly older v7 naming; it does not by itself cover every Connect v8 app, Viewer or OEM edition.

## Application brief

RealVNC Connect comprises Server on the remote host, Viewer on an operator device and a management portal. Server can accept direct connections or use RealVNC cloud discovery and relay; offline licensing can remove the cloud requirement. This card identifies the host-side Server v7 footprint where exact paths are known and notes that Connect app v8 may use a different Windows layout.

## Endpoint footprint

Vendor documentation gives Windows `vncserver.exe` at `C:\Program Files\RealVNC\VNC Server\` for Server v7 and a default service mode. macOS documentation uses `/Library/vnc/vncserver`; Linux names the `vncserver-x11-serviced` daemon and user-mode `vncserver-x11`. The Linux documentation allows `/usr/bin` or `/usr/local/bin`, so the path is context only while the process name drives Unix detection. `vncviewer.exe` is operator-side, not proof of a host.

## Operating system support

- **Windows:** RealVNC Server service host. ([source](https://help.realvnc.com/hc/en-us/articles/360002253218-Starting-and-Stopping-RealVNC-Connect), first party).
- **macOS:** RealVNC Server host package and service. ([source](https://help.realvnc.com/hc/en-us/articles/360002253198-Installing-and-Removing-RealVNC-Connect-Advanced-users), first party).
- **Linux:** RealVNC Server service and user-mode host. ([source](https://help.realvnc.com/hc/en-us/articles/360002251417-RealVNC-Connect-Programs-Linux), first party).

## Network telemetry

Cloud-enabled Server and Viewer contact `*.services.vnc.com` over TLS; direct/offline deployments may never reach that domain and can listen for RFB on a configured port (5900 is a common default). The domain is platform-wide, so pair DNS/SNI with a host process or installed service. Vendor network requirements also list update and API endpoints; those are not unique to Server presence.

## Signing certificates

RealVNC Limited is the product publisher, but a current Server build certificate subject, thumbprint and expiry were not independently verified. Do not use the publisher’s corporate name as a cryptographic signer assertion.

## Company and iconography

RealVNC Limited formed in 2002 in Cambridge, United Kingdom, from the original VNC technology lineage. Current product iconography uses RealVNC/Connect branding, while installed Server and Viewer retain VNC executable names. OEM deployments may rebrand the visible application.

## Analyst notes

CVE-2026-137738 is a pre-authentication UDP connection memory-safety issue across affected Server, Viewer and Connect releases; it is fixed in Server 7.19.1 and Connect app 8.6.2. Check installed edition/version and whether UDP cloud or direct connections are enabled. A v7 path detector will miss v8-only layouts until separately sourced.

## TPRM intake considerations

Confirm cloud versus direct/offline licensing, relay geography, session data flow, MFA/SSO, device enrollment, password scheme, permission roles, recording and file-transfer policy, port exposure, logging and CVE-2026-137738 patch state. Request endpoint version inventory for Windows, Mac and Linux.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 1.** The publisher's linked advisories assign these CVE IDs in the 2026-06-07 through 2026-12-07 UTC publication window; checked 2026-12-07T17:02:58Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-137738](https://help.realvnc.com/hc/en-us/articles/40824627217949-Security-Advisory-UDP-based-connection-vulnerability) | 2026-11-20 | Pre-authentication UDP connection memory-safety flaw can allow remote code execution or denial of service in affected RealVNC Server, Viewer and Connect editions. [Vendor confirmation](https://help.realvnc.com/hc/en-us/articles/40824627217949-Security-Advisory-UDP-based-connection-vulnerability) | 9.8 (v3.1, CRITICAL) |

## Threat intelligence and security research

- [Security Advisory: UDP-based connection vulnerability](https://help.realvnc.com/hc/en-us/articles/40824627217949-Security-Advisory-UDP-based-connection-vulnerability) (2026-11-20 UTC). Publisher advisory RVNC-2026-001 covers affected desktop Server, Viewer and Connect editions and fixed versions.

## Sources and credits

- [Product or indicator evidence](https://help.realvnc.com/hc/en-us/articles/360002251417-RealVNC-Connect-Programs-Linux) (first party)
- [Product or indicator evidence](https://help.realvnc.com/hc/en-us/articles/360002252798-Supported-Platforms-for-RealVNC-Connect-v7) (first party)
- [Product or indicator evidence](https://help.realvnc.com/hc/en-us/articles/360002253158-Network-Access-Requirements) (first party)
- [Product or indicator evidence](https://help.realvnc.com/hc/en-us/articles/360002253198-Installing-and-Removing-RealVNC-Connect-Advanced-users) (first party)
- [Product or indicator evidence](https://help.realvnc.com/hc/en-us/articles/360002253218-Starting-and-Stopping-RealVNC-Connect) (first party)
- [Product or indicator evidence](https://help.realvnc.com/hc/en-us/articles/360003301217-Using-RealVNC-Connect-to-control-a-Windows-user-s-Remote-Desktop-RDP-session) (first party)
- [Product or indicator evidence](https://help.realvnc.com/hc/en-us/articles/360015440771-What-are-RealVNC-Connect-RealVNC-Server-and-RealVNC-Viewer-Which-app-do-I-install-where-and-where-can-I-download-them) (first party)
- [Product or indicator evidence](https://help.realvnc.com/hc/en-us/articles/40824627217949-Security-Advisory-UDP-based-connection-vulnerability) (first party)
- [Product or indicator evidence](https://help.realvnc.com/hc/en-us/articles/6449870411037-Can-I-launch-RealVNC-Viewer-from-a-link-on-a-web-page-or-program-using-URIs) (first party)
- [Product or indicator evidence](https://www.realvnc.com/en/connect/) (first party)
- [Product or indicator evidence](https://www.realvnc.com/wp-content/uploads/2025/02/RealVNC-SDK-OEM-Integration-eBook-min.pdf) (first party)
