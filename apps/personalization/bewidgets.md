---
title: BeWidgets
slug: bewidgets
category: personalization
summary: BeXCool's Windows desktop widget host for clocks, weather, photos, finance views, app shortcuts, and installable widget packages.
vendor: BeXCool
website: https://www.bexcool.com/our_projects
updated: '2026-12-10'
updated_utc: '2026-12-10T13:30:31Z'
supported_os:
- name: Windows
  scope: Microsoft Store item 9NQ07FG50H2Q; the observed WindowsApps package is 55290BeXCool.BeWidgets. Other widget hosts and similarly named executables are outside this scope.
  source: https://www.bexcool.com/our_projects
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: BeWidgets.exe
    role: Main image name attributed to the BeXCool product; require the observed Store package path
    source: https://www.processchecker.com/file.php?%2F1727=&page=11908
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\55290BeXCool.BeWidgets_
    role: Version-independent prefix of an installed BeXCool Store package; verify its complete family suffix and observed image
    source: https://www.bleepingcomputer.com/forums/t/773614/potentially-infected-computer/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# BeWidgets

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=BeXCool%20BeWidgets). No exact CPE was verified for BeXCool BeWidgets Microsoft Store item 9NQ07FG50H2Q.

## Application brief

[BeXCool identifies BeWidgets as its own product](https://www.bexcool.com/our_projects) and links [Store item 9NQ07FG50H2Q](https://www.microsoft.com/cs-cz/p/bewidgets/9nq07fg50h2q). It places configurable widgets directly on the Windows desktop. [Publisher documentation](https://docs.bexcool.com/bewidgets/widget) describes widget updates inside the application, while the [developer guide](https://docs.bexcool.com/bewidgets/developer/packaging) describes separately packaged custom widgets. This is distinct from the Windows 11 Widgets Board, Rainmeter skins, and the unrelated `bewidgets.com` domain.

## Operating system support

The ranked item is a **Windows desktop** Store app. [BeXCool's product page](https://www.bexcool.com/our_projects) describes Windows 11 styling and links the Microsoft Store listing. No macOS or Linux build was established for this exact product.

## Endpoint footprint

An [independent Windows package inventory](https://www.bleepingcomputer.com/forums/t/773614/potentially-infected-computer/) records `C:\Program Files\WindowsApps\55290BeXCool.BeWidgets_0.13.0.0_neutral__n3myysfhx5594` with publisher BeXCool and a startup task. A [third-party executable index](https://www.processchecker.com/file.php?%2F1727=&page=11908) attributes `BeWidgets.exe` to BeXCool. The generated searches require both the basename and Store package prefix; the basename alone is unsafe because unrelated files can copy it. The listed package observation is historical, so verify the current package family, executable path, hash, and signature on a reference endpoint before enforcement.

## Network telemetry

Weather and finance widgets may obtain remote data, and custom widgets may add their own integrations. [BeXCool's widget documentation](https://docs.bexcool.com/bewidgets/widget) describes in-app widget updates, but no stable hostname unique to BeWidgets installation was verified. Correlate any destination with the guarded process, widget inventory, and user configuration; network traffic alone does not establish this Store package.

## Signing certificates

The [Store package inventory](https://www.bleepingcomputer.com/forums/t/773614/potentially-infected-computer/) labels the installed package **BeXCool**. It does not show the executable's Authenticode signer subject, issuer, serial number, or leaf certificate. No signer-based selector is published; verify the package and executable signatures locally.

## Company and iconography

[BeXCool says it is a small Czech software studio](https://www.bexcool.com/about_us) and names Petr Pavlík as owner and developer. Its website's 2011 copyright start does **not** establish a company founding year, which remains **not established**. The [publisher's project page](https://www.bexcool.com/our_projects) shows the BeWidgets product image and identifies it as a desktop widget application; the icon is visual context, not endpoint identity.

## Analyst notes

Treat a guarded BeWidgets hit as evidence of an installed or running widget host, not evidence that a particular widget loaded, a user approved it, or any remote feed was contacted. The observed Store package is old, and current custom widget behavior should be reviewed from an installed build. A copied `BeWidgets.exe` outside the BeXCool package path must be investigated separately.

## TPRM intake considerations

**Potential risk.** Widgets can display user-selected photos, files, system details, weather, finance data, and shortcuts. Custom packages and in-app updates create a separate content supply chain that could expose endpoint data or change without an OS image update.

**Questions and evidence to request.** Identify permitted widget sources and package review controls, data sent by each installed widget, update and rollback policy, network destinations, local data retention, privacy and accessibility permissions, code signing for the Store package and custom widgets, and the escalation path for a compromised widget. Request an installed package inventory for the deployed version.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:30:31Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story published in the reviewed six-month window was verified. The existence of a desktop widget package is not itself a maliciousness finding.

## Sources

- [BeXCool project page linking Store item](https://www.bexcool.com/our_projects) (First party; product identity and icon)
- [BeXCool company profile](https://www.bexcool.com/about_us) (First party; country and team)
- [Publisher widget documentation](https://docs.bexcool.com/bewidgets/widget) (First party; widget update behavior)
- [Publisher custom-widget packaging documentation](https://docs.bexcool.com/bewidgets/developer/packaging) (First party; package supply chain)
- [Independent installed Store package inventory](https://www.bleepingcomputer.com/forums/t/773614/potentially-infected-computer/) (Third party; WindowsApps path)
- [BeWidgets executable inventory](https://www.processchecker.com/file.php?%2F1727=&page=11908) (Third party; process basename)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=BeXCool%20BeWidgets) (Third party; CPE review)
