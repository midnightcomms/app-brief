---
title: Widget Launcher
slug: widget-launcher
category: personalization
summary: Windows desktop widget host with clocks, weather, RSS, calendars, calculators, skins, and optional Store add-ons.
vendor: Chan Software Solutions
website: https://www.microsoft.com/en-us/p/widget-launcher/9wzdncrdqfbt
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Chan Software Solutions' Microsoft Store Widget Launcher, exact product ID 9WZDNCRDQFBT; separate from Windows 11's built-in Widgets component.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRDQFBT?market=US&languages=en-US
  source_party: third-party
indicators:
  binaries:
  - value: WindowsWidgets.WinUI.exe
    role: Widget Launcher app executable in a versioned WindowsApps package crash record
    source: https://linustechtips.com/topic/1630355-widget-launcher-startup-error-windows-10-pro-22h2-64-bit/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\48405AmbientSoftware.WidgetsFree_
    role: Stable Windows Store package prefix observed with Widget Launcher 5.0.8.0
    source: https://linustechtips.com/topic/1630355-widget-launcher-startup-error-windows-10-pro-22h2-64-bit/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Widget Launcher

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Widget%20Launcher). Exact CPE search returned no Chan Software Solutions Widget Launcher candidates on 2026-12-10. CVE-2022-44561 is a same-name keyword hit affecting Huawei EMUI and HarmonyOS, not this Windows application.

## Application brief

[Widget Launcher](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRDQFBT?market=US&languages=en-US) adds persistent desktop gadgets for time, weather, RSS feeds, calendars, calculators, and other information. The Store catalog describes skins and optional add-ons available through the Store. Chan Software Solutions' [developer site](https://sites.google.com/view/chansoftwaresolutions/home) independently discusses the same add-on ecosystem. The app's presence does not prove that any specific widget is displayed, allowed to refresh, or connected to an external data provider.

## Operating system support

- **Windows:** The exact Store product is **9WZDNCRDQFBT**, under the **Chan Software Solutions** publisher name. The Store description emphasizes Windows 11; a [Windows 10 crash report](https://linustechtips.com/topic/1630355-widget-launcher-startup-error-windows-10-pro-22h2-64-bit/) demonstrates a Windows 10 installation of a 2026 version. This independent app must not be confused with Microsoft Windows 11's built-in Widgets process or shell components.

## Endpoint footprint

A [user's 2026 crash record](https://linustechtips.com/topic/1630355/widget-launcher-startup-error-windows-10-pro-22h2-64-bit/) links exact Store ID **9WZDNCRDQFBT** and records `C:\Program Files\WindowsApps\48405AmbientSoftware.WidgetsFree_5.0.8.0_x64__agy8jafheqhng\WindowsWidgets.WinUI.exe`. An independent [AnandTech copy of the same report](https://forums.anandtech.com/threads/widget-launcher-startup-error-windows-10-pro-22h2-64-bit.2633543/) confirms the text but is not a second independent endpoint. A [startup inventory](https://www.glarysoft.com/startups/widgetlauncher/windowswidgetswinuiexe/626185) separately associates `WindowsWidgets.WinUI.exe` with Widget Launcher. The generated presence query requires the executable under the version-independent `48405AmbientSoftware.WidgetsFree_` package prefix, limiting confusion with other Windows widget hosts.

## Network telemetry

Weather, RSS, skins, and optional add-ons may require network access to user-selected feeds, data providers, or Store infrastructure. No fixed runtime hostname exclusive to this app was verified. A connection to a weather provider, Microsoft Store, or generic RSS feed is not sufficient for a Widget Launcher finding unless the initiating process and package path match.

## Signing certificates

The Store catalog lists **Chan Software Solutions** as publisher and **Allen Chan** as developer. No product-specific Authenticode leaf certificate subject, serial, fingerprint, or trusted-signature observation was independently verified for `WindowsWidgets.WinUI.exe`. The `48405AmbientSoftware.WidgetsFree_` family is a package identity, not a certificate subject. Obtain signer evidence from a known-good installed package before adding a signer detection.

## Company and iconography

The [Store catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRDQFBT?market=US&languages=en-US) records the publisher and developer, with a 2013 original release date for the Store product. A [California business-register mirror](https://www.bizprofile.net/ca/san-diego/chan-software-solutions-inc) lists **Chan Software Solutions, Inc.** as incorporated in **California, United States, in 2021**, with Allen K Chan as an officer. The legal-entity relationship to the Store display name is plausible but not independently proved; 2021 is the incorporation date of that entity, not the app's first release. The Store's current widget-themed tile and the developer site provide visual references, not machine-verifiable presence indicators.

## Analyst notes

Use the Store package prefix and `WindowsWidgets.WinUI.exe` together. The executable name is generic enough to require the path guard. Startup configuration may leave the app installed when no process is running, and extensions can change the network and local footprint. Do not attribute Windows 11 built-in widget events to this third-party package based on the word “widgets” alone.

## TPRM intake considerations

**Potential risk.** User-selected widgets can retrieve information from external feed operators and display calendar or other potentially sensitive data on the desktop. Optional add-ons extend the code and data boundary beyond the core publisher. A startup-enabled widget host can remain active throughout the session even if its main window is closed.

**Questions and evidence to request.** Confirm the business owner and allowed widgets, external feed and add-on inventory, data shown on locked or shared screens, extension review and update controls, Store licensing, network destinations, privacy terms, signer verification, security contact, and removal procedure. Test whether selected widgets continue refreshing under corporate proxy and endpoint controls.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:33:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month article was verified as covering exploitation, malware abuse, or a security flaw in this exact Chan Software Solutions app. Articles about Windows 11's built-in Widgets and unrelated widget launchers are outside this product scope.

## Sources

- [Exact Microsoft Store product and publisher](https://displaycatalog.mp.microsoft.com/v7.0/products/9WZDNCRDQFBT?market=US&languages=en-US) (Third party)
- [Chan Software Solutions add-on site](https://sites.google.com/view/chansoftwaresolutions/home) (First party)
- [Exact Store ID and executable crash path](https://linustechtips.com/topic/1630355/widget-launcher-startup-error-windows-10-pro-22h2-64-bit/) (Third party)
- [Independent startup executable inventory](https://www.glarysoft.com/startups/widgetlauncher/windowswidgetswinuiexe/626185) (Third party)
- [California company registry mirror](https://www.bizprofile.net/ca/san-diego/chan-software-solutions-inc) (Third party; entity linkage caveat)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Widget%20Launcher) (Third party)
- [NVD unrelated CVE identity](https://nvd.nist.gov/vuln/detail/CVE-2022-44561) (Third party)
