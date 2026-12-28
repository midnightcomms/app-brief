---
title: Sysinternals Suite
slug: sysinternals-suite
category: utilities
summary: Microsoft’s packaged Windows troubleshooting, process, system, and remote-administration utility collection.
vendor: Microsoft Corporation
website: https://learn.microsoft.com/en-us/sysinternals/downloads/sysinternals-suite
chart_aliases:
- source_type: windows
  source_id: 9P7KNL5RWT25
  name: Sysinternals Suite
  identity_source: https://www.microsoft.com/en-us/p/sysinternals-suite/9p7knl5rwt25
  corroboration_source: https://learn.microsoft.com/en-us/sysinternals/downloads/microsoft-store
  scope_note: Exact Microsoft Store Sysinternals Suite MSIX package; standalone ZIP downloads, Sysinternals
    Live, and separately installed tools use different locations.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Exact Microsoft Store MSIX bundle 9P7KNL5RWT25, package family Microsoft.SysinternalsSuite_8wekyb3d8bbwe;
    standalone tools are separate channels.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9P7KNL5RWT25?market=US&languages=en-US
  source_party: third-party
indicators:
  binaries:
  - value: Procmon.exe
    role: Publisher-documented Store bundle executable alias; require package image root to avoid conflating
      standalone downloads
    source: https://learn.microsoft.com/en-us/sysinternals/downloads/microsoft-store
    source_party: first-party
  - value: procexp.exe
    role: Publisher-documented Store bundle executable alias; require package image root to avoid conflating
      standalone downloads
    source: https://learn.microsoft.com/en-us/sysinternals/downloads/microsoft-store
    source_party: first-party
  - value: PsExec.exe
    role: Publisher-documented Store bundle executable alias; require package image root to avoid conflating
      standalone downloads
    source: https://learn.microsoft.com/en-us/sysinternals/downloads/microsoft-store
    source_party: first-party
  - value: Autoruns.exe
    role: Publisher-documented Store bundle executable alias; require package image root to avoid conflating
      standalone downloads
    source: https://learn.microsoft.com/en-us/sysinternals/downloads/microsoft-store
    source_party: first-party
  - value: sigcheck.exe
    role: Publisher-documented Store bundle executable alias; require package image root to avoid conflating
      standalone downloads
    source: https://learn.microsoft.com/en-us/sysinternals/downloads/microsoft-store
    source_party: first-party
  - value: procdump.exe
    role: Publisher-documented Store bundle executable alias; require package image root to avoid conflating
      standalone downloads
    source: https://learn.microsoft.com/en-us/sysinternals/downloads/microsoft-store
    source_party: first-party
  - value: Sysmon.exe
    role: Publisher-documented Store bundle executable alias; require package image root to avoid conflating
      standalone downloads
    source: https://learn.microsoft.com/en-us/sysinternals/downloads/microsoft-store
    source_party: first-party
  - value: RDCMan.exe
    role: Publisher-documented Store bundle executable alias; require package image root to avoid conflating
      standalone downloads
    source: https://learn.microsoft.com/en-us/sysinternals/downloads/microsoft-store
    source_party: first-party
  - value: sdelete.exe
    role: Publisher-documented Store bundle executable alias; require package image root to avoid conflating
      standalone downloads
    source: https://learn.microsoft.com/en-us/sysinternals/downloads/microsoft-store
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.SysinternalsSuite_*__8wekyb3d8bbwe
    role: Default version- and architecture-tolerant installed MSIX package root, derived from exact catalog
      package family and Microsoft package-volume rules; alternate package volumes need separate review
    source: https://displaycatalog.mp.microsoft.com/v7.0/products/9P7KNL5RWT25?market=US&languages=en-US
    source_party: third-party
  - value: C:\Users\<user>\AppData\Local\Microsoft\WindowsApps\Microsoft.SysinternalsSuite_8wekyb3d8bbwe
    role: Per-user application-execution alias directory documented by publisher; alias is a reparse point,
      not the image path
    source: https://learn.microsoft.com/en-us/sysinternals/downloads/microsoft-store
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# Sysinternals Suite

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Sysinternals%20Suite). NVD search did not establish an exact CPE for the reviewed Sysinternals Suite product. Similar names and other editions are excluded.

## Application brief

[Microsoft’s suite page](https://learn.microsoft.com/en-us/sysinternals/downloads/sysinternals-suite) describes a collection of Windows troubleshooting and administration utilities rather than one continuously running client. It includes process and file inspection, event tracing, registry and permissions inspection, remote execution, service diagnostics, and disk tools. The [Store-specific publisher guide](https://learn.microsoft.com/en-us/sysinternals/downloads/microsoft-store) says this channel is an MSIX bundle with architecture-specific packages; individual ZIP downloads and Sysinternals Live are distinct distribution channels. Some included tools, such as PsExec, ProcDump, and Sysmon, can have consequential administrative effects, but mere package installation does not mean they have run.

## Operating system support

This card covers **Windows** for the exact Store product. The wider Sysinternals project publishes some separately packaged Linux utilities, but those are not this Store MSIX identity and have no endpoint indicators on this card.

## Endpoint footprint

The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P7KNL5RWT25?market=US&languages=en-US) returns package family `Microsoft.SysinternalsSuite_8wekyb3d8bbwe`, a Microsoft Corporation package publisher subject, and a `Windows.Desktop` MSIX bundle. Microsoft documents the [default MSIX image volume](https://learn.microsoft.com/en-us/windows/msix/desktop/desktop-to-uwp-behind-the-scenes) as `C:\Program Files\WindowsApps\<package_full_name>`; the detected package-root pattern deliberately tolerates version and architecture changes. Check installed package identity or the actual process image path before concluding a named tool came from this Store bundle. A moved package volume may use a different root.

The [Store bundle’s published executable names](https://learn.microsoft.com/en-us/sysinternals/downloads/microsoft-store) are: accesschk.exe, AccessEnum.exe, ADExplorer.exe, ADInsight.exe, adrestore.exe, Autologon.exe, Autoruns.exe, autorunsc.exe, Bginfo.exe, Cacheset.exe, Clockres.exe, Contig.exe, Coreinfo.exe, CPUSTRES.EXE, ctrl2cap.exe, Dbgview.exe, Desktops.exe, disk2vhd.exe, diskext.exe, Diskmon.exe, DiskView.exe, du.exe, efsdump.exe, FindLinks.exe, handle.exe, hex2dec.exe, junction.exe, Listdlls.exe, livekd.exe, LoadOrd.exe, LoadOrdC.exe, logonsessions.exe, movefile.exe, notmyfault.exe, notmyfaultc.exe, ntfsinfo.exe, pendmoves.exe, pipelist.exe, procdump.exe, procexp.exe, Procmon.exe, PsExec.exe, psfile.exe, PsGetsid.exe, PsInfo.exe, pskill.exe, pslist.exe, PsLoggedon.exe, psloglist.exe, pspasswd.exe, psping.exe, PsService.exe, psshutdown.exe, pssuspend.exe, RAMMap.exe, RDCMan.exe, RegDelNull.exe, regjump.exe, ru.exe, sdelete.exe, ShareEnum.exe, ShellRunas.exe, sigcheck.exe, streams.exe, strings.exe, sync.exe, Sysmon.exe, tcpvcon.exe, tcpview.exe, Testlimit.exe, vmmap.exe, Volumeid.exe, whois.exe, Winobj.exe, ZoomIt.exe. The detection download focuses on nine commonly investigated images—Procmon.exe, procexp.exe, PsExec.exe, Autoruns.exe, sigcheck.exe, procdump.exe, Sysmon.exe, RDCMan.exe, sdelete.exe—and requires the package path. Other listed names are inventory for targeted follow-up, not evidence that each image ran. Microsoft says the per-user `WindowsApps\Microsoft.SysinternalsSuite_8wekyb3d8bbwe` directory contains **execution aliases**, which are reparse points; that location must not be mistaken for a process image path. Installing Sysmon as a service or copying a tool out of the bundle can create a different image location.

## Network telemetry

There is no single vendor service hostname that proves the suite is installed. PsExec can use Windows admin shares and service-control traffic for remote execution; whois and other tools have task-specific destinations. Investigate remote host, protocol, user, parent process, tool command line, and package image provenance together. Network activity alone does not identify this Store package.

## Signing certificates

The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P7KNL5RWT25?market=US&languages=en-US) lists package publisher certificate name `CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US`. This is a **package publisher identity**, not a verified leaf certificate fingerprint for each utility executable. No leaf issuer, serial, expiry, or SHA-256 fingerprint was established in this review. Verify local MSIX and image signatures when evaluating a host.

## Company and iconography

[Microsoft’s company facts](https://news.microsoft.com/facts-about-microsoft/) place its founding in 1975 in the United States. The [Store listing](https://www.microsoft.com/en-us/p/sysinternals-suite/9p7knl5rwt25) presents the Sysinternals brand and suite icon; iconography can help a human recognize the package but is not a reliable telemetry selector. Microsoft acquired the Sysinternals project after its independent origins; the current Store package is published under Microsoft Corporation, not an unrelated tool mirror.

## Analyst notes

This is an administration and dual-use toolkit. Report the exact Store product ID, package family, installed version, image path, signer, user, and observed activity. Do not infer maliciousness from a Sysinternals image or infer Store installation from an unpackaged `PsExec.exe` or `Procmon64.exe`. The Store build omits architecture suffixes that standalone ZIP binaries often use.

## TPRM intake considerations

**Potential risk.** Certain tools can inspect credentials or process memory, enumerate sensitive configuration, alter services and files, deploy a monitoring driver, or execute remotely. Output may contain personal, secret, or system details. A broadly granted installer role increases misuse impact even though the tools are legitimate.

**Questions and evidence to request.** Which tools are approved, who can launch them, and under which elevation and endpoint-control policy? How are package origin, version, and signatures verified? What logging records PsExec targets, ProcDump outputs, Sysmon configuration, retention, and access? Who owns updates, incident response, and removal? Separate Store MSIX approval from portable, Sysinternals Live, and copied binaries.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:14:12Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month source was promoted here as proof that this Store MSIX package was compromised. Legitimate dual-use utilities can appear in intrusion reporting; [MITRE ATT&CK’s PsExec software entry](https://attack.mitre.org/software/S0029/) provides background context, not a recent Store-package incident or a determination about a specific deployment.

## Sources

- [Exact Microsoft Store listing](https://www.microsoft.com/en-us/p/sysinternals-suite/9p7knl5rwt25) (Store platform; product identity and visual listing; reviewed 2026-12-28T16:12:24Z)
- [Microsoft display catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P7KNL5RWT25?market=US&languages=en-US) (Store platform; product ID, package family, package publisher name and Windows desktop packages; reviewed 2026-12-28T16:12:24Z)
- [Microsoft Store-specific Sysinternals guide](https://learn.microsoft.com/en-us/sysinternals/downloads/microsoft-store) (First party; MSIX delivery, executable names, alias directory, architecture behavior; reviewed 2026-12-28T16:12:24Z)
- [Microsoft Sysinternals Suite overview](https://learn.microsoft.com/en-us/sysinternals/downloads/sysinternals-suite) (First party; utility scope; reviewed 2026-12-28T16:12:24Z)
- [Microsoft MSIX installation rules](https://learn.microsoft.com/en-us/windows/msix/desktop/desktop-to-uwp-behind-the-scenes) (First party; default package image volume and caveats; reviewed 2026-12-28T16:12:24Z)
- [Microsoft company facts](https://news.microsoft.com/facts-about-microsoft/) (First party; company founding and origin; reviewed 2026-12-28T16:12:24Z)
- [MITRE PsExec background](https://attack.mitre.org/software/S0029/) (Third party; dual-use context, not a recent package-specific finding; reviewed 2026-12-28T16:12:24Z)
