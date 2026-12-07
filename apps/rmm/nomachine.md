---
title: NoMachine
slug: nomachine
vendor: NoMachine S.à r.l.
website: https://www.nomachine.com/
summary: Cross-platform remote-desktop server and client with local or network-mediated
  access.
category: rmm
supported_os:
- name: Windows
  scope: NoMachine server/client packages; Windows server executable and directories
    documented.
  source: https://kb.nomachine.com/DT07X00328?s=authentication
  source_party: first-party
- name: macOS
  scope: NoMachine.app and /etc/NX server tooling documented.
  source: https://kb.nomachine.com/DT07X00328?s=authentication
  source_party: first-party
- name: Linux
  scope: NX install tree and /etc/NX server tooling documented.
  source: https://kb.nomachine.com/DT07X00328?s=authentication
  source_party: first-party
indicators:
  binaries:
  - value: nxserver.exe
    role: Windows NoMachine server control executable
    source: https://kb.nomachine.com/DT07X00328?s=authentication
    source_party: first-party
    detect: true
  paths:
  - value: C:\ProgramData\NoMachine\nxserver\nxserver.exe
    role: Documented Windows server control path
    source: https://kb.nomachine.com/DT07X00328?s=authentication
    source_party: first-party
    detect: true
  - value: C:\Program Files\NoMachine\
    role: Default Windows 64-bit installation tree
    source: https://kb.nomachine.com/DT07X00328?s=authentication
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research:
- title: 'Security Advisory: Important action required if you downloaded the NoMachine
    Personal Edition for Windows package'
  url: https://kb.nomachine.com/SU11X00294
  published_utc: '2026-11-20'
  scope_note: Vendor reports a trojanized Windows Personal Edition installer distributed
    during a defined November 2026 window.
- title: 'NoMachine Personal Edition for Windows: the security incident of 19 and
    20 November 2026'
  url: https://kb.nomachine.com/AR11X01397
  published_utc: '2026-11-26'
  scope_note: Vendor incident analysis, indicators, and removal guidance; other products
    and OSs excluded by vendor.
- title: NoMachine nxwebrunner Heap-based Buffer Overflow Remote Code Execution Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-0786/
  published_utc: '2026-10-22'
  scope_note: CNA research on server-side web component; patch scope depends on edition/version.
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
platform_indicators:
  macOS:
    processes:
    - value: nxserver
      role: macOS NoMachine server control executable
      source: https://kb.nomachine.com/DT07X00328?s=authentication
      source_party: first-party
      detect: true
    paths:
    - value: /Applications/NoMachine.app
      role: Default macOS application bundle
      source: https://kb.nomachine.com/DT07X00328?s=authentication
      source_party: first-party
      detect: true
    - value: /etc/NX/nxserver
      role: macOS server control path
      source: https://kb.nomachine.com/DT07X00328?s=authentication
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: nxserver
      role: Linux NoMachine server control executable
      source: https://kb.nomachine.com/DT07X00328?s=authentication
      source_party: first-party
      detect: true
    paths:
    - value: /usr/NX
      role: Default Linux installation tree
      source: https://kb.nomachine.com/DT07X00328?s=authentication
      source_party: first-party
      detect: true
    - value: /etc/NX/nxserver
      role: Linux server control path
      source: https://kb.nomachine.com/DT07X00328?s=authentication
      source_party: first-party
      detect: false
---

# NoMachine

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:nomachine:nomachine:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NoMachine). NoMachine application family CPE; edition and affected version must be checked for each CVE.

## Application brief

NoMachine provides remote desktop connectivity through installed host/server and client components. Its administrator guide documents `nxserver`, `nxnode`, install roots, user authentication, session history, and privileged-account controls. Edition and major version affect available web and cloud functions.

## Endpoint footprint

For 64-bit Windows, the documented default install tree is `C:\Program Files\NoMachine`, while server control lives under `C:\ProgramData\NoMachine\nxserver`. Linux defaults to `/usr/NX`; macOS uses `/Applications/NoMachine.app`; both expose `/etc/NX/nxserver`. These are host-side artifacts; a viewer-only install has a different footprint.

**Windows executable names:** `nxserver.exe`.  **Windows paths:** `C:\ProgramData\NoMachine\nxserver\nxserver.exe`, `C:\Program Files\NoMachine\` (context).  **macOS processes:** `nxserver`.  **macOS paths:** `/Applications/NoMachine.app`, `/etc/NX/nxserver` (context).  **Linux processes:** `nxserver`.  **Linux paths:** `/usr/NX`, `/etc/NX/nxserver` (context).

## Operating system support

- **Windows:** NoMachine server/client packages; Windows server executable and directories documented. ([source](https://kb.nomachine.com/DT07X00328?s=authentication); first-party).
- **macOS:** NoMachine.app and /etc/NX server tooling documented. ([source](https://kb.nomachine.com/DT07X00328?s=authentication); first-party).
- **Linux:** NX install tree and /etc/NX server tooling documented. ([source](https://kb.nomachine.com/DT07X00328?s=authentication); first-party).

## Network telemetry

NoMachine can accept direct desktop sessions or broker through NoMachine Network. Listen ports and web-service availability vary by edition and configuration; verify `server.cfg`, listening sockets, and authorized inbound exposure. Do not assume the public vendor domain is a host's control endpoint.

## Signing certificates

The vendor's 2026 incident report distinguishes its signed legitimate Windows package from a tampered download. The current package signer is NoMachine S.à r.l.; confirm the exact file signature and release hash rather than accepting a signer name alone.

## Company and iconography

[NoMachine's company page](https://www.nomachine.com/about-us) places its headquarters in Luxembourg and supplies its product iconography. Its [subscription agreement](https://www.nomachine.com/licensing/nomachine-subscription-and-support-agreement) identifies NoMachine S.à r.l. as the contracting entity. A precise founding year was not established.

## Analyst notes

A vendor [November 2026 advisory](https://kb.nomachine.com/SU11X00294) describes a trojanized NoMachine Personal Edition Windows installer available for a limited download window; its malicious additions are not normal NoMachine indicators. Check exact package filename, download time, release hash, and the vendor's incident-response guidance before attributing any observed artifact.

## TPRM intake considerations

The host permits remote desktop and potentially privileged account access. Review exposed ports, authentication and MFA integration, session consent and recording, user role controls, update provenance, and the response to the November 2026 compromised Windows Personal Edition download. Ask which editions and release channels are in scope.

**Intake evidence requests**

- Show the managed endpoint installer, exact version, signer, and update provenance.
- Document remote-access authorization, roles, session audit logs, and retention.
- Explain data collected from endpoints, transfer destinations, residency, and deletion.
- Demonstrate offboarding, agent removal, and revocation of unattended access.

## CVEs published in the past six months

**NVD count for mapped CPE: not established.** The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:08:56Z. The NVD CVE API could not be retrieved reliably for a complete six-month family count. Vendor and CNA reports linked below confirm material issues; zero is not asserted. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Security Advisory: Important action required if you downloaded the NoMachine Personal Edition for Windows package](https://kb.nomachine.com/SU11X00294) (2026-11-20): Vendor reports a trojanized Windows Personal Edition installer distributed during a defined November 2026 window.
- [NoMachine Personal Edition for Windows: the security incident of 19 and 20 November 2026](https://kb.nomachine.com/AR11X01397) (2026-11-26): Vendor incident analysis, indicators, and removal guidance; other products and OSs excluded by vendor.
- [NoMachine nxwebrunner Heap-based Buffer Overflow Remote Code Execution Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-0786/) (2026-10-22): CNA research on server-side web component; patch scope depends on edition/version.

## Credits and sources

- [https://kb.nomachine.com/DT07X00328?s=authentication](https://kb.nomachine.com/DT07X00328?s=authentication) (First party)
- [https://kb.nomachine.com/SU11X00294](https://kb.nomachine.com/SU11X00294) (First party)
- [https://kb.nomachine.com/AR11X01397](https://kb.nomachine.com/AR11X01397) (First party)
- [https://www.nomachine.com/about-us](https://www.nomachine.com/about-us) (First party)
- [https://www.zerodayinitiative.com/advisories/ZDI-26-0786/](https://www.zerodayinitiative.com/advisories/ZDI-26-0786/) (Third party)
- [https://www.nomachine.com/](https://www.nomachine.com/) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NoMachine](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=NoMachine) (Third party)
