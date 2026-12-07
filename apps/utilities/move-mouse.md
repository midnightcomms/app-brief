---
title: Move Mouse
slug: move-mouse
category: utilities
summary: Windows utility that simulates pointer activity and can run scheduled or scripted actions.
vendor: ellabi
website: https://github.com/sw3103/movemouse
updated: '2026-12-07'
updated_utc: '2026-12-07T03:38:04Z'
supported_os:
- name: Windows
  scope: Native Microsoft Store package 9NQ4QL59XLBF; other distributions or platforms require separate evidence.
  source: https://github.com/sw3103/movemouse/wiki/installation
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: Move Mouse.exe
    role: Product-specific Store executable; require matching package path
    source: https://processchecker.com/file/Move%20Mouse.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\1258EllAbi.MoveMouse_
    role: Versioned Microsoft Store package root; validate full family suffix
    source: https://processchecker.com/file/Move%20Mouse.exe.html
    source_party: third-party
  - value: C:\Users\
    role: Per-user Store package state exists below LocalAppData; broad context only, never detect on this prefix
    source: https://github.com/sw3103/movemouse/wiki/File-Locations
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# Move Mouse

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Move+Mouse). NVD keyword CPE lookup returned no exact Move Mouse product CPE; similar names are not package identity evidence.

## Application brief

Move Mouse simulates mouse movement or clicks on a schedule. The Store description and project wiki also describe blackouts, windows, and scripted actions, including PowerShell. These features can keep a session active or automate a test workflow. This card covers Microsoft Store ID 9NQ4QL59XLBF and 1258EllAbi.MoveMouse, not similarly named phone jigglers or unrelated downloads. [Store listing](https://www.microsoft.com/en-mt/p/move-mouse/9nq4ql59xlbf) (third-party distribution metadata); [publisher catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9NQ4QL59XLBF?market=MT&languages=en-US) (third-party package metadata).

## Endpoint footprint

A third-party process inventory reports Move Mouse.exe under C:\Program Files\WindowsApps\1258EllAbi.MoveMouse_4.11.1.0_x64__hjfwaxvfbwh7t\Source\. The developer wiki independently names the exact Store ID and package-family per-user state path. The GitHub portable ZIP is a separate distribution. [Endpoint source](https://processchecker.com/file/Move%20Mouse.exe.html) (third-party observation). Hunt for `Move Mouse.exe` only when the process path begins `C:\Program Files\WindowsApps\1258EllAbi.MoveMouse_` and then confirm the complete family suffix `hjfwaxvfbwh7t`. The file name on its own is insufficient attribution.

## Operating system support

The reviewed product identity is the Windows Store listing [9NQ4QL59XLBF](https://www.microsoft.com/en-mt/p/move-mouse/9nq4ql59xlbf). This card does not claim macOS or Linux native binaries. Web or mobile use, where offered by the publisher, is a different presence question.

## Network telemetry

No fixed application service hostname or mandatory network requirement was verified. A historical Trend Micro analysis of a separate sample mentions project update URLs, but that does not establish Store-build traffic. The project GitHub URL is context only; do not turn it into an installation detector.

## Signing certificates

The Microsoft catalog records a package publisher and a PublisherCertificateName identity, but the reviewed endpoint evidence does not establish a human-readable signer for this executable or a certificate fingerprint. Verify the installed AppX and PE signatures before trusting a signer rule.

## Company and iconography

The Store publisher display name is ellabi; the project repository is maintained by Steve Williams. The Microsoft catalog places this listing's original release on 15 June 2017. A legal organization founding date or country was not verified. The Store listing and GitHub repository contain product icon and ownership context.

## Analyst notes

Match Move Mouse.exe with the exact 1258EllAbi.MoveMouse_ package path. A generic executable name or cursor movement alone is weak evidence. Review configuration, autorun, scheduled tasks, and script actions before deciding whether behavior is approved.

## TPRM intake considerations

**Potential risk.** The tool can bypass idle or lock expectations and can invoke scripts. On managed devices it may conflict with session timeout, attendance, or physical security policy. A 2023 Trend Micro PUA analysis covers a sample named Move Mouse, but is not evidence that this Store package is malware.

**Questions and evidence to request.** Ask for the business workflow, owner, script permissions, approved schedules, session lock policy, test and production separation, update source, code-signing validation, logging, and response process if unauthorized automation is found.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:38:04Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month threat-intelligence or security article was verified as specifically assessing this exact Store package. Similar product names, generic platform advisories, and diagnostic posts are not assigned as product incidents without scope confirmation.

## Sources

- [Store identity and description](https://www.microsoft.com/en-mt/p/move-mouse/9nq4ql59xlbf) (Third party)
- [Store package metadata](https://displaycatalog.mp.microsoft.com/v7.0/products/9NQ4QL59XLBF?market=MT&languages=en-US) (Third party)
- [Developer installation instructions](https://github.com/sw3103/movemouse/wiki/installation) (First party)
- [Developer Store state paths](https://github.com/sw3103/movemouse/wiki/File-Locations) (First party)
- [Store package executable observation](https://processchecker.com/file/Move%20Mouse.exe.html) (Third party)
- [Historical PUA sample analysis](https://www.trendmicro.com/vinfo/us/threat-encyclopedia/malware/pua.msil.movemouse.a) (Third party)
- [NVD CPE lookup](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Move+Mouse) (Third party)
