---
title: Windows Notepad
slug: windows-notepad
category: productivity
summary: Microsoft Windows text editor with tabs and optional Markdown formatting in recent Store releases.
vendor: Microsoft Corporation
website: https://learn.microsoft.com/en-us/windows-insider/release-notes/apps/notepad
chart_aliases:
- source_type: windows
  source_id: 9MSMLRH6LZF3
  name: Windows Notepad
  identity_source: https://www.microsoft.com/cs-cz/p/windows-notepad/9msmlrh6lzf3
  corroboration_source: https://github.com/x64dbg/x64dbg/issues/3932
  scope_note: Two observed Store-version paths show Notepad.exe in Microsoft.WindowsNotepad_; the generic
    filename requires the package prefix. System32 launcher and other editors are excluded.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:37:14Z'
supported_os:
- name: Windows
  scope: Microsoft Store Windows Notepad product 9MSMLRH6LZF3; feature set depends on installed build.
  source: https://learn.microsoft.com/en-us/windows-insider/release-notes/apps/notepad
  source_party: first-party
indicators:
  binaries:
  - value: Notepad.exe
    role: Packaged Windows Notepad editor process; only attribute with Microsoft.WindowsNotepad package
      path
    source: https://github.com/x64dbg/x64dbg/issues/3932
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.WindowsNotepad_
    role: Version-independent Store package prefix; executable under Notepad subfolder
    source: https://github.com/x64dbg/x64dbg/issues/3932
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
---

# Windows Notepad

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Windows%20Notepad). No exact NVD CPE was established for Windows Notepad and the reviewed package/edition; adjacent products and components are excluded.

## Application brief

Windows Notepad is Microsoft's local plain-text editor. Current Store builds add tabs, Markdown display/formatting, and session features according to [Microsoft's release notes](https://learn.microsoft.com/en-us/windows-insider/release-notes/apps/notepad). This card is for Store product **9MSMLRH6LZF3**, not any arbitrary editor named `notepad.exe`.

## Endpoint footprint

A [2026 x64dbg issue](https://github.com/x64dbg/x64dbg/issues/3932) shows `C:\Program Files\WindowsApps\Microsoft.WindowsNotepad_11.2606.15.0_x64__8wekyb3d8bbwe\Notepad\Notepad.exe`; [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5616226/notepad-fails-to-launch-from-win-r-notepad-due-to) independently shows another version under the same family. `C:\Windows\System32\notepad.exe` may be a launcher or older OS component and is not equivalent to the packaged image. Hunt on path prefix plus `Notepad.exe`, then verify the Appx identity.

## Operating system support

**Windows**: Microsoft Store Windows Notepad product 9MSMLRH6LZF3; feature set depends on installed build.

## Network telemetry

Plain-text editing can be local. Optional online and AI-related features may introduce service calls depending on build and account, but a stable client-specific destination was not verified. Inspect actual process-attributed traffic and feature configuration; a Microsoft domain alone does not establish Notepad use.

## Signing certificates

Microsoft is the Store publisher, but the reviewed sources do not show a current leaf Authenticode certificate for the packaged `Notepad.exe`. A signature for the legacy System32 launcher cannot be applied to the Store image. Validate both the package and the exact process file independently.

## Company and iconography

[Microsoft's company facts](https://news.microsoft.com/facts-about-microsoft/) date its founding to **1975** in the **United States**. The official Notepad release notes and Store listing are the references for the current tabbed editor and application icon; appearance can change independently of the executable name.

## Analyst notes

Version and channel matter: Insider features may not match stable releases. `Notepad.exe` is a common executable name, so keep the package path guard and confirm hash, signer, parent process, opened file extension, and update history.

## TPRM intake considerations

**Potential risk.** Users may open sensitive text, credentials, logs, scripts, or untrusted Markdown. Markdown rendering and any connected AI feature broaden parser and data-flow review. **Intake evidence.** Check Store update cadence, feature policy, local session recovery, file association controls, AI/account settings, telemetry, patch version, and handling of untrusted text files. Microsoft 365 terms are not automatically the same as this local app's usage terms.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:36:56Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No report published in the reviewed six-month window was verified as specific to this product and package. Broader vendor, platform, or unrelated same-name coverage is excluded.

## Sources

- [Microsoft Notepad release notes](https://learn.microsoft.com/en-us/windows-insider/release-notes/apps/notepad) (First Party)
- [Packaged Notepad process path](https://github.com/x64dbg/x64dbg/issues/3932) (Third Party)
- [Microsoft Q&A packaged path](https://learn.microsoft.com/en-us/answers/questions/5616226/notepad-fails-to-launch-from-win-r-notepad-due-to) (Third Party)
- [Windows Notepad chart identity](https://www.microsoft.com/cs-cz/p/windows-notepad/9msmlrh6lzf3) (Third party; exact Store/App Store product ID)
