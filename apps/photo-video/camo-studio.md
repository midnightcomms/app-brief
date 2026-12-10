---
title: Camo Studio
slug: camo-studio
category: photo-video
summary: Desktop camera production app that turns connected cameras and phones into a processed virtual camera and microphone for calls, recording, and streaming.
vendor: Reincubate
website: https://camo.com/studio
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Reincubate's Camo Studio for Windows, including Microsoft Store ID 9PGM3QB3PDRD; direct MSI installs are a separate distribution channel.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9PGM3QB3PDRD?market=US&languages=en-US
  source_party: third-party
- name: macOS
  scope: Reincubate's native Camo Studio for macOS; an older sample provides the executable path, which should be reconfirmed for current builds.
  source: https://camo.com/support/camo/camo-overview
  source_party: first-party
indicators:
  binaries:
  - value: CamoStudio.exe
    role: Main Windows app executable observed in the Microsoft Store package and direct MSI distribution
    source: https://www.bleepingcomputer.com/forums/t/808124/something-running-at-start/
    source_party: third-party
  - value: CamoService.exe
    role: Optional service in the direct MSI package, not a required Microsoft Store app indicator
    source: https://addremoveprograms.com/application/camostudio/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\ReincubateLtd.CamoStudio_
    role: Microsoft Store package family; version and architecture vary
    source: https://www.bleepingcomputer.com/forums/t/808124/something-running-at-start/
    source_party: third-party
  - value: C:\Program Files (x86)\Camo Studio\
    role: Direct MSI installation directory, separate from the Store package
    source: https://addremoveprograms.com/files/app/camostudio/
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Camo Studio
      role: Main app executable observed in an older product-specific sandbox analysis
      source: https://www.joesandbox.com/analysis/360961/0/pdf?download=1#page=11
      source_party: third-party
    paths:
    - value: /Applications/Camo Studio.app/Contents/MacOS/Camo Studio
      role: Native macOS app executable path corroborated by a sandbox sample and user report
      source: https://www.joesandbox.com/analysis/360961/0/pdf?download=1#page=11
      source_party: third-party
recent_research: []
---

# Camo Studio

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Camo%20Studio). Exact Camo Studio CPE search returned zero candidates on 2026-12-10. Same-name NVD CVE keyword search also returned zero results; the absence of a match does not establish a zero-vulnerability product.

## Application brief

[Camo Studio](https://camo.com/studio) ingests a built-in webcam, external camera, DSLR or mirrorless camera, or the companion phone app, then produces adjusted video and audio for conferencing, live streaming, or local recording. Scenes, image adjustments, audio mixing, and a virtual camera let other apps consume its output. The [Microsoft Store catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9PGM3QB3PDRD?market=US&languages=en-US) identifies this exact Windows product ID, Reincubate publisher, desktop purpose, and optional Pro upgrade. A running desktop process does not prove that a camera is connected, recording is active, or a virtual camera is selected in another app.

## Operating system support

- **Windows:** [Reincubate's overview](https://camo.com/support/camo/camo-overview) supports current Windows 10 and later. The chart identity is Store ID **9PGM3QB3PDRD**. Reincubate also distributes a direct installer; its MSI path and service should not be mistaken for the Store package.
- **macOS:** The same [overview](https://camo.com/support/camo/camo-overview) supports current macOS 12.3 and later. The [setup guide](https://camo.com/support/camo/camo-getting-started) places the app in Applications and describes separately approved camera and audio extensions. These extensions are optional components and are not required to identify the main app.

## Endpoint footprint

A [Windows diagnostic log](https://www.bleepingcomputer.com/forums/t/808124/something-running-at-start/) records `C:\Program Files\WindowsApps\ReincubateLtd.CamoStudio_2.1.340.0_x64__9bq3v28c93p4r\CamoStudio.exe`. A second [diagnostic log](https://www.bleepingcomputer.com/forums/t/802848/long-time-infection-comes-right-back-with-a-clean-install/) observes version 2.1.260.0 under the same family. The version-independent Store prefix and `CamoStudio.exe` are the chart detection pair. A [direct MSI file inventory](https://addremoveprograms.com/files/app/camostudio/) separately observes `CamoStudio.exe` under `%ProgramFiles(x86)%\Camo Studio`, while its [installer analysis](https://addremoveprograms.com/application/camostudio/) lists `CamoService.exe` and driver installers. Those MSI helpers are context only for this Store chart record.

On macOS, Reincubate's [setup guide](https://camo.com/support/camo/camo-getting-started) requires `/Applications/Camo Studio.app`, and an older [sandbox report](https://www.joesandbox.com/analysis/360961/0/pdf?download=1#page=11) captures `/Applications/Camo Studio.app/Contents/MacOS/Camo Studio`. The sample dates to an earlier release; validate the current bundle and signature on a managed Mac. A [system inventory](https://www.macfreak.nl/macos-en-osx/macmini-wordt-veel-te-warm/msg630136/) also lists a Reincubate camera system extension, which should be assessed separately from the main process.

## Network telemetry

Reincubate's [privacy policy](https://camo.com/privacypolicy) says the app contacts remote services for release data, documentation or configuration, account and license checks, and error or usage reports. The same policy says camera video and audio processing remain on the user's devices. No stable hostname exclusive to Camo Studio was verified for an endpoint detection; generic `camo.com` or `reincubate.com` traffic is insufficient to prove installation. Attribute connections to the exact process and package, and assess paired phone traffic separately.

## Signing certificates

The Store identifies **Reincubate** as publisher. A [third-party sample record](https://threatinfo.net/files/CamoStudio.exe-8767f1f2d6ea23ad039990de4c1eae3a) reports a valid **REINCUBATE LIMITED** signer for one `CamoStudio.exe` hash, and an [MSI analysis](https://addremoveprograms.com/application/camostudio/) reports the same subject on its installer. Neither establishes the leaf certificate subject, serial, fingerprint, or trust state of every current Store package or Mac build. Inspect the installed app's signature before using signer rules.

## Company and iconography

[Reincubate's company account](https://camo.com/about) says Aidan Fitzpatrick founded the company in **London, United Kingdom, in 2008**. The [privacy policy](https://camo.com/privacypolicy) names Reincubate Ltd as the Camo software entity and Reincubate Software Ltd as the payments and license entity. The Store and product pages display the current Camo brand and camera-focused icon. Use that imagery for human recognition only; the package ID, executable path, and signature are stronger endpoint identifiers.

## Analyst notes

Correlate `CamoStudio.exe` with the Reincubate Store prefix for the ranked Windows product. The MSI distribution has a different installation path and may add a privileged service or compatibility add-on. Reincubate's [setup guide](https://camo.com/support/camo/camo-getting-started) says the Microsoft Store edition can install its add-on during or after onboarding, so the add-on's absence is not evidence that the Store app is absent. A generic webcam or Camo virtual camera can also persist independently of an open Studio window.

## TPRM intake considerations

**Potential risk.** Camera and microphone access, virtual devices, local recordings, and an optional elevated compatibility component can expose meeting content or expand the local attack surface if configured poorly. License and diagnostic flows have separate data handling from the locally processed media. The desktop app also depends on operating-system permissions and, where used, a paired mobile companion.

**Questions and evidence to request.** Identify approved recording and streaming uses, camera and microphone permission owners, local recording storage and retention, the selected Store or MSI channel, Pro licensing and account data, optional service and driver installation, update cadence, signer verification, security contact, privacy agreement, incident response, and rollback procedure. Confirm whether remote meeting platforms receive the resulting feed under their own terms.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:33:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No independent report in the six-month review window was verified as describing exploitation or malware abuse of this exact Camo Studio build. A single-sample [automated antivirus classification](https://threatinfo.net/files/CamoStudio.exe-8767f1f2d6ea23ad039990de4c1eae3a) was not treated as an incident report or a family-level malicious verdict; hash, signature, package origin, and other engines would need independent review.

## Sources

- [Exact Microsoft Store product metadata](https://displaycatalog.mp.microsoft.com/v7.0/products/9PGM3QB3PDRD?market=US&languages=en-US) (Third party)
- [Reincubate product and OS overview](https://camo.com/support/camo/camo-overview) (First party)
- [Reincubate setup and optional components](https://camo.com/support/camo/camo-getting-started) (First party)
- [Observed Store executable path](https://www.bleepingcomputer.com/forums/t/808124/something-running-at-start/) (Third party)
- [Direct installer contents and signing](https://addremoveprograms.com/application/camostudio/) (Third party)
- [macOS executable path observation](https://www.joesandbox.com/analysis/360961/0/pdf?download=1#page=11) (Third party)
- [Reincubate company history](https://camo.com/about) (First party)
- [Reincubate privacy and legal entities](https://camo.com/privacypolicy) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Camo%20Studio) (Third party)
