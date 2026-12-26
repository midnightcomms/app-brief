---
title: Bitdefender Virus Scanner
slug: bitdefender-virus-scanner
category: endpoint-security
summary: Mac App Store on-demand malware scanner with user-granted file access and signature updates.
vendor: Bitdefender SRL
website: https://www.bitdefender.com/
first_party_domains:
- bitdefender.com
chart_aliases:
- source_type: macos
  source_id: '500154009'
  name: Bitdefender Virus Scanner
  identity_source: https://apps.apple.com/dk/app/bitdefender-virus-scanner/id500154009
  corroboration_source: https://www.bitdefender.com/en-us/support/security-advisories/insufficient-hardened-runtime-or-library-validation-signing-in-bitdefender-virus-scanner-for-macos
  scope_note: Original researcher inspected the sandboxed Mac app and full executable path for a pre-3.18 build. The exact Store item now reports 3.18; verify that its current path and signature remain the same.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 500154009, Bitdefender Virus Scanner 3.18 at review; separate from the commercial Bitdefender Antivirus for Mac suite.
  source: https://apps.apple.com/dk/app/bitdefender-virus-scanner/id500154009
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: BitdefenderVirusScanner
      role: Mac App Store scanner foreground executable in original CVE-2024-11128 research; historical pre-3.18 sample.
      source: https://www.pentraze.com/vulnerability-reports/cve-2024-11128/
      source_party: third-party
    paths:
    - value: /Applications/BitdefenderVirusScanner.app/Contents/MacOS/BitdefenderVirusScanner
      role: Full sandboxed scanner image path in original researcher codesign output; verify current 3.18 installation.
      source: https://www.pentraze.com/vulnerability-reports/cve-2024-11128/
      source_party: third-party
recent_research: []
---

# Bitdefender Virus Scanner

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:bitdefender:virus_scanner:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Bitdefender+Virus+Scanner). NVD dictionary names the Bitdefender Virus Scanner product family. Compare affected versions and the exact macos package before attributing a vulnerability; the CPE is not a package receipt.

## Application brief

[Bitdefender Virus Scanner](https://apps.apple.com/dk/app/bitdefender-virus-scanner/id500154009) is a free, on-demand Mac malware scanner from Bitdefender SRL. It offers critical-location, deep-system, and user-selected scans; detection of Mac and Windows malware in common files and archives; signature updates before scans; quarantine; and exclusions. Its App Store sandbox limits scanning to locations the user grants. The Store description says it does **not** scan programs in memory, so it should not be presented as equivalent to a continuously running endpoint protection suite. This is a different package from the paid Bitdefender Antivirus for Mac product.

## Operating system support

The [exact Store item 500154009](https://apps.apple.com/dk/app/bitdefender-virus-scanner/id500154009) is **Mac only** and lists macOS 10.11 or later. Its Store version was **3.18** at this review. No Windows or Linux installer should be attributed to this product merely because the engine can detect Windows malware in files.

## Endpoint footprint

[Pentraze's original CVE-2024-11128 analysis](https://www.pentraze.com/vulnerability-reports/cve-2024-11128/) reports `Executable=/Applications/BitdefenderVirusScanner.app/Contents/MacOS/BitdefenderVirusScanner`, bundle identifier `com.bitdefender.BitdefenderVirusScanner`, a sandbox entitlement, and historical Team ID `GUNFMW623Y`. Its inspected binary preceded the fix in version 3.18. [Bitdefender's advisory](https://www.bitdefender.com/en-us/support/security-advisories/insufficient-hardened-runtime-or-library-validation-signing-in-bitdefender-virus-scanner-for-macos) independently names `BitdefenderVirusScanner` and the 3.18 fix. These facts establish a product-scoped Mac image lead; confirm the observed version, receipt, bundle identifier, signer, and full path on current systems before asserting installation or exposure.

The original analysis also records exclusion data under `~/Library/Containers/com.bitdefender.BitdefenderVirusScanner/Data/Library/Application Support/Bitdefender Virus Scanner/antivirus.bundle/exclusions.plist`. That is a version-scoped configuration artifact, not an executable detector and not by itself proof of active protection.

## Network telemetry

The [Store description](https://apps.apple.com/dk/app/bitdefender-virus-scanner/id500154009) says the scanner updates malware definitions before scanning. The original bundle entitlements permit outbound network connections, but neither source establishes a stable hostname or IP range exclusive to this Store scanner. Correlate network events with the full executable path, receipt, definition-update timing, scan activity, and actual destinations. A generic `bitdefender.com` visit can be browser traffic or a different product.

## Signing certificates

The Store names **Bitdefender SRL** as developer. Pentraze's historical code-signing output records Team ID **`GUNFMW623Y`** for its pre-3.18 scanner sample, but not a current leaf subject, serial, or fingerprint. The fixed Store build's signature must be rechecked before using a Team ID or publisher name as a detection condition. Developer identity is not a verified certificate subject.

## Company and iconography

Bitdefender says it was founded in **Romania in 2001** in its [2026 company material](https://blogapp.bitdefender.com/hotforsecurity/content/files/2026/12/Family_Global-Scam-2026.pdf). The [Mac App Store listing](https://apps.apple.com/dk/app/bitdefender-virus-scanner/id500154009) identifies legal provider Bitdefender SRL and a Bucharest address, and displays the current product icon. The icon and company name are visual and business context, not endpoint authenticity evidence.

## Analyst notes

Differentiate this free on-demand scanner from Bitdefender's commercial Mac endpoint products. When investigating a hit, collect Store receipt, version, Team ID, code-signing chain, `com.bitdefender.BitdefenderVirusScanner` bundle ID, scan permissions, exclusion state, definition-update status, and last scan result. A same-named process can be spoofed.

## TPRM intake considerations

**Potential risk.** The scanner can be granted broad file access, quarantine files, and retain exclusions. In vulnerable releases before 3.18, [CVE-2024-11128](https://www.cve.org/CVERecord?id=CVE-2024-11128) allowed code injection in the scanner process and possible abuse of granted privacy permissions. A current Store listing at 3.18 does not prove every deployed endpoint is patched.

**Questions and evidence to request.** Confirm the exact deployed Store package, installed version, current signature and receipt, access to sensitive and cloud-synced folders, quarantine retention, exclusion administration, definition-update behavior, scan coverage and scheduling, telemetry handling, support and incident contacts, data residency, software update ownership, and procedures to replace or remove the app. For enterprise use, determine whether an on-demand tool meets the intended protection requirement.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-26 through 2026-12-26 UTC and associated with the mapped CPE family; checked 2026-12-26T21:28:01Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No research story published in the past six months was verified as discussing this exact Store scanner. Historical product-specific research: [Pentraze, “macOS Bitdefender Virus Scanner - Transparency, Consent and Control (TCC) Bypass and Configuration Tampering for Defense Evasion”](https://www.pentraze.com/vulnerability-reports/cve-2024-11128/) (January 2025). See also [Bitdefender's CVE-2024-11128 advisory](https://www.bitdefender.com/en-us/support/security-advisories/insufficient-hardened-runtime-or-library-validation-signing-in-bitdefender-virus-scanner-for-macos). These references establish version-scoped risk, not evidence of a current campaign.

## Sources

- [Mac App Store item 500154009](https://apps.apple.com/dk/app/bitdefender-virus-scanner/id500154009) (Third-party platform; exact Mac package, version, feature limits, legal provider and icon; GET reviewed 2026-12-26 UTC)
- [Pentraze original CVE-2024-11128 report](https://www.pentraze.com/vulnerability-reports/cve-2024-11128/) (Third party; full image path, bundle ID, sandbox, historical Team ID and exclusion path; search-indexed GET evidence reviewed 2026-12-26 UTC)
- [Bitdefender CVE-2024-11128 advisory](https://www.bitdefender.com/en-us/support/security-advisories/insufficient-hardened-runtime-or-library-validation-signing-in-bitdefender-virus-scanner-for-macos) (First party; executable name, affected versions, fix; search-indexed GET evidence reviewed 2026-12-26 UTC)
- [CVE record](https://www.cve.org/CVERecord?id=CVE-2024-11128) (Third party; historical vulnerability metadata; GET reviewed 2026-12-26 UTC)
- [Bitdefender 2026 company material](https://blogapp.bitdefender.com/hotforsecurity/content/files/2026/12/Family_Global-Scam-2026.pdf) (First party; founding and country; GET reviewed 2026-12-26 UTC)
