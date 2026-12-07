---
title: Web eID for Safari
slug: web-eid-safari
category: digital-identity
summary: RIA's macOS Safari extension host for Estonian and other supported EU electronic identity cards.
vendor: Riigi Infosüsteemi Amet
website: https://web-eid.eu/
updated: '2026-12-07'
updated_utc: '2026-12-07T01:03:00Z'
chart_aliases:
- source_type: macos
  source_id: '1576665083'
  name: Web eID
  identity_source: https://apps.apple.com/ee/app/web-eid/id1576665083
  corroboration_source: https://web-eid.eu/
  scope_note: The Mac App Store display name is Web eID while the vendor's
    Safari host bundle is named Web eID for Safari; the separate native
    host for other browsers is excluded.
supported_os:
- name: macOS
  scope: Mac App Store Safari host and extension; RIA specifies macOS 14 or later. This profile excludes the separately distributed Web eID native host for other browsers.
  source: https://web-eid.eu/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: web-eid-safari
      role: Main executable target of the RIA Safari host bundle; check the signed App Store bundle identity on the endpoint
      source: https://github.com/web-eid/web-eid-app/blob/main/src/mac/CMakeLists.txt
      source_party: first-party
    paths:
    - value: /Applications/web-eid-safari.app/Contents/MacOS/web-eid-safari
      role: Safari host app executable; RIA's build installs the bundle under /Applications and an independent Mac inventory observes the app bundle there
      source: https://github.com/web-eid/web-eid-app/blob/main/src/mac/CMakeLists.txt
      source_party: first-party
    - value: /Applications/web-eid-safari.app
      role: Observed installed app bundle for package eu.web-eid.web-eid-safari; context for inventory rather than executable telemetry
      source: https://www.auul.pri.ee/wiki/Mac_OS_X_operatsioonis%C3%BCsteemi_kasutamine_f%C3%BC%C3%BCsilise_MacBook_Air_M4_arvutiga
      source_party: third-party
      detect: false
recent_research: []
---

# Web eID for Safari

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Web%20eID). No exact NVD CPE for the Web eID for Safari Mac App Store host was established in the reviewed search. DigiDoc4, the Web eID native host, and card middleware are separate product scopes.

## Application brief

[RIA's Web eID](https://web-eid.eu/) enables browser-based authentication and document signing with supported national electronic identity smart cards. Its JavaScript site component, browser extension, and native app coordinate a web service request with the card reader and PIN prompt; the client itself does not establish the trustworthiness of the requesting website or prove that a signing operation succeeded. The [Mac App Store listing](https://apps.apple.com/us/app/web-eid/id1576665083?mt=12) is **Web eID for Safari**, a Safari extension host published by **RIA**. RIA distributes a separate native host installer for Chrome, Firefox, and Edge. The two Mac packages must not be merged by a common product name.

## Endpoint footprint

The [RIA source build](https://github.com/web-eid/web-eid-app/blob/main/src/mac/CMakeLists.txt) creates the `web-eid-safari` app-bundle executable, identifies the bundle as `eu.web-eid.web-eid-safari`, embeds `web-eid-safari-extension.appex`, and packages the app for `/Applications`. An [independent Mac installation inventory](https://www.auul.pri.ee/wiki/Mac_OS_X_operatsioonis%C3%BCsteemi_kasutamine_f%C3%BC%C3%BCsilise_MacBook_Air_M4_arvutiga) observes `/Applications/web-eid-safari.app` and a `pkgutil` receipt for `eu.web-eid.web-eid-safari`. The main binary lead is `/Applications/web-eid-safari.app/Contents/MacOS/web-eid-safari`; use the bundle identifier and package receipt to confirm this is the Store product. Safari may run extension code inside browser processes, so a missing long-lived host process does not establish absence.

RIA documents a host log at `~/Library/Containers/eu.web-eid.web-eid-safari/Data/Library/Application Support/RIA/web-eid-safari/web-eid-safari.log` on its [Web eID support page](https://web-eid.eu/). It is a user-data artifact, not an executable path or a direct detection selector. The separately installed `web-eid.app` native host is excluded from this chart identity.

## Operating system support

RIA describes the [Safari distribution as macOS 14 or later](https://web-eid.eu/). The product also has components for other desktop browsers, but this profile and Store ID **1576665083** cover only the Mac App Store Safari host. Confirm the browser and smart-card middleware in the actual deployment.

## Network telemetry

No stable, process-specific service hostname was established for the Safari host. Authentication and signing requests go to the relying party chosen by the user, and the catalog does not treat the project website as an endpoint destination. Inspect the site origin, browser extension, card operation, TLS session, and host logs together; a domain hit alone would not establish application presence.

## Signing certificates

The RIA [packaging source](https://github.com/web-eid/web-eid-app/blob/main/src/mac/CMakeLists.txt) has a distribution-signing step but parameterizes the certificate identity. It does not publish the leaf signing subject or fingerprint of the installed Store build. Verify the local bundle's code-signing chain, team identity, bundle ID, and receipt before creating a signer-based allow rule. No leaf certificate is asserted here.

## Company and iconography

[Riigi Infosüsteemi Amet (RIA)](https://ria.ee/en/authority-news-and-contact/authority-and-management/tasks-and-structure-authority) is Estonia's Information System Authority, responsible for national digital-state and cyber-security functions. It took its current institutional form on **1 June 2011**; country of origin is **Estonia**. The [Mac App Store product listing](https://apps.apple.com/us/app/web-eid/id1576665083?mt=12) is the reference for current Web eID iconography. The icon is linked, not redistributed. Procurement should identify whether the service counterparty is RIA, a relying party, or a separate trust-service provider.

## Analyst notes

Correlate `web-eid-safari`, the app bundle, `eu.web-eid.web-eid-safari`, the Safari extension, signed package receipt, and launch time. The extension can be installed while disabled. The host artifact shows software presence, not that an identity card was used or a document was signed.

## TPRM intake considerations

**Potential risk.** The extension mediates high-assurance identity and signing workflows. A compromised browser origin, extension, local native component, or trust service could affect which request the user approves. Local logs and browser data may reveal identity or transaction metadata.

**Questions and evidence to request.**

- Identify supported card types, browsers, relying parties, users, PIN prompts, and whether signing is legally consequential.
- Verify the Mac App Store bundle ID, extension entitlement, signed team identity, update channel, and revocation response for compromised builds.
- Review what personal data, card metadata, and signed-document content reach RIA or a relying party; identify retention, data roles, subprocessors, hosting region, incident notice, and audit evidence.
- Test extension disablement, uninstall, card removal, log collection, trust-list outages, and failure behavior when a relying party or card service is unavailable.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research from the last six months was verified for this Store package as of the last updated UTC timestamp. Check current RIA advisories and independent reporting before relying on this list.

## Sources

- [RIA Web eID product and installation documentation](https://web-eid.eu/) (First party)
- [Web eID for Safari Mac App Store listing](https://apps.apple.com/us/app/web-eid/id1576665083?mt=12) (Third party; Store metadata)
- [RIA Web eID architecture and use](https://ria.ee/en/state-information-system/electronic-identity-eid-and-trust-services/digidoc-applications-and-web) (First party)
- [RIA Safari host build and package definition](https://github.com/web-eid/web-eid-app/blob/main/src/mac/CMakeLists.txt) (First party)
- [Observed Safari host install and package receipt](https://www.auul.pri.ee/wiki/Mac_OS_X_operatsioonis%C3%BCsteemi_kasutamine_f%C3%BC%C3%BCsilise_MacBook_Air_M4_arvutiga) (Third party)
- [RIA institutional history](https://ria.ee/en/authority-news-and-contact/authority-and-management/tasks-and-structure-authority) (First party)
