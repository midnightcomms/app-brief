---
title: SolarWinds Dameware
slug: dameware
summary: Dameware Mini Remote Control Windows host agent used by SolarWinds remote-support products.
vendor: SolarWinds Worldwide, LLC
website: https://www.solarwinds.com/dameware
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:44:48Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Dameware
  historical_only: true
  scope_note: NVD has version-specific `solarwinds:dameware_mini_remote_control` CPEs for older releases. A current
    2026.3 client-agent CPE was not established, so the product-specific publisher advisories below are the minimum
    observed list, not a complete CPE count.
cve_snapshot:
  checked_utc: '2026-12-07T13:44:48Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves:
  - id: CVE-2026-28327
    published_utc: '2026-11-03'
    summary: DLL hijacking during installation; local access and administrator rights required; fixed in 2026.3.1.
    score: 8.2
    score_version: '3.1'
    severity: High
    evidence_url: https://www.solarwinds.com/trust-center/security-advisories/cve-2026-28327
    scope_note: SolarWinds confirms Dameware 2026.3 and earlier, fixed in 2026.3.1.
  - id: CVE-2026-28335
    published_utc: '2026-11-03'
    summary: Authenticated buffer overflow may allow remote code execution; fixed in 2026.3.1.
    score: 8.4
    score_version: '3.1'
    severity: High
    evidence_url: https://documentation.solarwinds.com/en/success_center/dameware/content/release_notes/dameware_2026-3-1_release_notes.htm
    scope_note: SolarWinds lists this as a Dameware product CVE in the 2026.3.1 release notes.
  - id: CVE-2026-28336
    published_utc: '2026-11-03'
    summary: Authenticated command injection may compromise the remotely controlled host; fixed in 2026.3.1.
    score: 9.9
    score_version: '3.1'
    severity: Critical
    evidence_url: https://www.solarwinds.com/trust-center/security-advisories/cve-2026-28336
    scope_note: SolarWinds confirms Dameware 2026.3 and earlier, fixed in 2026.3.1.
  cve_basis: vendor-advisory
supported_os:
- name: Windows
  scope: Dameware Mini Remote Control remote-host agent service.
  source: https://documentation.solarwinds.com/en/success_center/dameware/content/install-dameware-client-centralized.htm
  source_party: first-party
recent_research:
- title: 'Dameware 2026.3.1 release notes: three SolarWinds CVE fixes'
  url: https://documentation.solarwinds.com/en/success_center/dameware/content/release_notes/dameware_2026-3-1_release_notes.htm
  published_utc: '2026-11-03'
  scope_note: Publisher describes installation DLL hijacking, authenticated buffer overflow and authenticated command
    injection, and the fixed release.
indicators:
  binaries:
  - value: DWRCS.EXE
    role: Remote-host service copied to the managed computer.
    source: https://documentation.solarwinds.com/en/success_center/dameware/content/install-dameware-client-centralized.htm
    source_party: first-party
  - value: DWRCST.EXE
    role: Remote-host tray/component executable copied with the service.
    source: https://documentation.solarwinds.com/en/success_center/dameware/content/install-dameware-client-centralized.htm
    source_party: first-party
  paths:
  - value: C:\Windows\dwrcs
    role: Documented remote-host folder for manual client-agent installation.
    source: https://documentation.solarwinds.com/en/success_center/dameware/content/install-dameware-client-centralized.htm
    source_party: first-party
  domains:
  - value: solarwinds.com
    role: Publisher and license/support website; not a Dameware client session endpoint.
    source: https://lolrmm.io/tools/dameware/
    source_party: third-party
    detect: false
  certificates: []
windows_process_path_guard: true
---

# SolarWinds Dameware

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Dameware). NVD has version-specific `solarwinds:dameware_mini_remote_control` CPEs for older releases. A current 2026.3 client-agent CPE was not established, so the product-specific publisher advisories below are the minimum observed list, not a complete CPE count.

## Application brief

Dameware Remote Support and Dameware Mini Remote Control deploy the same Windows client Agent to managed computers. The remote-host service can be installed on demand, by MSI/MST or manually in `C:\Windows\dwrcs`; a Central Server and Internet Proxy are separate roles. Direct client communication uses TCP 6129 by default and may be changed. Mac/Linux remote hosts can be contacted through their own VNC server, which is a different protocol path and is not a Dameware Agent installation on those systems.

## Endpoint footprint

**Windows processes and executables**

- `DWRCS.EXE` — Remote-host service copied to the managed computer. ([first party](https://documentation.solarwinds.com/en/success_center/dameware/content/install-dameware-client-centralized.htm)).
- `DWRCST.EXE` — Remote-host tray/component executable copied with the service. ([first party](https://documentation.solarwinds.com/en/success_center/dameware/content/install-dameware-client-centralized.htm)).

**Windows folders and paths**

- `C:\Windows\dwrcs` — Documented remote-host folder for manual client-agent installation. ([first party](https://documentation.solarwinds.com/en/success_center/dameware/content/install-dameware-client-centralized.htm)).

The process and folder pairing identifies the Windows remote-host Agent, not merely a technician console. The vendor documents configurable MSI output folders, so an alternate deployment can evade the default path guard. Windows service records, DWRCS configuration and session logs should be checked for configured listener and authorization mode.

## Operating system support

- **Windows:** Dameware Mini Remote Control remote-host agent service. ([first party](https://documentation.solarwinds.com/en/success_center/dameware/content/install-dameware-client-centralized.htm)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

For direct Mini Remote Control sessions, the Agent listens on TCP 6129 by default; administrators can change the port. Internet Sessions add a customer Central Server and proxy, so there is no universal vendor relay hostname for every endpoint. Do not infer Agent presence from a visit to `solarwinds.com` or from VNC traffic on a Mac/Linux host.

**Reviewed hostname leads**

- `solarwinds.com` — Publisher and license/support website; not a Dameware client session endpoint. ([third party](https://lolrmm.io/tools/dameware/)); context only.

## Signing certificates

The reviewed sources did not establish a current, reusable Dameware remote-host signer subject or leaf certificate across releases. Verify the local `DWRCS.EXE` Authenticode signature, publisher chain, version and installation package; a SolarWinds-branded console signature is not necessarily the same agent certificate.

## Company and iconography

SolarWinds, founded in 1999 according to its official documentation footer, publishes Dameware under its orange SolarWinds identity. The product’s historical Dameware brand and current SolarWinds ownership should both be recorded during procurement. The legal contracting entity for a deployment should be read from its license agreement, not assumed from branding.

## Analyst notes

Three November 2026 vendor advisories affect Dameware 2026.3 and earlier and were addressed in 2026.3.1. Prioritize version verification, especially for remotely reachable Agent listeners and authenticated support accounts. Correlate Agent service start, port 6129, technician logon, Internet Proxy registrations and file-transfer or remote-command activity.

## TPRM intake considerations

Request the deployed Dameware edition and 2026.3.1-or-later patch evidence; assess whether Agents are reachable directly or through a proxy. Review technician MFA and authorization, Windows credential handling, end-user consent, smart-card/FIPS configuration, 6129 exposure, session audit/recording, file transfer, update trust and account/agent offboarding.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 3.** The publisher's linked advisories assign these CVE IDs in the 2026-06-07 through 2026-12-07 UTC publication window; checked 2026-12-07T13:44:48Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-28336](https://www.solarwinds.com/trust-center/security-advisories/cve-2026-28336) | 2026-11-03 | Authenticated command injection may compromise the remotely controlled host; fixed in 2026.3.1. [Vendor confirmation](https://www.solarwinds.com/trust-center/security-advisories/cve-2026-28336) | 9.9 (v3.1, Critical) |
| [CVE-2026-28335](https://documentation.solarwinds.com/en/success_center/dameware/content/release_notes/dameware_2026-3-1_release_notes.htm) | 2026-11-03 | Authenticated buffer overflow may allow remote code execution; fixed in 2026.3.1. [Vendor confirmation](https://documentation.solarwinds.com/en/success_center/dameware/content/release_notes/dameware_2026-3-1_release_notes.htm) | 8.4 (v3.1, High) |
| [CVE-2026-28327](https://www.solarwinds.com/trust-center/security-advisories/cve-2026-28327) | 2026-11-03 | DLL hijacking during installation; local access and administrator rights required; fixed in 2026.3.1. [Vendor confirmation](https://www.solarwinds.com/trust-center/security-advisories/cve-2026-28327) | 8.2 (v3.1, High) |

## Threat intelligence and security research

- [Dameware 2026.3.1 release notes: three SolarWinds CVE fixes](https://documentation.solarwinds.com/en/success_center/dameware/content/release_notes/dameware_2026-3-1_release_notes.htm) — 2026-11-03 UTC. Publisher describes installation DLL hijacking, authenticated buffer overflow and authenticated command injection, and the fixed release.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/dameware/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Windows remote-host Agent installation](https://documentation.solarwinds.com/en/success_center/dameware/content/install-dameware-client-centralized.htm) (first party)
- [Mac/Linux VNC protocol distinction](https://documentation.solarwinds.com/en/success_center/dameware/content/gsg-dmrc-connection-authentication-methods-centralized.htm) (first party)
- [Default TCP 6129 and firewall guidance](https://documentation.solarwinds.com/en/success_center/dameware/content/connecting_through_a_firewall.htm) (first party)
- [Dameware 2026.3.1 security fixes](https://documentation.solarwinds.com/en/success_center/dameware/content/release_notes/dameware_2026-3-1_release_notes.htm) (first party)
- [SolarWinds CVE-2026-28327 advisory](https://www.solarwinds.com/trust-center/security-advisories/cve-2026-28327) (first party)
- [SolarWinds CVE-2026-28336 advisory](https://www.solarwinds.com/trust-center/security-advisories/cve-2026-28336) (first party)
