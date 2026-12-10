---
title: Software CIE
slug: software-cie
category: digital-identity
summary: Official macOS middleware for Italy's electronic identity card, supporting authentication, advanced electronic signatures, and PIN and PUK management.
vendor: Istituto Poligrafico e Zecca dello Stato Spa
website: https://www.cartaidentita.interno.gov.it/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: macOS
  scope: Official IPZS Mac App Store Software CIE, app ID 6476510798; Windows/Linux middleware and unofficial Apple Silicon forks are separate packages.
  source: https://apps.apple.com/it/app/software-cie/id6476510798
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: CIEToken
      role: CryptoTokenKit extension executable from the official CIE ID app bundle observed after Mac App Store installation
      source: https://github.com/italia/cie-middleware-macos/issues/66
      source_party: first-party
      command_line_marker: /Contents/PlugIns/CIEToken.appex/Contents/MacOS/CIEToken
      require_marker: true
    - value: CIE ID
      role: Main GUI process name in the same developer issue; exact current main executable path not verified
      source: https://github.com/italia/cie-middleware-macos/issues/66
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/CIE ID.app/Contents/PlugIns/CIEToken.appex/Contents/MacOS/CIEToken
      role: Product-specific CryptoTokenKit extension path from an App Store installation log
      source: https://github.com/italia/cie-middleware-macos/issues/66
      source_party: first-party
      detect: false
    - value: /Applications/CIE ID.app
      role: Main app bundle named in the official issue and older government forum log
      source: https://github.com/italia/cie-middleware-macos/issues/66
      source_party: first-party
      detect: false
recent_research: []
---

# Software CIE

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Software%20CIE). No exact IPZS Software CIE CPE was found on 2026-12-10. Two NVD CVE keyword matches concern Ciena products and were excluded by product scope.

## Application brief

The [Mac App Store listing](https://apps.apple.com/it/app/software-cie/id6476510798) identifies **Software CIE** as middleware released by Istituto Poligrafico e Zecca dello Stato (IPZS) for the Italian Ministry of the Interior. It enables electronic identity card authentication to digital services, advanced electronic signatures, and management of the card's PIN and PUK. The macOS package presents a **CIE ID** app and a CryptoTokenKit `CIEToken` extension. It interacts with a compatible NFC smart-card reader and the physical CIE. The app's presence alone does not prove a card is paired, a user authenticated, or a document signed.

## Operating system support

- **macOS:** The ranked product is Mac App Store ID **6476510798**, classified “Solo per Mac” by Apple. An [issue in the official middleware repository](https://github.com/italia/cie-middleware-macos/issues/66) explicitly discusses the App Store edition, its version scheme, and the CIE ID bundle. An independent [integration guide](https://github.com/PoliNetworkOrg/esign) likewise tells Mac users to install CIE ID from the Store under the name “Software CIE.” Windows and Linux CIE tools are separate distribution scopes and do not inherit this Mac executable path.

## Endpoint footprint

In an [official repository issue](https://github.com/italia/cie-middleware-macos/issues/66), a user who installed the Store edition supplied logs showing `Process: '/Applications/CIE ID.app/Contents/PlugIns/CIEToken.appex/Contents/MacOS/CIEToken'`; maintainers discussed the same App Store build and explained its versioning. That path and the `CIEToken` executable are the reviewed Mac presence indicators. The report also names the GUI process **CIE ID** and an application container under `~/Library/Containers/it.ipzs.SoftwareCIE.CIEToken/`, but a current main-GUI executable path and a stable user-home-independent container path were not verified for detections. The extension can activate only when a smart-card workflow needs it, so absence from process telemetry does not prove the app is uninstalled.

## Network telemetry

Authentication to government or relying-party services and signature validation may create network activity, but destinations depend on the visited service, certificate chain, and revocation configuration. No single hostname exclusive to this Mac Store package was verified. Do not equate generic Italian government, Apple Store, OCSP, or CRL traffic with local Software CIE installation without the package and process context.

## Signing certificates

The Mac App Store names **Istituto Poligrafico e Zecca dello Stato Spa** as developer. The [official issue's component signature output](https://github.com/italia/cie-middleware-macos/issues/66) lists Apple Mac OS Application Signing in the chain and Team ID **X3YLHJ3273** for a bundled `libcie-pkcs11.dylib` sample. That observation is component-scoped, dated 2024, and does not establish the current main app's leaf certificate or Team ID. Verify the installed Store bundle, receipt, and signatures before a signer rule is created.

## Company and iconography

[IPZS states](https://www.ipzs.it/) that it was founded in **1928** in **Italy** and is wholly owned by the Italian Ministry of Economy and Finance. Its operations include security printing, identity documents, digital identity, and coin production. The Store presents the official CIE branding and card-oriented iconography for this exact developer. An unofficial [Apple Silicon universal fork](https://github.com/gezza-dev/cie-id-macos-universal) has a separate developer and signing identity despite similar CIE branding; it must not be merged with the official Store product.

## Analyst notes

The `CIEToken` path identifies an official CIE ID bundle more narrowly than the generic words “CIE” or “token.” Correlate it with the App Store receipt and bundle identifier on the endpoint, especially where a legacy package or community fork may coexist. Smart-card services and browser authentication are separate processes. A public [issue about a 2024 pairing crash](https://github.com/italia/cie-middleware-macos/issues/66) is useful for path evidence, but it is not a current security advisory.

## TPRM intake considerations

**Potential risk.** The middleware handles national electronic identity operations, card PIN/PUK entry, cryptographic signing, and communication with a smart-card reader. Incorrectly sourced or unsigned builds can compromise identity assurance. Reader compatibility, browser integration, and Rosetta translation can affect availability on managed Macs.

**Questions and evidence to request.** Confirm the authorized identity workflows, approved App Store ID, reader models, card and PIN handling, signature purpose and legal owner, supported macOS and architecture, update control, app receipt and signer verification, certificate revocation behavior, log content and retention, support escalation, incident response, and safe removal. Distinguish the official IPZS package from community forks and older installer editions.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:33:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware research story was verified as specifically covering this official Mac Store CIE middleware. Reports on unrelated national eID apps, smart-card drivers, Ciena software, or unofficial forks are outside the card's product scope.

## Sources

- [Exact Mac App Store product and developer](https://apps.apple.com/it/app/software-cie/id6476510798) (Third party)
- [Official middleware repository and source tree](https://github.com/italia/cie-middleware-macos) (First party)
- [App Store edition and product-specific process/path evidence](https://github.com/italia/cie-middleware-macos/issues/66) (First party)
- [Independent Store installation guide](https://github.com/PoliNetworkOrg/esign) (Third party)
- [IPZS founding and ownership](https://www.ipzs.it/) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Software%20CIE) (Third party)
