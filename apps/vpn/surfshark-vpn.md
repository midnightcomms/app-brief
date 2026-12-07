---
title: Surfshark VPN
slug: surfshark-vpn
category: vpn
summary: Mac VPN client that routes selected device traffic through Surfshark.
vendor: Surfshark
website: https://surfshark.com/
updated: '2026-12-07'
updated_utc: '2026-12-07T04:00:48Z'
supported_os:
- name: macOS
  scope: Mac App Store item 1437809329 and bundle com.surfshark.vpnclient.macos; other distributions require
    separate evidence.
  source: https://apps.apple.com/us/app/surfshark-vpn-stable-fast/id1437809329
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Surfshark
      role: Observed Mac product process or contained extension
      source: https://github.com/lp250isme/fix-surfshark-keychain
      source_party: third-party
    paths:
    - value: /Applications/Surfshark.app/Contents/MacOS/Surfshark
      role: Observed executable within exact Mac app bundle
      source: https://github.com/lp250isme/fix-surfshark-keychain
      source_party: third-party
recent_research: []
chart_aliases:
- source_type: macos
  source_id: '1437809329'
  name: 'Surfshark VPN: stable & fast'
  identity_source: https://apps.apple.com/us/app/surfshark-vpn-stable-fast/id1437809329
  corroboration_source: https://surfshark.com/
  scope_note: 'The chart listing uses Surfshark VPN: stable & fast; this brief uses Surfshark VPN for
    the same exact Store product ID. Endpoint indicators below are scoped to this package.'
---

# Surfshark VPN

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Surfshark+VPN). No exact CPE was verified for this Mac App Store product; broader brand or platform records require affected-build matching.

## Application brief

The Surfshark Mac App Store client creates a VPN tunnel to service endpoints and offers location and privacy settings. App Store item 1437809329 maps to com.surfshark.vpnclient.macos. This card covers the Mac app rather than its Windows or browser variants. [Mac App Store item](https://apps.apple.com/us/app/surfshark-vpn-stable-fast/id1437809329) (third-party distribution metadata).

## Endpoint footprint

A user troubleshooting report names the exact Surfshark executable path and says the app was reinstalled from the Mac App Store. Its account of private-keychain and system-extension state is a user observation, not a universal product finding. Validate bundle, receipt, version, signer, and extension locally. [Endpoint source](https://github.com/lp250isme/fix-surfshark-keychain) (third-party observation). Presence hunting should pair process Surfshark with /Applications/Surfshark.app/Contents/MacOS/Surfshark, then validate bundle com.surfshark.vpnclient.macos, Store receipt, version, and signer.

## Operating system support

The verified app identity is macOS item [1437809329](https://apps.apple.com/us/app/surfshark-vpn-stable-fast/id1437809329). This card does not infer a Windows or Linux binary from the same brand or service.

## Network telemetry

Tunnel endpoints and protocols vary with region and settings. VPN routing can change the apparent source for other apps. A VPN server IP alone cannot identify the original destination; capture tunnel configuration and process-attributed flows.

## Signing certificates

The Store seller is known, but no current certificate subject, fingerprint, issuer, or expiration was verified for this exact executable. Inspect the installed bundle signature before signer-based policy.

## Company and iconography

Surfshark says it was founded in Lithuania in 2018 and its VPN service is now offered by a Netherlands-registered company. The App Store seller is SURFSHARK LTD; confirm contracting entity. Its stylized S icon appears in vendor and Store assets. [Company source](https://surfshark.com/press) (first party).

## Analyst notes

Installation, process launch, account sign-in, and product use are separate observations. Preserve exact App Store item and bundle identifiers when reconciling asset inventory; a historic crash or sample path must be checked against the current endpoint.

## TPRM intake considerations

**Potential risk.** A third-party VPN can bypass enterprise egress, inspection, geolocation, and logging controls. Account, DNS, split tunnel, and key handling need review.

**Questions and evidence to request.** Confirm approved regions, protocols, DNS, no-logs evidence, split tunnel policy, device management, incident response, credential lifecycle, and signer verification.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:44:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month article was verified as specifically assessing this exact App Store build. User diagnostics and broad vendor advisories are not attributed as product incidents without matching version and component evidence.

## Sources

- [Mac App Store product](https://apps.apple.com/us/app/surfshark-vpn-stable-fast/id1437809329) (Third party)
- [Apple lookup metadata](https://itunes.apple.com/lookup?id=1437809329&country=us) (Third party)
- [Endpoint executable evidence](https://github.com/lp250isme/fix-surfshark-keychain) (Third party)
- [Company information](https://surfshark.com/press) (First party)
- [NVD CPE lookup](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Surfshark+VPN) (Third party)
