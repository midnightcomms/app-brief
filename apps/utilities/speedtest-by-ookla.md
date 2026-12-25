---
title: Speedtest by Ookla
slug: speedtest-by-ookla
category: utilities
summary: macOS menu-bar network diagnostic client that measures latency, download and upload rates, and connection consistency.
vendor: Ookla, LLC
website: https://www.speedtest.net/apps/mac
updated: '2026-12-25'
updated_utc: '2026-12-25T16:43:13Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 1153157709, bundle com.ookla.speedtest-macos; researched full image comes from a version 1.25 crash report and should be confirmed against the current 1.29 app.
  source: https://apps.apple.com/us/app/speedtest-by-ookla/id1153157709
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Speedtest
      role: Main image in a Mac App Store crash report that names exact item ID 1153157709 and bundle com.ookla.speedtest-macos; require its full image path.
      image_path_guard: /Applications/Speedtest.app/Contents/MacOS/Speedtest
      source: https://forums.macrumors.com/threads/macos-12-monterey-on-unsupported-macs-thread.2299557/page-259
      source_party: third-party
    - value: SpeedTestHelper
      role: Historical optional Mac App Store login item; context only because current bundling and launch behavior are unverified.
      source: https://www.macfreak.nl/macos-en-osx/schone-installatie-van-intel-imac-naar-apple-silicon-mac-mini/msg690180/
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Speedtest.app/Contents/MacOS/Speedtest
      role: Exact version 1.25 Mac App Store image in crash report with matching app item ID and bundle ID; user-local installs may differ.
      source: https://forums.macrumors.com/threads/macos-12-monterey-on-unsupported-macs-thread.2299557/page-259
      source_party: third-party
      detect: false
    - value: /Applications/Speedtest.app/Contents/Library/LoginItems/SpeedTestHelper.app
      role: Historical optional login item observed in an independent Mac inventory; context only.
      source: https://www.macfreak.nl/macos-en-osx/schone-installatie-van-intel-imac-naar-apple-silicon-mac-mini/msg690180/
      source_party: third-party
      detect: false
recent_research: []
---

# Speedtest by Ookla

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Speedtest+by+Ookla). The reviewed NVD keyword search for Speedtest by Ookla returned no exact current application CPE. Similar names, distribution wrappers, and dependencies are excluded.

## Application brief

[Speedtest by Ookla](https://apps.apple.com/us/app/speedtest-by-ookla/id1153157709) is a native macOS menu-bar utility for measuring internet connection performance. It reports ping/latency, download and upload throughput, and connection consistency, with local history and shareable results. Tests select remote Speedtest servers across Ookla's global network; the observed destination can therefore vary by region, selection, and network conditions. The exact Mac App Store identity is **1153157709**, distinct from the website, command-line client, iOS app, and other desktop distributions.

## Operating system support

The [Mac App Store listing](https://apps.apple.com/us/app/speedtest-by-ookla/id1153157709) classifies this item as macOS software and identifies Ookla as developer. Ookla offers Speedtest on other platforms, but this brief's endpoint image and detection are limited to the Mac App Store product and do not infer Windows or Linux process paths.

## Endpoint footprint

A [public macOS crash report](https://forums.macrumors.com/threads/macos-12-monterey-on-unsupported-macs-thread.2299557/page-259) identifies `Speedtest` at `/Applications/Speedtest.app/Contents/MacOS/Speedtest`, bundle `com.ookla.speedtest-macos`, App Store item ID **1153157709**, and version 1.25. The matched item ID and bundle ID tie the process to this exact chart identity. An independent [Mac inventory](https://www.macfreak.nl/macos-en-osx/schone-installatie-van-intel-imac-naar-apple-silicon-mac-mini/msg690180/) also lists a `SpeedTestHelper` login item under the bundle; it is contextual only. The App Store currently lists version 1.29, so collect a current receipt and file image before treating an absent historical path as proof of absence.

## Network telemetry

Actual tests connect to regionally selected Speedtest servers and intentionally generate high-volume downstream and upstream traffic. The [App Store description](https://apps.apple.com/us/app/speedtest-by-ookla/id1153157709) describes Ookla's global testing network and result history. No static server IP or hostname set is asserted as a complete product signature. Analyze process-attributed connections during a test, destination selection, transfer sizes, remote port, and timestamp; a visit to `speedtest.net` from a browser is not desktop-app presence.

## Signing certificates

Apple lists **Ookla** as developer for exact App Store item 1153157709. A [third-party Mac trust report](https://texasbe2trill.github.io/macos-trust/) contains a team ID and invalid-signature observation for one Speedtest copy, but its provenance and build scope are insufficient for a trusted signer claim. No current App Store leaf certificate subject, issuer, serial, or fingerprint was verified; inspect a known-good installed receipt and `codesign` output before creating a signer rule.

## Company and iconography

[Accenture's 2026 acquisition announcement](https://newsroom.accenture.com/news/2026/accenture-to-acquire-ookla-to-strengthen-network-intelligence-and-experience-with-data-and-ai-for-enterprises) states Ookla was founded in **2006** and was a Ziff Davis division at the time of the announcement. Independent [industry material](https://www.itu.int/en/ITU-T/Workshops-and-Seminars/qos/20221017/Documents/Global%20Approaches%20to%20Regulatory%20Challenges.pdf) places its global headquarters in **Seattle, United States**. The familiar Speedtest gauge icon appears on the [Mac App Store listing](https://apps.apple.com/us/app/speedtest-by-ookla/id1153157709), but identity should be established from the item ID, bundle, path, and signature.

## Analyst notes

High-volume transfer and geographically variable endpoints are expected during a user-initiated speed test. A process hit does not prove that a test ran; a traffic burst does not prove malicious exfiltration. Review user intent, app version, server choice, remote address, signed bundle, and network-policy approval before classifying the activity.

## TPRM intake considerations

**Potential risk.** The test discloses network performance and potentially public IP, ISP, approximate location, device and connection attributes to the service and selected test server. Bandwidth saturation can affect production traffic or metered links. Local result history can reveal sites, times, and connection characteristics.

**Questions and evidence to request.** Confirm allowed devices and test cadence, data categories transmitted or retained, test-server selection and geography, privacy terms and subprocessors, rate or bandwidth controls, proxy compatibility, update and incident contact, result retention and export, and offboarding of local history. Ask for the exact deployed App Store item, version, and signed bundle.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-25 through 2026-12-25 UTC; checked 2026-12-25T16:29:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware research article was verified as specifically assessing this Mac App Store client. Network quality reports that use Speedtest results are operational data, not threat intelligence about the application.

## Sources

- [Mac App Store item 1153157709](https://apps.apple.com/us/app/speedtest-by-ookla/id1153157709) (Third-party platform; exact Mac identity, function, developer, icon and version; GET reviewed 2026-12-25 UTC)
- [Mac crash report with App Store item and full image](https://forums.macrumors.com/threads/macos-12-monterey-on-unsupported-macs-thread.2299557/page-259) (Third party; exact item ID, bundle ID, image path and version 1.25; GET reviewed 2026-12-25 UTC)
- [Independent SpeedTestHelper inventory](https://www.macfreak.nl/macos-en-osx/schone-installatie-van-intel-imac-naar-apple-silicon-mac-mini/msg690180/) (Third party; historical optional helper; GET reviewed 2026-12-25 UTC)
- [Accenture announcement about Ookla](https://newsroom.accenture.com/news/2026/accenture-to-acquire-ookla-to-strengthen-network-intelligence-and-experience-with-data-and-ai-for-enterprises) (Third party; founded year and historical company relationship; GET reviewed 2026-12-25 UTC)
- [Ookla industry presentation hosted by ITU](https://www.itu.int/en/ITU-T/Workshops-and-Seminars/qos/20221017/Documents/Global%20Approaches%20to%20Regulatory%20Challenges.pdf) (Third party; Seattle headquarters; GET reviewed 2026-12-25 UTC)
