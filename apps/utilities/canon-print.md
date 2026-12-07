---
title: Canon PRINT
slug: canon-print
category: utilities
summary: Canon desktop printer companion for print and scan jobs, device status, setup, and printer management.
vendor: Canon
website: https://ij.manual.canon/ij/webmanual/WebPortal/PTA/pta_app_intro.html?app=cisc&lng=en&type=app-gd2
updated: '2026-12-07'
updated_utc: '2026-12-07T02:50:15Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Canon PRINT desktop app, formerly Canon Inkjet Smart Connect; Microsoft Store ID 9PMK584KQVC2.
  source: https://ij.manual.canon/ij/webmanual/Network123/1.0/EN/NW1/nw1_u01.html
  source_party: first-party
- name: macOS
  scope: Canon's separate Mac desktop app; process and bundle path were not verified for this review.
  source: https://ij.manual.canon/ij/webmanual/Network123/1.0/EN/NW1/nw1_u01.html
  source_party: first-party
indicators:
  binaries:
  - value: SmartConnect.exe
    role: Windows Canon PRINT process named by a third-party startup inventory; require package-path corroboration
    source: https://www.glarysoft.com/startups/driverboosterskipuac/driverboosterexe/621992
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\34791E63.CanonInkjetSmartConnect_
    role: Observed Store package prefix under former product name, which Canon identifies as Canon PRINT
    source: https://www.bleepingcomputer.com/forums/t/814017/possible-adware-or-hijacked-browser/
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Canon PRINT

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Canon%20PRINT). No exact CPE for the Canon PRINT / Canon Inkjet Smart Connect desktop app was verified. Canon printer firmware, drivers, and unrelated mobile clients are excluded from this application snapshot.

## Application brief

[Canon PRINT](https://ij.manual.canon/ij/webmanual/WebPortal/PTA/pta_app_intro.html?app=cisc&lng=en&type=app-gd2), formerly **Canon Inkjet Smart Connect**, provides print and scan actions and printer status. [Canon's desktop tool guide](https://ij.manual.canon/ij/webmanual/Network123/1.0/EN/NW1/nw1_u01.html) also describes access to printer Remote UI and network information. This brief concerns the Windows desktop Store product **9PMK584KQVC2** and the distinct Mac desktop edition. It does not merge the mobile Canon PRINT Inkjet/SELPHY client, printer firmware, or drivers.

## Endpoint footprint

A [Windows software inventory](https://www.bleepingcomputer.com/forums/t/814017/possible-adware-or-hijacked-browser/) (Third party, user-submitted log) records `Canon PRINT` at `C:\Program Files\WindowsApps\34791E63.CanonInkjetSmartConnect_1.11.1.0_x64__6e5tt8cgb93ep`. A [separate startup inventory](https://www.glarysoft.com/startups/driverboosterskipuac/driverboosterexe/621992) (Third party) names `SmartConnect.exe` for Canon PRINT, while [Canon's own manual](https://ij.manual.canon/ij/webmanual/WebPortal/PTA/pta_app_intro.html?app=cisc&lng=en&type=app-gd2) confirms the former Canon Inkjet Smart Connect name. These observations bridge product name, package, and process, but are not one same-host executable/path observation. Require the Store package prefix together with the process and verify the AppX identity and signer before declaring installation.

Canon documents a macOS desktop edition, but a product-specific Mac executable and bundle path were not verified. The Windows indicators must not be applied to Mac devices.

## Operating system support

[Canon's desktop documentation](https://ij.manual.canon/ij/webmanual/Network123/1.0/EN/NW1/nw1_u01.html) explicitly names **Windows and macOS**. Printer model, driver, and OS version support vary. A phone app listing is not evidence of this desktop package.

## Network telemetry

The app can discover and manage printers on a local network and open printer Remote UI. Destinations can be local printer IP addresses, and their names are fleet-specific. No unique Canon PRINT service hostname was verified for a safe domain selector. Correlate process-path activity with local printer connections, print/scan jobs, and the printer identity; unrelated Canon support or firmware traffic does not establish this app's presence.

## Signing certificates

The observed package inventory attributes the Store app to **Canon Inc.**, consistent with the publisher's branding, but no current leaf executable signing certificate, issuer, or fingerprint was verified for `SmartConnect.exe`. Confirm AppX package signature and executable certificate chain on an installed build. The third-party inventory's publisher text is not a cryptographic certificate observation.

## Company and iconography

[Canon's corporate profile](https://global.canon/en/corporate/profile/) identifies **Canon Inc.**, founded **1937** in **Japan**, with headquarters in Tokyo. The [Canon PRINT manual](https://ij.manual.canon/ij/webmanual/WebPortal/PTA/pta_app_intro.html?app=cisc&lng=en&type=app-gd2) and [Store listing](https://www.microsoft.com/en-us/p/canon-print/9pmk584kqvc2) show the current Canon PRINT name, red Canon wordmark, and app icon. Brand and publisher identity should be checked against the installed package rather than an unrelated Canon printer driver.

## Analyst notes

Confirm Store ID **9PMK584KQVC2**, package family `34791E63.CanonInkjetSmartConnect_6e5tt8cgb93ep`, observed process and path, app version, and signing chain. This name transition is product-specific: Canon PRINT Inkjet/SELPHY on mobile is a different client scope. A printer communication event alone cannot identify which Canon application initiated it.

## TPRM intake considerations

**Potential risk.** Print and scan workflows can process confidential documents and expose printer status, identifiers, and network information. Remote UI access can change device settings depending on printer authorization. Cloud-enabled workflows, if used, may transmit document content or account data outside the local network.

**Questions and evidence to request.** Document printer models, local versus cloud workflows, document retention and deletion, account roles, Remote UI authentication, network discovery protocols, device firmware and driver update ownership, data region, subcontractors, incident notification, and support access. Verify whether users can scan to third-party cloud destinations.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware report was verified as describing this exact Canon PRINT desktop package. Printer or driver advisories require separate product/version assessment and are not inherited here.

## Sources

- [Canon PRINT desktop overview and former name](https://ij.manual.canon/ij/webmanual/WebPortal/PTA/pta_app_intro.html?app=cisc&lng=en&type=app-gd2) (First party)
- [Canon desktop Windows and macOS functions](https://ij.manual.canon/ij/webmanual/Network123/1.0/EN/NW1/nw1_u01.html) (First party)
- [Microsoft Store Canon PRINT listing](https://www.microsoft.com/en-us/p/canon-print/9pmk584kqvc2) (Third party; Store metadata)
- [Observed Canon PRINT package-path inventory](https://www.bleepingcomputer.com/forums/t/814017/possible-adware-or-hijacked-browser/) (Third party)
- [Canon PRINT SmartConnect.exe startup record](https://www.glarysoft.com/startups/driverboosterskipuac/driverboosterexe/621992) (Third party)
- [Canon corporate profile](https://global.canon/en/corporate/profile/) (First party)
