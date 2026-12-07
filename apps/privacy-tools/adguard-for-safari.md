---
title: AdGuard for Safari
slug: adguard-for-safari
category: privacy-tools
summary: Safari content-blocking extension and companion Mac app.
vendor: AdGuard
website: https://adguard.com/en/adguard-safari/overview.html
updated: '2026-12-07'
updated_utc: '2026-12-07T04:00:48Z'
supported_os:
- name: macOS
  scope: Mac App Store item 1440147259 and bundle com.adguard.safari.AdGuard; other distributions require
    separate evidence.
  source: https://apps.apple.com/at/app/adguard-ad-blocker-for-safari/id1440147259
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: AdGuardForSafariBlockerExtension
      role: Observed Mac product process or contained extension
      source: https://github.com/AdguardTeam/AdGuardMiniForMac/issues/1024
      source_party: third-party
    paths:
    - value: /Applications/AdGuard for Safari.app/Contents/PlugIns/AdGuardForSafariBlockerExtension.appex/Contents/MacOS/AdGuardForSafariBlockerExtension
      role: Observed executable within exact Mac app bundle
      source: https://github.com/AdguardTeam/AdGuardMiniForMac/issues/1024
      source_party: third-party
recent_research: []
chart_aliases:
- source_type: macos
  source_id: '1440147259'
  name: 'AdGuard: Ad Blocker for Safari'
  identity_source: https://apps.apple.com/at/app/adguard-ad-blocker-for-safari/id1440147259
  corroboration_source: https://adguard.com/en/adguard-safari/overview.html
  scope_note: 'The chart listing uses AdGuard: Ad Blocker for Safari; this brief uses AdGuard for Safari
    for the same exact Store product ID. Endpoint indicators below are scoped to this package.'
---

# AdGuard for Safari

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AdGuard+for+Safari). No exact CPE was verified for this Mac App Store product; broader brand or platform records require affected-build matching.

## Application brief

AdGuard for Safari blocks ads and trackers through Safari content-blocking extensions and a companion app. App Store ID 1440147259 maps to com.adguard.safari.AdGuard. It is distinct from AdGuard for Mac systemwide filtering and AdGuard Mini branding. [Mac App Store item](https://apps.apple.com/at/app/adguard-ad-blocker-for-safari/id1440147259) (third-party distribution metadata).

## Endpoint footprint

A project issue diagnostic records the AdGuardForSafariBlockerExtension executable beneath AdGuard for Safari.app with extension identifier com.adguard.safari.AdGuard.BlockerExtension. This extension may run only while Safari loads content; absence of its process alone does not disprove installation. [Endpoint source](https://github.com/AdguardTeam/AdGuardMiniForMac/issues/1024) (third-party observation). Presence hunting should pair process AdGuardForSafariBlockerExtension with /Applications/AdGuard for Safari.app/Contents/PlugIns/AdGuardForSafariBlockerExtension.appex/Contents/MacOS/AdGuardForSafariBlockerExtension, then validate bundle com.adguard.safari.AdGuard, Store receipt, version, and signer.

## Operating system support

The verified app identity is macOS item [1440147259](https://apps.apple.com/at/app/adguard-ad-blocker-for-safari/id1440147259). This card does not infer a Windows or Linux binary from the same brand or service.

## Network telemetry

Filter-list updates may contact vendor or list sources, while Safari requests belong to visited sites. No app-exclusive destination was verified. Confirm Safari extension enablement as well as companion bundle presence.

## Signing certificates

The Store seller is known, but no current certificate subject, fingerprint, issuer, or expiration was verified for this exact executable. Inspect the installed bundle signature before signer-based policy.

## Company and iconography

AdGuard says it began in Moscow in 2009 and now operates from Limassol, Cyprus. Adguard Software Limited is the Store seller. The green shield icon appears in Store and vendor assets. [Company source](https://adguard.com/en/press-room.html) (first party).

## Analyst notes

Installation, process launch, account sign-in, and product use are separate observations. Preserve exact App Store item and bundle identifiers when reconciling asset inventory; a historic crash or sample path must be checked against the current endpoint.

## TPRM intake considerations

**Potential risk.** Browser content rules can inspect or alter page requests and disrupt business sites. Custom rules and updates require governance.

**Questions and evidence to request.** Confirm permitted lists, custom-rule control, extension permissions, update path, user override process, browser compatibility, and support ownership.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:44:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month article was verified as specifically assessing this exact App Store build. User diagnostics and broad vendor advisories are not attributed as product incidents without matching version and component evidence.

## Sources

- [Mac App Store product](https://apps.apple.com/at/app/adguard-ad-blocker-for-safari/id1440147259) (Third party)
- [Apple lookup metadata](https://itunes.apple.com/lookup?id=1440147259&country=us) (Third party)
- [Endpoint executable evidence](https://github.com/AdguardTeam/AdGuardMiniForMac/issues/1024) (Third party)
- [Company information](https://adguard.com/en/press-room.html) (First party)
- [NVD CPE lookup](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AdGuard+for+Safari) (Third party)
