---
title: Blackmagic Disk Speed Test
slug: blackmagic-disk-speed-test
category: system-monitoring
summary: Mac storage benchmark that measures sequential read and write throughput.
vendor: Blackmagic Design
website: https://www.blackmagicdesign.com/products/blackmagicdiskspeedtest
updated: '2026-12-07'
updated_utc: '2026-12-07T03:44:53Z'
supported_os:
- name: macOS
  scope: Mac App Store item 425264550 and bundle com.blackmagic-design.DiskSpeedTest; other distributions require separate evidence.
  source: https://apps.apple.com/at/app/blackmagic-disk-speed-test/id425264550
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: DiskSpeedTest
      role: Observed Mac product process or contained extension
      source: https://forums.macrumors.com/threads/macos-high-sierra-app-quit-unexpectedly.2274200/
      source_party: third-party
    paths:
    - value: /Applications/Blackmagic Disk Speed Test.app/Contents/MacOS/DiskSpeedTest
      role: Observed executable within exact Mac app bundle
      source: https://forums.macrumors.com/threads/macos-high-sierra-app-quit-unexpectedly.2274200/
      source_party: third-party
recent_research: []
---

# Blackmagic Disk Speed Test

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Blackmagic+Disk+Speed+Test). No exact CPE was verified for this Mac App Store product; broader brand or platform records require affected-build matching.

## Application brief

Blackmagic Disk Speed Test writes and reads test data to estimate storage throughput and video-format suitability. The exact App Store identity is 425264550 with bundle com.blackmagic-design.DiskSpeedTest. It is separate from Blackmagic camera, capture, and editing products. [Mac App Store item](https://apps.apple.com/at/app/blackmagic-disk-speed-test/id425264550) (third-party distribution metadata).

## Endpoint footprint

A 2020 crash report explicitly ties process DiskSpeedTest and the full executable path to bundle com.blackmagic-design.DiskSpeedTest on an App Store installation. The report concerns a code-signature failure in a Qt framework on that old system, not a current vulnerability or a malicious-app conclusion. [Endpoint source](https://forums.macrumors.com/threads/macos-high-sierra-app-quit-unexpectedly.2274200/) (third-party observation). Presence hunting should pair process DiskSpeedTest with /Applications/Blackmagic Disk Speed Test.app/Contents/MacOS/DiskSpeedTest, then validate bundle com.blackmagic-design.DiskSpeedTest, Store receipt, version, and signer.

## Operating system support

The verified app identity is macOS item [425264550](https://apps.apple.com/at/app/blackmagic-disk-speed-test/id425264550). This card does not infer a Windows or Linux binary from the same brand or service.

## Network telemetry

The benchmark itself is local disk I/O; no mandatory product network destination was verified. App Store update traffic does not prove a benchmark ran. Correlate test volume and write activity.

## Signing certificates

The Store seller is known, but no current certificate subject, fingerprint, issuer, or expiration was verified for this exact executable. Inspect the installed bundle signature before signer-based policy.

## Company and iconography

Blackmagic Design is an Australian media-technology company. A Singapore economic development publication dates it to 2001, while Blackmagic identifies its Australian legal address. The product speedometer icon appears on the App Store listing. [Company source](https://www.blackmagicdesign.com/privacy) (first party).

## Analyst notes

Installation, process launch, account sign-in, and product use are separate observations. Preserve exact App Store item and bundle identifiers when reconciling asset inventory; a historic crash or sample path must be checked against the current endpoint.

## TPRM intake considerations

**Potential risk.** Benchmark writes can stress production storage or alter measurements; removable and shared volumes may contain sensitive data.

**Questions and evidence to request.** Confirm permitted volumes, change windows, test-file handling, performance impact, update source, and signer checks.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:44:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month article was verified as specifically assessing this exact App Store build. User diagnostics and broad vendor advisories are not attributed as product incidents without matching version and component evidence.

## Sources

- [Mac App Store product](https://apps.apple.com/at/app/blackmagic-disk-speed-test/id425264550) (Third party)
- [Apple lookup metadata](https://itunes.apple.com/lookup?id=425264550&country=us) (Third party)
- [Endpoint executable evidence](https://forums.macrumors.com/threads/macos-high-sierra-app-quit-unexpectedly.2274200/) (Third party)
- [Company information](https://www.blackmagicdesign.com/privacy) (First party)
- [NVD CPE lookup](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Blackmagic+Disk+Speed+Test) (Third party)
