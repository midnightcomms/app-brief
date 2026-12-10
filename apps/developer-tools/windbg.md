---
title: WinDbg
slug: windbg
category: developer-tools
summary: Microsoft Windows debugger for user-mode and kernel-mode crash, memory, and trace analysis.
vendor: Microsoft
website: https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Microsoft.WinDbg Store package for Windows 10 version 1607 or later and Windows 11; classic SDK WinDbg is a separate deployment.
  source: https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/
  source_party: first-party
indicators:
  binaries:
  - value: DbgX.Shell.exe
    role: Store-package WinDbg graphical shell process
    source: https://learn.microsoft.com/en-us/answers/questions/3878283/where-is-windbg-exe
    source_party: third-party
  - value: WinDbgX.exe
    role: Documented command-line launcher; context only because it can resolve through an app execution alias
    source: https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/windbg-command-line-preview
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.WinDbg_
    role: Version-independent Store package prefix for DbgX.Shell.exe
    source: https://learn.microsoft.com/en-us/answers/questions/3878283/where-is-windbg-exe
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
windows_process_path_guard: true
---

# WinDbg

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:microsoft:windbg:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20WinDbg). NVD has Microsoft WinDbg 1.x application CPEs including Store-era versions; distinguish them from Windows OS and SDK components by version.

## Application brief

[WinDbg](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/) analyzes user-mode and kernel-mode crashes, live debugging sessions, registers, memory, scripts, and time-travel traces. Microsoft says this Store-distributed application was formerly named WinDbg Preview and uses the same underlying debugger engine as WinDbg classic. The ranked [Store item 9PGJGD53TN86](https://www.microsoft.com/en-us/p/windbg/9pgjgd53tn86) is a distribution identity, not proof that a debugger session is active.

## Operating system support

Microsoft documents **Windows 10 version 1607 or later** and **Windows 11**, on x64 and ARM64. The classic debugger installed with the Windows SDK or WDK has different packaging and should not be attributed to this Store card solely from the name `windbg.exe`.

## Endpoint footprint

A [Microsoft Q&A installation observation](https://learn.microsoft.com/en-us/answers/questions/3878283/where-is-windbg-exe) gives the Store executable as `DbgX.Shell.exe` under `C:\Program Files\WindowsApps\Microsoft.WinDbg_1.2504.15001.0_x64__8wekyb3d8bbwe\`. Microsoft's [command-line guide](https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/windbg-command-line-preview) also documents `WinDbgX.exe` as a launcher, which may be an app execution alias; it is context only. Use package inventory and the version-independent Store path prefix with `DbgX.Shell.exe` to distinguish this package from classic WinDbg.

## Network telemetry

Symbol servers, remote-debugging endpoints, extensions, and update checks depend on user configuration. No fixed destination unique to Store WinDbg was verified. Investigate remote debug connections and symbol paths in session context instead of assigning all Microsoft download traffic to this product.

## Signing certificates

Microsoft distributes the package through its Store listing, but the cited process/path observation does not provide a current Authenticode leaf certificate or verified signer for `DbgX.Shell.exe`. Verify the installed package signature and executable signer locally.

## Company and iconography

[Microsoft](https://news.microsoft.com/facts-about-microsoft/) was founded in **1975** in the **United States**. The [WinDbg install page](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/) displays Microsoft's current debugger icon; iconography alone cannot establish a trusted package.

## Analyst notes

WinDbg is a legitimate developer and incident-response tool. It can inspect process memory, crash dumps, and kernel state, so a launch may be normal on engineering devices but unusual elsewhere. Correlate the package family, user, parent process, command line, dump-file access, symbol path, and remote debugging transport before making an incident judgment.

## TPRM intake considerations

**Potential risk.** Dump files and live debug sessions can expose secrets and personal data in process memory. Extensions and symbol servers introduce external code and data destinations, while remote debugging can expose privileged system state.

**Questions and evidence to request.** Establish approved users and devices, dump retention and encryption, symbol-server allowlists, extension provenance, remote-debugging authorization, administrative rights, Store update ownership, and how sensitive artifacts are shared or deleted.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-10 through 2026-12-10 UTC and associated with the mapped CPE family; checked 2026-12-10T13:05:20Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific malware or security research story concerning this Store WinDbg package was verified in the six-month window. General use of debuggers in reverse engineering is not a product finding.

## Sources

- [Microsoft WinDbg installation and scope](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/) (First party)
- [Microsoft command-line startup options](https://learn.microsoft.com/en-us/windows-hardware/drivers/debuggercmds/windbg-command-line-preview) (First party; launcher)
- [Microsoft Store WinDbg item](https://www.microsoft.com/en-us/p/windbg/9pgjgd53tn86) (First party; ranked identity)
- [Microsoft Q&A Store package path](https://learn.microsoft.com/en-us/answers/questions/3878283/where-is-windbg-exe) (Third party; observed executable and path)
