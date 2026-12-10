---
title: ShowKeyPlus
slug: showkeyplus
category: utilities
summary: Windows licensing utility that reads installed, firmware, and backup product-key information and checks Windows editions.
vendor: Superfly Inc.
website: https://github.com/Superfly-Inc/ShowKeyPlus
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Superfly Inc.'s Microsoft Store ShowKeyPlus, product ID 9PKVZCPRX9NV; portable GitHub releases are a separate channel with different paths.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9PKVZCPRX9NV?market=US&languages=en-US
  source_party: third-party
indicators:
  binaries:
  - value: ShowKeyPlus.exe
    role: Main executable observed inside the ShowKeyPlus WindowsApps package
    source: https://www.tenforums.com/software-apps/2577-showkeyplus-110.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\617231644CE58.ShowKeyPlus_
    role: Version-independent Store package prefix corroborated by older crash data and newer installed-app inventory
    source: https://www.bleepingcomputer.com/forums/t/812918/win-10-browser-hijackermalware/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# ShowKeyPlus

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ShowKeyPlus). NVD ShowKeyPlus CPE and CVE keyword searches returned zero matches on 2026-12-10. No product-specific six-month CVE count can be established from these keyword results alone.

## Application brief

[ShowKeyPlus](https://github.com/Superfly-Inc/ShowKeyPlus) is a Windows licensing and product-key inspection tool. Its [exact Microsoft Store listing](https://displaycatalog.mp.microsoft.com/v7.0/products/9PKVZCPRX9NV?market=US&languages=en-US) describes installed and original Windows keys, firmware OEM keys, edition checks, and recovery of key information from a backup Windows installation. The developer's [release notes](https://github.com/Superfly-Inc/ShowKeyPlus/releases) describe a separate portable/WinPE line and the Store-oriented WPF/UWP interface. Reading a key is not Windows activation, licensing compliance, or evidence that a key was exported.

## Operating system support

- **Windows:** The chart targets the Superfly Inc. Store product **9PKVZCPRX9NV**. The developer's [release history](https://github.com/Superfly-Inc/ShowKeyPlus/releases) distinguishes feature support across Windows 7 through Windows 11 and between portable and Store builds. The Store package observation below is from Windows 10; a product key from another OS installation does not mean that ShowKeyPlus ran there.

## Endpoint footprint

A [Windows crash record](https://www.tenforums.com/software-apps/2577-showkeyplus-110.html) reports `C:\Program Files\WindowsApps\617231644CE58.ShowKeyPlus_1.1.11.0_neutral__arc7y9yj6c41t\ShowKeyPlusWPF\ShowKeyPlus.exe`. A newer [installed-app inventory](https://www.bleepingcomputer.com/forums/t/812918/win-10-browser-hijackermalware/) records version 1.1.18.0 under the same `617231644CE58.ShowKeyPlus_` family and names Superfly Inc. The generated query pairs `ShowKeyPlus.exe` with that version-independent Store prefix. The path for a standalone GitHub release, WinPE copy, or user-extracted archive is variable and is not covered by the Store-specific chart detection.

## Network telemetry

The developer's [privacy policy in the repository](https://github.com/Superfly-Inc/ShowKeyPlus/blob/master/PrivacyPolicy.html) says the app reads registry and firmware licensing data locally and does not send retrieved information outside the running application. The [release notes](https://github.com/Superfly-Inc/ShowKeyPlus/releases) mention an optional remaining-MAK-count check that requires internet access in a portable release; that feature does not establish a fixed hostname or routine network pattern for the Store build. No app-exclusive runtime destination was verified, so a domain detection is not generated.

## Signing certificates

The Store lists **Superfly Inc.** as the publisher, and the matching package inventory names that publisher. No current `ShowKeyPlus.exe` Authenticode leaf subject, serial, fingerprint, or chain was verified. A GitHub release or commit signature is not the Windows executable's Authenticode certificate. Validate the installed Store package and leaf signature before using signer information as a detection condition.

## Company and iconography

The [Store catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9PKVZCPRX9NV?market=US&languages=en-US) links to the [Superfly-Inc GitHub project](https://github.com/Superfly-Inc/ShowKeyPlus) and records an original Store release in **2018**. The GitHub profile identifies its maintainer as **Craig - Superfly**; the repository license carries a 2019 Craig/Superfly copyright. A legally verified founding year and country for a company called Superfly Inc. were not established from product-scoped evidence, so the Store release year must not be presented as a company founding year. The Store icon and release screenshots show the application's Windows key branding, but visual similarity does not validate an executable.

## Analyst notes

The main product handles sensitive activation keys and can read another installation's backup registry. Treat its presence as an inventory lead and review key export behavior separately. A [May 2026 issue](https://github.com/Superfly-Inc/ShowKeyPlus/issues/60) alleges a lookalike project website; the report predates this card's six-month intelligence window and has not been independently substantiated as malware. Use the Store publisher link or developer's repository when confirming distribution identity rather than trusting a same-name domain.

## TPRM intake considerations

**Potential risk.** The utility can expose Windows and OEM product keys, backup installation data, and license inventory to an interactive user. Saved output can create a secret-handling and retention problem even if the app itself performs local processing. Unofficial redistributions can confuse source and signer validation.

**Questions and evidence to request.** Confirm approved licensing use, operator privileges, whether keys may be copied or saved, output storage and retention, Store versus portable distribution, exact installed package and signer, update owner, network-dependent checks, privacy statement, support contact, and removal procedure. Limit access to licensing staff where keys are treated as sensitive assets.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:33:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No independently verified security or malware research article for the exact Superfly Inc. Store product was found in the six-month window. The older [lookalike website issue](https://github.com/Superfly-Inc/ShowKeyPlus/issues/60) is documented in analyst notes with its May 2026 date and is not represented as a confirmed malicious campaign or a recent finding.

## Sources

- [Exact Microsoft Store product and repository link](https://displaycatalog.mp.microsoft.com/v7.0/products/9PKVZCPRX9NV?market=US&languages=en-US) (Third party)
- [Developer repository and product purpose](https://github.com/Superfly-Inc/ShowKeyPlus) (First party)
- [Developer release history and distribution variants](https://github.com/Superfly-Inc/ShowKeyPlus/releases) (First party)
- [Store executable path crash observation](https://www.tenforums.com/software-apps/2577-showkeyplus-110.html) (Third party)
- [Newer Store package inventory](https://www.bleepingcomputer.com/forums/t/812918/win-10-browser-hijackermalware/) (Third party)
- [Developer repository privacy policy](https://github.com/Superfly-Inc/ShowKeyPlus/blob/master/PrivacyPolicy.html) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ShowKeyPlus) (Third party)
