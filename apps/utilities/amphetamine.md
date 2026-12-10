---
title: Amphetamine
slug: amphetamine
category: utilities
summary: Mac menu bar utility that holds power assertions to keep the computer or display awake.
vendor: William Gustafson
website: https://apps.apple.com/us/app/amphetamine/id937984704
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: macOS
  scope: William Gustafson's Mac App Store utility, app ID 937984704; helper scripts and unrelated same-name apps are separate.
  source: https://apps.apple.com/us/app/amphetamine/id937984704
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Amphetamine
      role: Main menu bar app process checked by the developer's optional helper script
      source: https://github.com/x74353/Amphetamine-Enhancer/blob/master/Xcode%20Project/Amphetamine%20Enhancer/Scripts/amphetamine-enhancer-cdmManager.sh
      source_party: first-party
    paths:
    - value: /Applications/Amphetamine.app
      role: Mac App Store application bundle checked by the developer's optional Enhancer
      source: https://github.com/x74353/Amphetamine-Enhancer/blob/master/Xcode%20Project/Amphetamine%20Enhancer/AppDelegate.m
      source_party: first-party
recent_research: []
---

# Amphetamine

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Amphetamine%20macOS). The NVD CPE API returned zero candidates for "Amphetamine macOS" on 2026-12-10. The NVD CVE keyword search also returned zero results. This is not proof that the client has no vulnerabilities or that similarly named apps share its scope.

## Application brief

Amphetamine is William Gustafson's macOS menu bar utility for keeping a Mac, its display, or both awake for a selected period or while chosen conditions hold. It offers triggers based on applications, peripherals, network state, power, CPU activity, and other local conditions. The [Mac App Store listing](https://apps.apple.com/us/app/amphetamine/id937984704) identifies the exact app ID **937984704**, the developer, macOS requirement, functions, current icon, and privacy disclosures. The optional Amphetamine Enhancer and Power Protect scripts are separate components; they should not be inferred from the app process alone.

## Operating system support

- **macOS:** The reviewed product is the Mac App Store app for macOS 10.13 or later. [App Store](https://apps.apple.com/us/app/amphetamine/id937984704) (Third party). An unrelated GitHub project with the same name advertises Windows support; it is outside this card.

## Endpoint footprint

The developer's [Enhancer source](https://github.com/x74353/Amphetamine-Enhancer/blob/master/Xcode%20Project/Amphetamine%20Enhancer/AppDelegate.m) checks for `/Applications/Amphetamine.app` and directs users to the Mac App Store when it is absent. Its [helper script](https://github.com/x74353/Amphetamine-Enhancer/blob/master/Xcode%20Project/Amphetamine%20Enhancer/Scripts/amphetamine-enhancer-cdmManager.sh) checks for a process named `Amphetamine`. These are product-specific identity leads for the main app, but a name or path alone is not proof of the installed App Store receipt or valid signature. The developer's [Power Protect instructions](https://github.com/x74353/Amphetamine-Power-Protect/blob/main/README.md) identify optional scripts under the user's `Library/Application Scripts/com.if.Amphetamine/` and an optional privileged sudoers entry; these are **not default app indicators** and are excluded from generated detections.

## Network telemetry

The core keep-awake function uses local power assertions. No fixed application-owned runtime destination was verified. A trigger may inspect network state, and optional components may have separate update or installation behavior. Do not treat traffic to Apple's Store services or an arbitrary destination as proof of Amphetamine activity.

## Signing certificates

No product-specific Mac App Store leaf certificate subject, Team ID, serial number, or fingerprint was verified. The App Store names **William Gustafson** as the developer, but that is a store identity, not a cryptographic signer observation. Verify the receipt and `codesign` details from a known-good installation before writing signer detections. Evidence about the separate Power Protect installer must not be assigned to the main app.

## Company and iconography

Amphetamine is maintained by an individual developer, **William Gustafson**, rather than a corporate publisher. His [public GitHub profile](https://github.com/x74353) locates him in Massachusetts, United States; that is a current developer-location signal, not proof of where the app was first developed. The [developer's account](https://github.com/x74353/SaveAmphetamine) says the app has been on the Mac App Store since **2014**. The App Store displays the current pill-themed app icon; identify the installed product by its app ID, bundle, receipt, and signature, not icon appearance alone.

## Analyst notes

The main `Amphetamine` process and `/Applications/Amphetamine.app` bundle provide a presence lead when observed together. The App Store app, Enhancer, Power Protect, and the unrelated same-name cross-platform GitHub project have different provenance. Confirm the installed app's bundle identifier (`com.if.Amphetamine` in the developer's [resource path](https://github.com/x74353/Amphetamine/blob/main/README.md)), `_MASReceipt`, executable, and version on the endpoint. A process hit is not evidence of an active keep-awake session or a security incident.

## TPRM intake considerations

**Potential risk.** Persistent keep-awake sessions can bypass ordinary sleep timing and leave sensitive work visible or workloads running longer than expected. Optional scripting, process monitoring, and the privileged Power Protect component enlarge the local security surface if enabled. Review these features separately from the base App Store app.

**Questions and evidence to request.** Identify the business owner and approved use, exact App Store ID and version, distribution and update owner, data handled by triggers, whether Enhancer or Power Protect is installed, any sudoers entry, privacy terms, incident contact, and removal procedure. Validate the deployed signature and effective permissions on a managed Mac.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:09:07Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story for this exact Mac App Store app was verified in the six-month review window. General macOS security articles and reports about unrelated software with the same name are excluded.

## Sources

- [Mac App Store product, publisher, icon, OS and privacy details](https://apps.apple.com/us/app/amphetamine/id937984704) (Third party)
- [Developer's app path check](https://github.com/x74353/Amphetamine-Enhancer/blob/master/Xcode%20Project/Amphetamine%20Enhancer/AppDelegate.m) (First party)
- [Developer's process check](https://github.com/x74353/Amphetamine-Enhancer/blob/master/Xcode%20Project/Amphetamine%20Enhancer/Scripts/amphetamine-enhancer-cdmManager.sh) (First party)
- [Developer's optional Power Protect component](https://github.com/x74353/Amphetamine-Power-Protect/blob/main/README.md) (First party)
- [Developer's 2014 launch account](https://github.com/x74353/SaveAmphetamine) (First party)
- [Developer profile and current location](https://github.com/x74353) (First party)
- [NVD product CPE search endpoint](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Amphetamine%20macOS) (Third party; zero candidates at review)
