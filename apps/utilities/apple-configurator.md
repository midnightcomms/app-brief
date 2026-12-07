---
title: Apple Configurator
slug: apple-configurator
category: utilities
summary: Apple Mac utility for configuring and supervising Apple devices and preparing automated enrollment.
vendor: Apple
website: https://support.apple.com/apple-configurator
chart_aliases:
- source_type: macos
  source_id: '1037126344'
  name: Apple Configurator
  identity_source: https://apps.apple.com/us/app/apple-configurator/id1037126344
  corroboration_source: https://eclecticlight.co/2021/05/05/inside-the-app-store-how-it-delivers-your-apps/
  scope_note: Apple app is exact Store ID 1037126344; historical App Store installation log binds com.apple.configurator.ui
    and /Applications/Apple Configurator 2.app; cfgutil executable in that bundle is separately documented.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:43:20Z'
supported_os:
- name: macOS
  scope: Mac App Store item 1037126344, current listing macOS 15.7 or later; observed Configurator 2 bundle and
    cfgutil are historical.
  source: https://apps.apple.com/us/app/apple-configurator/id1037126344
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
recent_research: []
platform_indicators:
  macOS:
    processes:
    - value: cfgutil
      role: Bundled Apple Configurator 2 command-line tool; appears when invoked, not for every GUI launch
      source: https://www.hcsonline.com/support/resources/blog/apple-configurator-2-has-a-great-built-in-command-line-tool-cfgutil
      source_party: third-party
    paths:
    - value: /Applications/Apple Configurator 2.app/Contents/MacOS/cfgutil
      role: Documented historical bundled CLI path; exact App Store item uses same Configurator 2 app bundle in
        installation log
      source: https://www.hcsonline.com/support/resources/blog/apple-configurator-2-has-a-great-built-in-command-line-tool-cfgutil
      source_party: third-party
---

# Apple Configurator

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Apple%20Configurator%20macOS). No exact NVD CPE was verified for Mac App Store item 1037126344; Apple mobile-device or macOS OS CVEs are separate.

## Application brief

[Apple Configurator](https://support.apple.com/apple-configurator) prepares and supervises Apple devices, applies configuration profiles, manages blueprints, and supports enrollment workflows. The ranked [Mac App Store item 1037126344](https://apps.apple.com/us/app/apple-configurator/id1037126344) was historically named **Apple Configurator 2**; Apple now lists it as Apple Configurator. The bundled `cfgutil` command-line tool can operate on connected devices and should be assessed as part of the same product.

## Operating system support

The current [Mac App Store listing](https://apps.apple.com/us/app/apple-configurator/id1037126344) requires **macOS 15.7 or later**. Older Configurator 2 versions ran on older macOS releases; the path observation below is historical and should not override the current compatibility requirement.

## Endpoint footprint

A [2021 App Store installation analysis](https://eclecticlight.co/2021/05/05/inside-the-app-store-how-it-delivers-your-apps/) records app item `1037126344`, bundle `com.apple.configurator.ui`, and `/Applications/Apple Configurator 2.app` in the same transaction. An [administrator guide](https://www.hcsonline.com/support/resources/blog/apple-configurator-2-has-a-great-built-in-command-line-tool-cfgutil) gives the bundled executable `/Applications/Apple Configurator 2.app/Contents/MacOS/cfgutil`. This is a tool-in-bundle presence lead, not a claim that `cfgutil` always runs with the GUI. Confirm the current app receipt, bundle path after the product rename, CLI binary, and signature.

## Network telemetry

Device restore and enrollment can retrieve Apple firmware, contact Apple services, or work with MDM and Apple Business Manager. No stable hostname uniquely attributable to the local Configurator GUI or `cfgutil` was verified; Apple update/activation traffic can originate in system services. Correlate with app/device workflow and managed enrollment records.

## Signing certificates

Apple Inc. is the Store seller. Neither the historical installation log nor CLI guide provides a current code-signing leaf certificate fingerprint for the bundled executable. Verify the current receipt and `codesign` output on an installed Mac.

## Company and iconography

The [Library of Congress](https://guides.loc.gov/this-month-in-business-history/april/apple-computer-founded) dates Apple’s founding to **1976** in the **United States** (Third party). The [App Store listing](https://apps.apple.com/us/app/apple-configurator/id1037126344) identifies Apple Inc. as seller and shows the current device-configuration icon. The icon may change with versions and does not establish a code signature.

## Analyst notes

Configurator can change device enrollment and supervision state, so execution by unexpected users merits review. The `cfgutil` executable is a valuable lead for automation but misses GUI-only use. The old `Apple Configurator 2.app` path may have changed with the rebrand; capture a current receipt before promoting a current-path claim.

## TPRM intake considerations

**Potential risk.** Device preparation can apply profiles, certificates, Wi-Fi settings, enrollment identity, and app installations to managed iPhones, iPads, and Macs. Supervisory privileges and organizational credentials create high-impact administration capability.

**Questions and evidence to request.** Confirm authorized operators, Apple Business Manager/MDM roles, supervision certificates and private-key custody, USB device handling, profile approval, enrollment audit logs, firmware download sources, data retention, offboarding, lost device response, and current app signature verification.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story in the six-month window was verified for this Mac App Store item. Research on Apple device firmware or MDM platforms is separate unless it explicitly names Configurator.

## Sources

- [Apple Configurator support](https://support.apple.com/apple-configurator) (First party)
- [Apple Configurator Mac App Store item](https://apps.apple.com/us/app/apple-configurator/id1037126344) (Third party; Apple platform metadata)
- [App Store installation log binding ID and bundle](https://eclecticlight.co/2021/05/05/inside-the-app-store-how-it-delivers-your-apps/) (Third party)
- [Bundled cfgutil executable path](https://www.hcsonline.com/support/resources/blog/apple-configurator-2-has-a-great-built-in-command-line-tool-cfgutil) (Third party)
- [Apple founding history](https://guides.loc.gov/this-month-in-business-history/april/apple-computer-founded) (Third party)
