---
title: Proton Pass for Safari
slug: proton-pass-for-safari
category: password-managers
summary: macOS App Store host application that installs Proton Pass's Safari password-manager extension; separate from the Proton Pass desktop app.
vendor: Proton AG
website: https://proton.me/pass/download/safari
updated: '2026-12-29'
updated_utc: '2026-12-29T23:50:32Z'
supported_os:
- name: macOS
  scope: Apple Mac App Store item 6502835663 is a mac-software package with bundle ID me.proton.pass.catalyst and a Safari web extension; it is distinct from Proton Pass Desktop.
  source: https://itunes.apple.com/lookup?id=6502835663&country=gb
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Proton Pass for Safari
      role: Native macOS extension-host executable named by the product's Xcode target; require the exact app-bundle image path
      image_path_guard: /Applications/Proton Pass for Safari.app/Contents/MacOS/Proton Pass for Safari
      source: https://github.com/ProtonMail/WebClients/blob/main/applications/pass-extension/safari/Proton%20Pass.xcodeproj/project.pbxproj
      source_party: first-party
    paths:
    - value: /Applications/Proton Pass for Safari.app/Contents/MacOS/Proton Pass for Safari
      role: Default system Applications bundle image path derived from the vendor's named Xcode product; verify an App Store install's actual location
      source: https://github.com/ProtonMail/WebClients/blob/main/applications/pass-extension/safari/Proton%20Pass.xcodeproj/project.pbxproj
      source_party: first-party
      detect: false
    - value: /Applications/Proton Pass for Safari.app
      role: App Store bundle location observed in an independent installed-app inventory; context only because per-user locations can vary
      source: https://forums.macrumors.com/threads/help-identifying-macos-malware.2447683/
      source_party: third-party
      detect: false
recent_research: []
---

# Proton Pass for Safari

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Proton%20Pass%20for%20Safari). Live NVD keyword search returned no exact CPE for the Safari extension wrapper. Proton Pass desktop, browser-extension, and service findings require separate component review.

## Application brief

[Proton Pass for Safari](https://proton.me/pass/download/safari) provides a native macOS host for Proton's Safari browser extension. Proton's [setup guide](https://proton.me/support/pass-setup) describes enabling the extension in Safari and granting website access so it can offer saved logins, password generation, and autofill. The ranked [App Store item 6502835663](https://apps.apple.com/gb/app/proton-pass-for-safari/id6502835663) is classified as `mac-software` and identifies `me.proton.pass.catalyst` as its bundle ID in [Apple's lookup record](https://itunes.apple.com/lookup?id=6502835663&country=gb). Proton explicitly describes the Safari extension as a companion to, but separate from, the [standalone desktop client](https://proton.me/blog/proton-pass-all-devices).

## Endpoint footprint

The [vendor's public Xcode project](https://github.com/ProtonMail/WebClients/blob/main/applications/pass-extension/safari/Proton%20Pass.xcodeproj/project.pbxproj) names the macOS target and built product `Proton Pass for Safari.app`; its target product name establishes the `Proton Pass for Safari` executable basename. A [vendor build guide](https://github.com/ProtonMail/WebClients/blob/main/applications/pass-extension/README.md) opens the built `.app` bundle, and an [independent installed-app inventory](https://forums.macrumors.com/threads/help-identifying-macos-malware.2447683/) shows the Safari extension under `/Applications/Proton Pass for Safari.app`. The generated process hunt requires the conventional `/Applications/Proton Pass for Safari.app/Contents/MacOS/Proton Pass for Safari` image path, which should be verified against the actual App Store installation. An installation under a user's Applications directory or a changed executable name would not match this selector.

The Safari web extension runs within Safari's extension architecture, so its browser activity may not appear under the host application's process name. The host-process hit is a lead to package presence, not proof that the extension is enabled, signed in, or autofilling on a particular site.

## Network telemetry

The extension needs a Proton account and can sync vault data, but no host-specific network destination was independently tied to this App Store package. Browser traffic to Proton or a user's visited login sites is not attributed to this host process by this brief. Confirm observed Safari extension events, account configuration, and tenant proxy logs rather than turning a broad `proton.me` hostname into a local installation detector.

## Signing certificates

Apple's Store record identifies **Proton AG** as the developer, and the vendor project uses bundle ID `me.proton.pass.catalyst`. The reviewed public sources do not provide a current installed App Store certificate subject, serial, fingerprint, or chain for this host. Verify the local bundle's Team ID and code-signing authorities before a signer-based attribution; no signer detection is asserted here.

## Company and iconography

**Proton AG** publishes Proton Pass and its Safari extension. The [official product page](https://proton.me/pass/download/safari) and App Store listing show the product's purple Pass iconography; visual similarity is not authenticity evidence. The parent-company, founding-year, and country facts for Proton AG are linked from the catalog's publisher review. Check the `me.proton.pass.catalyst` bundle ID and installed signature when distinguishing this extension host from the desktop client or copycat browser extensions.

## Analyst notes

This package can be present while Safari is closed or the extension is disabled. Check Safari extension management state, account enrollment, assigned vaults, and browser policy before inferring use. A password manager may legitimately hold highly sensitive credentials; scope the investigation to the actual organization and user permissions.

## TPRM intake considerations

**Potential risk.** The extension can access login pages granted by Safari and manage passwords, payment details, notes, and generated aliases. Shared vaults and account recovery affect who can access company secrets; browser-extension permission and autofill controls affect exposure on untrusted pages.

**Questions and evidence to request.** Establish the business edition, managed account domain, SSO/MFA enforcement, device and browser policy, vault-sharing model, recovery procedures, extension website permissions, audit/export capability, data residency, subprocessors, incident notice, key-management claims, offboarding steps, and how the Safari host is updated. Confirm whether the separate desktop client is also approved.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:46:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No reviewed story published in the past six months was verified as specifically discussing this Safari extension host. Generic password-manager or phishing stories are not attributed to this package without a product-specific source.

## Sources

- [Apple lookup for exact macOS Store ID and bundle ID](https://itunes.apple.com/lookup?id=6502835663&country=gb) (Third party)
- [Proton Pass Safari download and product page](https://proton.me/pass/download/safari) (First party)
- [Proton Safari extension setup](https://proton.me/support/pass-setup) (First party)
- [Proton's public Xcode project](https://github.com/ProtonMail/WebClients/blob/main/applications/pass-extension/safari/Proton%20Pass.xcodeproj/project.pbxproj) (First party; bundle and executable target)
- [Proton build guide](https://github.com/ProtonMail/WebClients/blob/main/applications/pass-extension/README.md) (First party; bundle build output)
- [Independent installed extension inventory](https://forums.macrumors.com/threads/help-identifying-macos-malware.2447683/) (Third party; historical Applications location)
