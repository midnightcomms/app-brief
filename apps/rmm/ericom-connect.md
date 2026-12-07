---
title: Ericom Connect
slug: ericom-connect
vendor: Ericom Software Ltd.
website: https://www.ericom.com/
summary: Remote application and desktop delivery platform with Windows and Linux Remote Agent host components.
category: rmm
supported_os:
- name: Windows
  scope: Ericom Connect server and Remote Agent host for published Windows desktops/applications.
  source: https://ericom-tec.ashisuto.co.jp/docs/ecn95/_downloads/EricomConnect95.pdf#page=13
  source_party: third-party
- name: Linux
  scope: Linux Type 2 Remote Agent for published desktops and applications, documented in Connect 9.5.
  source: https://ericom-tec.ashisuto.co.jp/docs/ecn95/admin/expansion.html
  source_party: third-party
indicators:
  binaries:
  - value: EricomConnectRemoteHost_x64.exe
    role: Type 1 Remote Agent installer for 64-bit Windows host.
    source: https://ericom-tec.ashisuto.co.jp/docs/ecn95/_downloads/EricomConnect95.pdf#page=13
    source_party: third-party
    detect: false
  - value: EricomConnectRemoteAgentT2_x64.exe
    role: Type 2 Remote Agent installer for 64-bit Windows.
    source: https://ericom-tec.ashisuto.co.jp/docs/ecn95/_downloads/EricomConnect95.pdf#page=13
    source_party: third-party
    detect: false
  - value: EricomConnect.exe
    role: Ericom Connect platform installer; server-side package, not proof of an enrolled remote host.
    source: https://ericom-tec.ashisuto.co.jp/docs/ecn95/_downloads/EricomConnect95.pdf#page=13
    source_party: third-party
    detect: false
  - value: RemoteAgentConfigTool_4_5.exe
    role: Installed Windows Remote Agent enrollment and configuration tool in the version 9.5 deployment guide.
    source: https://ericom-tec.ashisuto.co.jp/docs/ecn95/admin/expansion.html
    source_party: third-party
  paths:
  - value: C:\Program Files\Ericom Software\Ericom Connect Remote Agent Client\RemoteAgentConfigTool_4_5.exe
    role: Version 9.5 Windows Remote Agent configuration-tool path; execution indicates setup or maintenance.
    source: https://ericom-tec.ashisuto.co.jp/docs/ecn95/admin/expansion.html
    source_party: third-party
  domains:
  - value: ericom.com
    role: Publisher website; tenant Remote Agent service address is deployment-specific.
    source: https://www.ericom.com/documentation/ericom-connect-log/
    source_party: first-party
    detect: false
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: ericom-connect-remote-agent
      role: Linux Type 2 Remote Agent binary named in the product deployment command.
      source: https://ericom-tec.ashisuto.co.jp/docs/ecn95/admin/expansion.html
      source_party: third-party
    paths:
    - value: /opt/ericom/ericom-connect-remote-agent/ericom-connect-remote-agent
      role: Linux Type 2 Remote Agent executable path documented for Connect 9.5.
      source: https://ericom-tec.ashisuto.co.jp/docs/ecn95/admin/expansion.html
      source_party: third-party
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ericom%20Connect
  scope_note: No exact Ericom Connect application CPE was confirmed during this review; historical package
    names and AccessNow are distinct scopes.
cve_snapshot:
  checked_utc: '2026-12-07T16:57:29Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T16:57:29Z'
---

# Ericom Connect

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ericom%20Connect). No exact Ericom Connect application CPE was confirmed during this review; historical package names and AccessNow are distinct scopes.

## Application brief

Ericom Connect brokers access to published Windows and Linux desktops and applications through a server, remote agents and optional browser front ends. The Type 1 Remote Agent host and Type 2 agent packages are named separately in the product’s package manifest. This card describes the Connect remote-host deployment rather than Ericom AccessNow browser client alone.

## Endpoint footprint

The product-scoped reseller manual identifies `EricomConnectRemoteHost_x64.exe` and `EricomConnectRemoteAgentT2_x64.exe` as Windows **installers**, while `EricomConnect.exe` installs the main platform. Those installer names remain context only. The Connect 9.5 deployment guide gives the installed Windows enrollment tool `C:\Program Files\Ericom Software\Ericom Connect Remote Agent Client\RemoteAgentConfigTool_4_5.exe`. It also runs the Linux Type 2 host agent from `/opt/ericom/ericom-connect-remote-agent/ericom-connect-remote-agent` and names its `ericom-connect-remote-agent` service. These are version-specific host artifacts, not guaranteed current defaults. A Windows persistent service executable and native macOS host agent were not verified.

## Operating system support

- **Windows:** Ericom Connect server and Remote Agent host for published Windows desktops/applications. ([third-party](https://ericom-tec.ashisuto.co.jp/docs/ecn95/_downloads/EricomConnect95.pdf#page=13)).
- **Linux:** Linux Type 2 Remote Agent for published desktops and applications, documented in Connect 9.5. ([third-party](https://ericom-tec.ashisuto.co.jp/docs/ecn95/admin/expansion.html)).

## Network telemetry

The Remote Agent is configured with an Ericom Remote Agent Web Service address that can be a tenant or load-balancer endpoint; it is not a universal `ericom.com` host. Correlate package installation with configured service address, host registration and administrative audit events. Restrict hunts to organization-approved Connect infrastructure.

## Signing certificates

No current product-specific signer or leaf certificate was verified for the cited package versions. Validate each Windows installer and installed service locally before code-signing enforcement.

## Company and iconography

Ericom Software was an Israel-based remote access company acquired by Cradlepoint, an Ericsson subsidiary, in 2023. Ericom Connect branding generally uses Ericom’s blue wordmark; the reseller package may carry localized or partner branding. A precise founding year for the legal entity was not established.

## Analyst notes

The installer basenames identify package media, while the configuration-tool process identifies setup or maintenance rather than an active user session. Linux Remote Agent service execution is stronger host evidence. AccessNow, AccessPad and Connect share a product family but have distinct roles; do not infer a native host from a browser visit. The reseller documentation is historical version 9.5 and may not describe current releases.

## TPRM intake considerations

Ask for the deployment topology, published desktop scope, web-service endpoint inventory, authentication and MFA, privileged operator roles, session recording, clipboard/file transfer, certificate renewal, patch support, reseller/subprocessor role, residency and server exposure. Verify whether AccessNow is included in the contracted edition.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T16:57:29Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No Ericom Connect-specific security or malware research story published in the six-month window was verified in this pass.

## Sources and credits

- [Ericom Connect package manifest](https://ericom-tec.ashisuto.co.jp/docs/ecn95/_downloads/EricomConnect95.pdf#page=13) (third-party)
- [Remote Agent deployment manual](https://ericom-tec.ashisuto.co.jp/eol/docs/ecn93/admin/adminguide.html) (third-party)
- [Windows and Linux Remote Agent deployment paths](https://ericom-tec.ashisuto.co.jp/docs/ecn95/admin/expansion.html) (third-party)
- [Ericom product documentation](https://www.ericom.com/documentation/ericom-connect-log/) (first-party)
- [Ericom acquisition announcement](https://www.ericom.com/blog/ericom-joins-cradlepoint/) (first-party)
- [LOLRMM Ericom Connect record](https://lolrmm.io/tools/ericom-connect/) (third-party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (third-party)
