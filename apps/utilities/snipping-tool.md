---
title: Snipping Tool
slug: snipping-tool
category: utilities
summary: Microsoft screen-capture and recording application distributed as the Windows ScreenSketch package.
vendor: Microsoft
website: https://support.microsoft.com/en-gb/windows/apps/use-snipping-tool-to-capture-screenshots
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Windows 11 Microsoft.ScreenSketch Store package; the older System32 Snipping Tool is a separate deployment.
  source: https://learn.microsoft.com/en-us/windows/apps/develop/launch/launch-snipping-tool
  source_party: first-party
indicators:
  binaries:
  - value: SnippingTool.exe
    role: Windows 11 ScreenSketch package editor and recorder process
    source: https://learn.microsoft.com/en-gb/answers/questions/2202377/recent-issues-for-many-of-our-users-using-snipping
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.ScreenSketch_
    role: Version-independent package prefix corroborating the SnippingTool.exe process
    source: https://learn.microsoft.com/en-gb/answers/questions/2202377/recent-issues-for-many-of-our-users-using-snipping
    source_party: third-party
  domains: []
  certificates: []
recent_research:
- title: Vinci RAT Lives in the Microsoft Store
  url: https://www.esentire.com/blog/vinci-rat-lives-in-the-microsoft-store
  published_utc: '2026-11-23'
  scope_note: Attackers used a fake Snipping Tool download page to install a different malicious Store app, Setup Assistant; this is impersonation, not compromise of Microsoft's Snipping Tool.
windows_process_path_guard: true
---

# Snipping Tool

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:microsoft:snipping_tool:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft%20Snipping%20Tool). NVD has Microsoft Snipping Tool 11.x application CPEs; match them to the modern Store package by version rather than the legacy System32 tool.

## Application brief

[Microsoft's Snipping Tool](https://support.microsoft.com/en-gb/windows/apps/use-snipping-tool-to-capture-screenshots) captures still images and screen recordings, permits editing and sharing, and can extract text from captures. The ranked [Store item 9MZ95KL8MR0L](https://www.microsoft.com/en-us/p/snipping-tool/9mz95kl8mr0l) is the current Windows application. Microsoft's [URI integration documentation](https://learn.microsoft.com/en-us/windows/apps/develop/launch/launch-snipping-tool) identifies its package family as `Microsoft.ScreenSketch_8wekyb3d8bbwe`, and describes capture and recording modes. A screenshot or recording can contain confidential material even though the app is a local Windows utility.

## Operating system support

This card covers the **Windows** ScreenSketch package. The historic `C:\Windows\System32\SnippingTool.exe` belongs to a different Windows deployment and is not evidence for this Store item. No macOS or Linux client is claimed.

## Endpoint footprint

A [Microsoft Q&A user event log](https://learn.microsoft.com/en-gb/answers/questions/2202377/recent-issues-for-many-of-our-users-using-snipping) records `SnippingTool.exe` under `C:\Program Files\WindowsApps\Microsoft.ScreenSketch_11.2501.7.0_x64__8wekyb3d8bbwe\SnippingTool\` with a matching package full name. Use the version-independent package prefix with the process name. `ScreenClippingHost.exe` may appear for the Windows capture overlay, but is shared Windows functionality and is not a standalone presence rule for the Snipping Tool package.

## Network telemetry

No destination unique to the ScreenSketch package was verified. The app can save captures locally; Store updates, feedback, and a user's sharing action may cause unrelated Microsoft or destination-specific traffic. Do not equate generic Microsoft network events with capture activity.

## Signing certificates

The Store lists Microsoft as publisher, but the cited package event log does not establish a current executable leaf certificate, serial, or fingerprint. Verify `SnippingTool.exe` signing and its package family on the investigated endpoint.

## Company and iconography

[Microsoft](https://news.microsoft.com/facts-about-microsoft/) was founded in **1975** in the **United States**. The [Store listing](https://www.microsoft.com/en-us/p/snipping-tool/9mz95kl8mr0l) displays the current scissors-style product icon; visual branding is not a binary identity.

## Analyst notes

This is routine Windows activity. A hit indicates a package process launch, not that a sensitive image was saved or sent. Correlate with package identity, process path, screen-recording policy, file creation, and any user-initiated sharing. [eSentire's November 2026 investigation](https://www.esentire.com/blog/vinci-rat-lives-in-the-microsoft-store) describes an impostor download that installed a different Store app; its `Snipping-Tool.exe` lure must not be conflated with the genuine `SnippingTool.exe` in `Microsoft.ScreenSketch`.

## TPRM intake considerations

**Potential risk.** Screenshots, recordings, OCR output, and clipboard copies can contain customer records, credentials, or internal screens. The main exposure is user handling of captured content and local retention, rather than a separate Microsoft Snipping Tool cloud tenant.

**Questions and evidence to request.** Confirm approved capture and recording policy, automatic save location, clipboard retention, DLP coverage, screen-sharing restrictions, Store update channel, package signer validation, and incident handling for captured sensitive data.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-10 through 2026-12-10 UTC and associated with the mapped CPE family; checked 2026-12-10T13:05:20Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

- [Vinci RAT Lives in the Microsoft Store](https://www.esentire.com/blog/vinci-rat-lives-in-the-microsoft-store) — 2026-11-23. A fake Snipping Tool download page delivered a different malicious Store app; no compromise of genuine Snipping Tool is alleged.

## Sources

- [Microsoft Snipping Tool usage](https://support.microsoft.com/en-gb/windows/apps/use-snipping-tool-to-capture-screenshots) (First party; capabilities)
- [Microsoft package family and URI integration](https://learn.microsoft.com/en-us/windows/apps/develop/launch/launch-snipping-tool) (First party; Windows package scope)
- [Microsoft Store item](https://www.microsoft.com/en-us/p/snipping-tool/9mz95kl8mr0l) (First party; exact ranked identity and icon)
- [Microsoft Q&A package event log](https://learn.microsoft.com/en-gb/answers/questions/2202377/recent-issues-for-many-of-our-users-using-snipping) (Third party; user-observed process and path)
- [eSentire Vinci RAT research](https://www.esentire.com/blog/vinci-rat-lives-in-the-microsoft-store) (Third party; impersonation finding)
