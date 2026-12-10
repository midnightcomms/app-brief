---
title: MyIVO
slug: myivo
vendor: Aleric Technology, Inc.
website: https://myivo.com/
summary: Historical Aleric remote-support and desktop-access client with a persistent Windows service and manager installed under Aleric's MyIVO directory.
category: rmm
updated: '2026-12-10'
updated_utc: '2026-12-10T13:27:29Z'
supported_os:
- name: Windows
  scope: Observed MyIVO manager, service, and desktop-discovery component in the Aleric Windows program directory.
  source: https://www.bleepingcomputer.com/forums/t/298203/malware/
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: myivomgr.exe
    role: MyIVO Windows startup manager observed in the Aleric MyIVO bin folder.
    source: https://www.bleepingcomputer.com/forums/t/298203/malware/
    source_party: third-party
  - value: myivosrv.exe
    role: MyIVO persistent Windows service executable observed in independent diagnostic logs.
    source: https://www.bleepingcomputer.com/forums/t/298203/malware/
    source_party: third-party
  - value: myivodds.exe
    role: MyIVO component observed as a running process under the same Aleric program directory.
    source: https://www.bleepingcomputer.com/forums/t/298203/malware/
    source_party: third-party
  - value: Myivomanager.exe
    role: Historical MyIVO Beta RC8 manager/download filename; exact deployed package path was not established.
    source: https://en.freedownloadmanager.org/Windows-PC/MyIVO-Beta-RC8-FREE.html
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Aleric\MyIVO\bin\
    role: Independently observed Windows manager, service, and discovery directory; required for process attribution.
    source: https://www.bleepingcomputer.com/forums/t/298203/malware/
    source_party: third-party
  domains:
  - value: myivo.com
    role: Historical product domain; no stable MyIVO agent relay or control hostname was verified.
    source: https://en.freedownloadmanager.org/Windows-PC/MyIVO-Beta-RC8-FREE.html
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=MyIVO
  scope_note: No exact Aleric MyIVO product CPE was returned; similarly named IVO and iVi products are unrelated.
cve_snapshot:
  checked_utc: '2026-12-10T13:27:29Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# MyIVO

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=MyIVO). No exact Aleric MyIVO product CPE was returned; similarly named IVO and iVi products are unrelated.

## Application brief

MyIVO was Aleric Technology's remote desktop and collaboration service. The historical [Beta RC8 catalog entry](https://en.freedownloadmanager.org/Windows-PC/MyIVO-Beta-RC8-FREE.html) describes controlling a remote computer and conducting web meetings. A [customer discussion](https://community.bitdefender.com/en/categories/129-bitdefender-2008-products/p3) states that its Windows service was used for remote technical support. The product description also claims access to Windows, Mac OS, and Linux targets, but the reviewed evidence establishes an installed MyIVO endpoint only for Windows; it does not identify native Mac or Linux package names or paths.

## Endpoint footprint

An [independent diagnostic log](https://www.bleepingcomputer.com/forums/t/298203/malware/) records `myivomgr.exe`, `myivosrv.exe`, and `myivodds.exe` under `C:\Program Files\Aleric\MyIVO\bin\`. A separate [HijackThis log](https://www.malwareremoval.com/forum/viewtopic.php?f=11&t=37961) identifies `myivomgr.exe` as a startup entry and `myivosrv.exe` as the `MyIVO` Windows service in that same directory. These logs were posted during unrelated malware troubleshooting; they establish observed file paths and service names, not that MyIVO itself was malware. The historical `Myivomanager.exe` catalog filename is retained as context until its installed build is tied to this directory. The generated process searches guard the observed names with the Aleric folder to reduce false attribution.

## Operating system support

- **Windows:** Observed persistent service and manager in the Aleric MyIVO directory ([diagnostic log](https://www.bleepingcomputer.com/forums/t/298203/malware/); third party).

The [historical developer description](https://en.freedownloadmanager.org/Windows-PC/MyIVO-Beta-RC8-FREE.html) claims access to remote computers running macOS and Linux, but a native MyIVO agent or client for either OS was not independently verified. Those targets are not represented as installed endpoint coverage.

## Network telemetry

`myivo.com` was the historical product domain, and a personal [professional profile](https://www.linkedin.com/in/vincent-hsieh-3b95934) links `beta.myivo.com` with MyIVO cloud management. Neither source establishes a stable agent relay hostname, port, or current ownership. The observed Windows service has a [firewall exception](https://www.bleepingcomputer.com/forums/t/298203/malware/) in an old diagnostic record, but that does not identify the remote peer. Correlate outbound or inbound connections with the guarded MyIVO service process and the authorized support workflow rather than detecting all traffic to the historical domain.

## Signing certificates

No sample-level Authenticode subject or signing certificate was independently verified for `myivomgr.exe`, `myivosrv.exe`, or `myivodds.exe`. The company name in the installed path and software catalogs is publisher context only. Check signature state, exact hash, PE product metadata, and installed version for any discovered binary.

## Company and iconography

The [US trademark record](https://uspto.report/TM/76560596/) identifies **Aleric Technology, Inc.** in **Cupertino, California, United States**, and covers secure access and control of internet-connected desktop environments. The company's founding year was not independently established; the trademark filing does not by itself prove incorporation. The historical product catalog shows a MyIVO screenshot but no verifiable reusable high-resolution icon. MyIVO must not be conflated with similarly named IVO or iVi products from other vendors.

## Analyst notes

Check the `MyIVO` Windows service registration, startup entry, full Aleric path, hash, and remote destinations. Preserve logs showing when and by whom a support session was initiated. A historical MyIVO file on a machine with unrelated malware is a separate investigative question, not automatic evidence of malicious MyIVO behavior. The product is old; verify its owner and support status before accepting continued presence.

## TPRM intake considerations

MyIVO's remote desktop and meeting features permit screen viewing and possible control of an endpoint. Intake should confirm present operator and maintenance status, account security, consent, session logging, data transfers, relay location, retention, and the process for removing the Windows service. An unsupported legacy service creates persistence and patching concerns even where it was originally approved.

**Intake evidence requests**

- Supply the exact installed build, hashes, signature chain, current vendor contact, and end-of-support date.
- Explain technician identity, MFA, session initiation and consent, remote-control rights, and revocation.
- Document service permissions, firewall rules, data flows, meeting records, and relay geography.
- Show uninstall and credential retirement steps for legacy MyIVO endpoints.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:27:29Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No article from the preceding six months was independently verified as discussing this exact Aleric MyIVO product. Older malware-cleanup logs were used only to validate the historical endpoint paths and service; they are not a current threat-intelligence finding about MyIVO.

## Sources and credits

- [MyIVO historical product and OS-target description](https://en.freedownloadmanager.org/Windows-PC/MyIVO-Beta-RC8-FREE.html) (Third party)
- [MyIVO endpoint process and folder observations](https://www.bleepingcomputer.com/forums/t/298203/malware/) (Third party)
- [Independent MyIVO service and startup log](https://www.malwareremoval.com/forum/viewtopic.php?f=11&t=37961) (Third party)
- [Aleric Technology IVO trademark record](https://uspto.report/TM/76560596/) (Third party)
- [LOLRMM MyIVO source lead](https://lolrmm.io/tools/myivo/) (Third party)
