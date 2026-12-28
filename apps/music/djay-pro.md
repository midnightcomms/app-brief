---
title: djay Pro
slug: djay-pro
category: music
summary: Algoriddim DJ mixing app with local music libraries, supported streaming services, audio hardware, and optional Pro features.
vendor: Algoriddim GmbH
website: https://www.algoriddim.com/djay-pro-windows
chart_aliases:
- source_type: windows
  source_id: 9P9RB7ZF49XK
  name: djay Pro - DJ App & AI Mixer
  identity_source: https://www.microsoft.com/en-us/p/djay-pro-dj-app-ai-mixer/9p9rb7zf49xk
  corroboration_source: https://apps.microsoft.com/detail/9p9rb7zf49xk
  scope_note: Microsoft's live Windows.Desktop catalog maps this ID to 59BEBC1A.djay_e3tqh12mt5rj6. A product-specific October 2026 crash report names djayApp.exe and a module inside that package family; correlate the process with the package root and verify its current image path.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store product 9P9RB7ZF49XK and package family 59BEBC1A.djay_e3tqh12mt5rj6; process and package evidence reviewed below.
  source: https://apps.microsoft.com/detail/9p9rb7zf49xk
  source_party: first-party
- name: macOS
  scope: Algoriddim lists a Mac version of djay, but this review did not establish its executable or bundle path.
  source: https://www.algoriddim.com/jobs
  source_party: first-party
indicators:
  binaries:
  - value: djayApp.exe
    role: Faulting Windows app process named in a product-specific October 2026 crash report involving the reviewed Store package; pair with package root.
    source: https://community.algoriddim.com/t/instant-crash-on-playback-windows/43493
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\59BEBC1A.djay_
    role: Version-independent prefix of the reviewed Store package; crash report places an application module inside this root.
    source: https://community.algoriddim.com/t/instant-crash-on-playback-windows/43493
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# djay Pro

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=djay+Pro). NVD search did not establish an exact CPE for the reviewed djay Pro product. Similar names and other editions are excluded.

## Application brief

[djay Pro](https://help.algoriddim.com/user-manual/djay-pro-windows/getting-started/installation) is a DJ performance and music-mixing application for local tracks, compatible streaming-service libraries, mixers, controllers, and audio interfaces. Its Windows installation guide directs users to the Microsoft Store; the current Store listing is [product `9P9RB7ZF49XK`](https://apps.microsoft.com/detail/9p9rb7zf49xk). The vendor distinguishes a free feature set from optional Pro subscription features. The exact chart identity is the current Windows Store product, not every historical djay edition or an unrelated music player.

## Operating system support

Algoriddim [lists](https://www.algoriddim.com/jobs) **Windows** and **Mac** among supported desktop platforms. This card has reviewed endpoint indicators only for the Windows Store build. The Mac app requires its own process, bundle, and signing review before macOS detections can be added. Mobile and spatial-device versions are different installation scopes.

## Endpoint footprint

Microsoft's live [Windows.Desktop catalog](https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9P9RB7ZF49XK?market=US&locale=en-US&deviceFamily=Windows.Desktop) maps Store ID `9P9RB7ZF49XK` to package family `59BEBC1A.djay_e3tqh12mt5rj6`. In a [product-specific October 2026 crash report](https://community.algoriddim.com/t/instant-crash-on-playback-windows/43493), a user reports faulting application `djayApp.exe` version 5.6.9.0 and faulting `objc.dll` inside `C:\Program Files\WindowsApps\59BEBC1A.djay_...\`. The report associates the application process with this package but does not print the executable's full path. The detection pairs `djayApp.exe` with the version-independent package prefix; confirm the actual image path, package family, and version on a live endpoint. Older `djay Pro` packages had different families, so their paths must not be silently combined with this Store ID.

The separately distributed macOS edition has no reviewed process and installed image path in this package-scoped brief.

## Network telemetry

Local tracks can be mixed without a music-streaming session. [Vendor release notes](https://www.algoriddim.com/djay-pro-windows/releasenotes) describe integrations with streaming services, and purchases or account access can involve other providers. The reviewed sources do not establish a stable destination exclusive to this Windows client. A Spotify, Apple, or Microsoft connection by itself does not identify djay; correlate a network event with `djayApp.exe`, its exact package, user action, and provider account context.

## Signing certificates

The Microsoft Store publisher is Algoriddim, but no current `djayApp.exe` leaf signature subject, serial, fingerprint, or validated signer name was found in the reviewed sources. The package family is not cryptographic proof. Check the installed MSIX publisher and executable signature before using a signer condition.

## Company and iconography

Algoriddim's [company page](https://www.algoriddim.com/company/) states that it was founded in **2006**; its [jobs page](https://www.algoriddim.com/jobs) identifies **Munich, Germany** as the founding location. These company facts are distinct from the Windows product's release date. The [Store listing](https://apps.microsoft.com/detail/9p9rb7zf49xk) and [official product site](https://www.algoriddim.com/djay-pro-windows) provide current iconography and screenshots. A DJ deck icon is branding context, not a package indicator.

## Analyst notes

The October crash report is a historical observation of a particular version, not evidence that a current installation is defective. Versioned package paths can change; the current Microsoft catalog package family and installed image path should be checked together. A process event indicates app execution, not what music was played, whether a licensed stream was used, or whether external audio equipment was attached.

## TPRM intake considerations

**Potential risk.** Imported music can include untrusted metadata and media formats. Linked streaming accounts, subscription billing, personal music libraries, audio-device access, and AI-enabled features may add data flows beyond local mixing. Licensing and public-performance rights are business concerns separate from the software's technical security.

**Questions and evidence to request.** Confirm the approved use case, music-source and streaming providers, account and payment ownership, import and export of playlists or recordings, local library retention, app telemetry and AI processing, connected controller or driver support, update and vulnerability policy, and incident contact. Verify current package identity and signer on managed endpoints and define account and local-library offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:34:14Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware research published in the past six months was verified as specifically discussing this **Windows Store djay Pro package**. Performance or crash reports are technical troubleshooting, not a security finding.

## Sources

- [Microsoft Store product 9P9RB7ZF49XK and current iconography](https://apps.microsoft.com/detail/9p9rb7zf49xk) (First party)
- [Microsoft live Windows.Desktop catalog package-family mapping](https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9P9RB7ZF49XK?market=US&locale=en-US&deviceFamily=Windows.Desktop) (First party; reviewed 2026-12-28 UTC)
- [Algoriddim Windows installation guide](https://help.algoriddim.com/user-manual/djay-pro-windows/getting-started/installation) (First party)
- [Product-specific Windows crash report with process and package path](https://community.algoriddim.com/t/instant-crash-on-playback-windows/43493) (Third party, vendor-hosted community)
- [Algoriddim company founding year](https://www.algoriddim.com/company/) (First party)
- [Algoriddim Munich founding location and supported platforms](https://www.algoriddim.com/jobs) (First party)
- [djay Pro for Windows release notes](https://www.algoriddim.com/djay-pro-windows/releasenotes) (First party)
- [NVD exact-product CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Algoriddim%20djay) (Third party)
