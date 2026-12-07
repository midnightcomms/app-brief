---
title: TightVNC
slug: tightvnc
vendor: GlavSoft LLC
website: https://www.tightvnc.com/
summary: VNC server and viewer for remote desktop control, with current Windows and legacy Unix editions.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:02:58Z'
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:tightvnc:tightvnc:*:*:*:*:*:*:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=TightVNC
  scope_note: NVD maps the TightVNC family including older branches; version and Windows/Unix edition must be checked
    before applying a CVE to an endpoint.
cve_snapshot:
  cves: []
  checked_utc: '2026-12-07T17:02:58Z'
  window_start_utc: '2026-06-07'
  count_status: unknown
  count_note: NVD API access was unavailable during this review; a complete six-month query against the matched
    TightVNC CPE could not be confirmed.
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
supported_os:
- name: Windows
  scope: TightVNC Server and Viewer package for Windows.
  source: https://www.tightvnc.com/download.php
  source_party: first-party
- name: Linux
  scope: Legacy 1.3.10 Unix/Linux server source distribution; not current Windows 2.x parity.
  source: https://www.tightvnc.com/download/
  source_party: first-party
recent_research:
- title: TightVNC for Windows 2.8.88 Released
  url: https://www.tightvnc.com/news.php
  published_utc: '2026-06-19'
  scope_note: Publisher release notice cites security and stability fixes to Server and Viewer but no CVE identifiers.
indicators:
  binaries:
  - value: tvnserver.exe
    role: TightVNC Windows Server service image.
    source: https://www.tightvnc.com/doc/win/TightVNC_2.7_for_Windows_Server_Command-Line_Options.pdf
    source_party: first-party
  - value: tvnviewer.exe
    role: TightVNC Windows Viewer operator-side image.
    source: https://www.tightvnc.com/doc/win/TightVNC_2.7_for_Windows_Installing_from_MSI_Packages.pdf
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\TightVNC\tvnserver.exe
    role: Vendor documented Windows Server path for the 2.x family; verify 4.x layout.
    source: https://www.tightvnc.com/doc/win/TightVNC_2.7_for_Windows_Server_Command-Line_Options.pdf
    source_party: first-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  Linux:
    processes: []
    paths: []
---

# TightVNC

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:tightvnc:tightvnc:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=TightVNC). NVD maps the TightVNC family including older branches; version and Windows/Unix edition must be checked before applying a CVE to an endpoint.

## Application brief

TightVNC is a VNC remote desktop server and viewer. A Windows Server service permits interactive remote control of a host, while Viewer is an operator-side client. The old Unix/Linux 1.3.10 source branch is distinct from current Windows packages; Mac users are directed to Java Viewer or VNC-compatible alternatives rather than a native TightVNC host build.

## Endpoint footprint

Vendor command-line documentation names Windows `tvnserver.exe` under `C:\Program Files\TightVNC\`; `tvnviewer.exe` is the viewer and context only. The path is documented for 2.x and must be rechecked on 4.x packages. Linux 1.3.10 is a legacy source release; a current package-specific Linux executable path was not verified, so no Unix detection is generated. The vendor FAQ says no native Mac edition.

## Operating system support

- **Windows:** TightVNC Server and Viewer package for Windows. ([source](https://www.tightvnc.com/download.php), first party).
- **Linux:** Legacy 1.3.10 Unix/Linux server source distribution; not current Windows 2.x parity. ([source](https://www.tightvnc.com/download/), first party).

## Network telemetry

TightVNC Server accepts VNC/RFB connections on a configured listener, commonly TCP 5900; some legacy versions expose a Java viewer HTTP service on 5800. There is no required vendor cloud domain for direct sessions. Investigate listening ports, inbound peers, authentication and whether the connection traverses a VPN or encrypted tunnel.

## Signing certificates

A third-party 2.8.88 MSI sample records an `OOO GlavSoft` signer, including Tomsk locality, but that observation does not establish a current Server executable certificate or its validity. Confirm the signature and chain on the deployed package.

## Company and iconography

GlavSoft says the TightVNC project began in 2000 and the company was formally founded in 2006 in Tomsk, Russia. The product retains TightVNC branding across GPL and commercial packages, but licensing and protection features differ by generation and edition.

## Analyst notes

A Server process can expose a high-privilege remote desktop entry point. Distinguish the Windows server from the viewer, check exact version and listener binding, and avoid treating the old Unix branch as current patched Windows code. The June 2026 2.8.88 release cites crash and memory-safety fixes without assigning CVE IDs.

## TPRM intake considerations

Confirm edition, license, current support branch, patch cadence, authentication strength, encryption/TLS or tunnel requirements, listener exposure, session logs, file transfer, clipboard and unattended-service controls. Review supplier jurisdiction and software supply-chain policy with procurement.

## CVEs published in the past six months

**NVD count for mapped CPE: not established.** The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:02:58Z. NVD API access was unavailable during this review; a complete six-month query against the matched TightVNC CPE could not be confirmed. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [TightVNC for Windows 2.8.88 Released](https://www.tightvnc.com/news.php) (2026-06-19 UTC). Publisher release notice cites security and stability fixes to Server and Viewer but no CVE identifiers.

## Sources and credits

- [Product or indicator evidence](https://glavsoft.com/) (first party)
- [Product or indicator evidence](https://glavsoft.ru/contacts/) (first party)
- [Product or indicator evidence](https://www.tightvnc.com/) (first party)
- [Product or indicator evidence](https://www.tightvnc.com/doc/win/TightVNC_2.7_for_Windows_Server_Command-Line_Options.pdf) (first party)
- [Product or indicator evidence](https://www.tightvnc.com/download.php) (first party)
- [Product or indicator evidence](https://www.tightvnc.com/download/) (first party)
- [Product or indicator evidence](https://www.tightvnc.com/faq.php) (first party)
- [Product or indicator evidence](https://www.tightvnc.com/news.php) (first party)
