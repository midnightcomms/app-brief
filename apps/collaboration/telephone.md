---
title: Telephone
slug: telephone
category: collaboration
summary: macOS SIP softphone for voice calls through a company PBX or chosen VoIP provider, with optional TLS and SRTP.
vendor: 64 Characters UG (haftungsbeschränkt)
website: https://www.64characters.com/telephone/
updated: '2026-12-25'
updated_utc: '2026-12-25T16:40:36Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 406825478 and bundle com.tlphn.Telephone; current vendor FAQ retains the same main-image path seen in historical Store crash reports.
  source: https://apps.apple.com/us/app/telephone/id406825478
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Telephone
      role: Main Mac image named by current vendor FAQ and historical App Store crash reports for item 406825478; require its full path.
      image_path_guard: /Applications/Telephone.app/Contents/MacOS/Telephone
      source: https://www.64characters.com/telephone/faq/
      source_party: first-party
    paths:
    - value: /Applications/Telephone.app/Contents/MacOS/Telephone
      role: Main image in current vendor FAQ and historical Store reports; user-local install location can vary.
      source: https://www.64characters.com/telephone/faq/
      source_party: first-party
      detect: false
recent_research: []
---

# Telephone

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Telephone+VoIP+macOS). The reviewed NVD keyword search for Telephone VoIP macOS returned no exact current application CPE. Similar names, distribution wrappers, and dependencies are excluded.

## Application brief

[Telephone](https://www.64characters.com/telephone/) is a Mac SIP softphone that places and receives calls through a configured corporate PBX or VoIP provider. The [Mac App Store listing](https://apps.apple.com/us/app/telephone/id406825478) describes contacts autocomplete, multiple accounts, call history, mute, hold, transfer, call waiting, `sip:` and `tel:` links, and optional TLS/SRTP. Telephone Pro adds fuller call history and additional simultaneous-call capacity through an in-app subscription. A SIP account or company server is needed to place calls; app presence alone does not indicate a completed call.

## Operating system support

The [App Store item](https://apps.apple.com/us/app/telephone/id406825478) is **Mac only**. The [vendor's project](https://github.com/64characters/Telephone) also describes it as a Mac SIP softphone. This brief does not claim a Windows or Linux edition.

## Endpoint footprint

The [current vendor FAQ](https://www.64characters.com/telephone/faq/) specifies `/Applications/Telephone.app/Contents/MacOS/Telephone` to launch debug logging and names preference domain `com.tlphn.Telephone`. A [historical Mac crash report](https://gist.github.com/luser/1070777) independently records that same process path and bundle ID together with exact **App Item ID 406825478**. Although the report is old, the current first-party path is the same. Confirm the current App Store receipt, version, image path, and signature on a managed Mac before using a hit as the chart package.

## Network telemetry

Telephone connects to the SIP server configured by the user or organization, which can be a local PBX or an external provider. The [vendor privacy policy](https://www.64characters.com/privacy/) says SIP over TLS requires SRTP for voice media, while UDP or TCP SIP configurations send connections to the configured server in cleartext unless another encryption layer is supplied. Do not assume a fixed vendor domain. Correlate the guarded process with the configured SIP registrar, media peers, transport, and call timing.

## Signing certificates

Apple names **64 Characters** as developer and **64 Characters UG (haftungsbeschränkt)** as seller for exact item 406825478. Those are publisher identity facts, not a verified current leaf certificate. No certificate subject, serial, issuer, or fingerprint was established; capture `codesign` output and App Store receipt from a known-good installed copy before signer matching.

## Company and iconography

The [vendor imprint](https://www.64characters.com/impressum/) identifies 64 Characters UG as a company registered in **Berlin, Germany**, with Alexey Kuznetsov as managing director. Its founding year was not independently established. The [App Store artwork](https://apps.apple.com/us/app/telephone/id406825478) shows the product's phone-oriented icon; use bundle, path, receipt, and signature for identification.

## Analyst notes

Expected usage can involve microphone access, contacts lookup, local call history, and network traffic to an enterprise PBX or external SIP provider. SIP signalling and voice media may have different destinations. A process hit shows client execution but not account login, call completion, recording, or exfiltration.

## TPRM intake considerations

**Potential risk.** The client can expose call metadata, contacts, credentials, and live audio to a configured SIP provider or PBX. The [vendor policy](https://www.64characters.com/privacy/) states that UDP/TCP SIP configurations use cleartext, so transport and media encryption must be reviewed. The app may become a default handler for `sip:` and `tel:` links, adding a phishing or misdial workflow risk.

**Questions and evidence to request.** Confirm the approved SIP provider and geography, PBX ownership, TLS/SRTP enforcement, certificate validation, account provisioning and revocation, call-recording policy, call-history retention, microphone and contacts permissions, emergency-calling limitations, update lifecycle, subscription terms, and incident support. Obtain an installed receipt and signed image for the deployed version.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-25 through 2026-12-25 UTC; checked 2026-12-25T16:29:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware article was verified as specifically assessing the Telephone Mac App Store client. General SIP protocol and PBX research should not be presented as product-specific findings.

## Sources

- [Mac App Store item 406825478](https://apps.apple.com/us/app/telephone/id406825478) (Third-party platform; exact Mac identity, capabilities, seller, icon and OS; GET reviewed 2026-12-25 UTC)
- [64 Characters Telephone FAQ](https://www.64characters.com/telephone/faq/) (First party; current main image path, preference domain and operational behavior; GET reviewed 2026-12-25 UTC)
- [Historical Mac Store crash report](https://gist.github.com/luser/1070777) (Third-party user observation; main process, full path, bundle ID and exact App Item ID; GET reviewed 2026-12-25 UTC)
- [64 Characters Telephone project](https://github.com/64characters/Telephone) (First party; Mac product and SIP client scope; GET reviewed 2026-12-25 UTC)
- [64 Characters privacy policy](https://www.64characters.com/privacy/) (First party; SIP and media transport encryption claims; GET reviewed 2026-12-25 UTC)
- [64 Characters imprint](https://www.64characters.com/impressum/) (First party; legal entity and German registration; GET reviewed 2026-12-25 UTC)
