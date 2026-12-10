---
title: Boom 3D
slug: boom-3d
category: multimedia
summary: System-wide audio equalizer and virtual surround enhancer for Windows and macOS.
vendor: Global Delight Technologies Private Limited
website: https://www.globaldelight.com/boom/
chart_aliases:
- source_type: windows
  source_id: 9PP81H1NCZS1
  name: 'Boom 3D: Audio Enhancer, Equalizer & Bass'
  identity_source: https://www.microsoft.com/et-ee/p/boom-3d-audio-enhancer-equalizer-bass/9pp81h1nczs1
  corroboration_source: https://www.globaldelight.com/boom/
  scope_note: Exact Global Delight Store identity is associated with independently observed Boom3D.exe under the versioned Boom3D WindowsApps package family.
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store ID 9PP81H1NCZS1; vendor installer and Steam editions use other locations and licensing channels.
  source: https://www.globaldelight.com/press/Boom3DPressKit.pdf
  source_party: first-party
- name: macOS
  scope: Mac App Store, vendor, and Steam editions exist; Mac process/path evidence below is from a Steam build, not the Windows chart identity.
  source: https://www.globaldelight.com/
  source_party: first-party
indicators:
  binaries:
  - value: Boom3D.exe
    role: Main Windows audio enhancer executable observed in the Microsoft Store package family
    source: https://processchecker.com/file/Boom3D.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\GlobalDelightTechnologies.Boom3D_
    role: Version-independent prefix of observed Windows Store Boom 3D packages
    source: https://forum.viry.cz/viewtopic.php?t=160622
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Boom 3D
      role: Main Mac executable observed in a Steam distribution; separate from Windows Store chart identity
      source: https://steamdb.info/patchnotes/16312203/
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Boom 3D.app/Contents/MacOS/Boom 3D
      role: Mac executable path observed in user diagnostics and Steam depot; current Mac App Store build not sampled
      source: https://forums.macg.co/threads/rapport-etrecheck.1365161/
      source_party: third-party
      detect: false
recent_research: []
---

# Boom 3D

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Boom%203D). Exact Boom 3D CPE and CVE keyword searches returned zero records on 2026-12-10. No Microsoft Store edition CPE was established. Adjacent audio drivers and libraries need separate product-scope review.

## Application brief

[Boom 3D](https://www.globaldelight.com/boom/) is Global Delight's system-wide audio enhancement application. It supplies an equalizer, virtual 3D surround processing, volume controls, presets, and a built-in music/radio experience. The Windows app can interact with the audio stack beyond a normal media player, so deployment may change the output device and driver or audio-component behavior. The [vendor's manual](https://d3jbf8nvvpx3fh.cloudfront.net/Boom3D-Web/manual/Boom3D-Win-Manual.pdf) distinguishes Microsoft Store, vendor website, and Steam channels; Store-purchased licenses apply to the Store edition. An observed `Boom3D.exe` proves the product ran, not that a particular effect was active.

## Operating system support

- **Windows:** The vendor's [press kit](https://www.globaldelight.com/press/Boom3DPressKit.pdf) and [manual](https://d3jbf8nvvpx3fh.cloudfront.net/Boom3D-Web/manual/Boom3D-Win-Manual.pdf) describe a Microsoft Store edition. The exact chart identity is **9PP81H1NCZS1**, independently connected to `Boom3D.exe` by [file.net](https://www.file.net/process/boom3d.exe.html). Vendor installer and Steam copies need separate path checks.
- **macOS:** The vendor [lists Boom 3D for Mac](https://www.globaldelight.com/) and a [Mac App Store edition](https://apps.apple.com/gb/app/boom3d-volume-booster-and-eq/id1233048948). Steam file listings and user diagnostics provide a Mac executable name, but the current Mac App Store package was not sampled here; its path is shown as context only.
- **Linux:** No official Boom 3D Linux desktop client is listed on the vendor's product platform page.

## Endpoint footprint

Multiple [processchecker file observations](https://processchecker.com/file/Boom3D.exe.html) place `Boom3D.exe` in `C:\Program Files\WindowsApps\GlobalDelightTechnologies.Boom3D_<version>_x64__b7pwcagxvespy\Boom3D\Boom3D.exe`. A separate [2026 FRST log](https://forum.viry.cz/viewtopic.php?t=160622) records version 2.0.1.0 in the same package family. The Windows hunt requires both the process name and stable Store package prefix; the nested subfolder and version can vary. [Vendor installer](https://pcwindows.tistory.com/594) and [Steam](https://processchecker.com/file/Boom3D.exe.html) installs have different directories and must not be inferred from the Store-path detection.

A [Mac Steam update manifest](https://steamdb.info/patchnotes/16312203/) names `Boom 3D.app/Contents/MacOS/Boom 3D`, and a separate [user diagnostic log](https://forums.macg.co/threads/rapport-etrecheck.1365161/) observes the bundle under `/Applications`. It is a useful Mac inventory lead but is excluded from generated hunts until the Mac App Store build and signer are checked.

## Network telemetry

Account registration, license restoration, app updates, online radio, support, and linked content can create network connections. The vendor's [privacy policy](https://www.globaldelight.com/boom/privacy-policy/) covers its web, Store, Steam, and Setapp channels. No stable destination exclusive to the Windows Store executable was verified, so no domain-only detector is generated. Correlate any connection with `Boom3D.exe`, the package prefix, user activity, and destination ownership.

## Signing certificates

The Store publisher is **Global Delight Technologies Private Limited**. A [third-party installer analysis](https://pcwindows.tistory.com/594) reports a vendor MSI digitally signed by **Global Delight Technologies Private Limited** through **Sectigo Public Code Signing CA EV R36**; this is a separate vendor-installer sample and is not a verified signature of the current Store `Boom3D.exe`. No current Store package leaf certificate fingerprint, serial, or validity period was established. Collect on-endpoint Authenticode before using a signer filter.

## Company and iconography

India's [Ministry of Corporate Affairs 2008 registration list](https://www.mca.gov.in/Ministry/pdf/llpreg_2008.pdf) records **Global Delight Technologies Private Limited** in **2008** under Karnataka registration, establishing **India** as company origin. The vendor [identifies founder Rohith Bhat](https://www.globaldelight.com/business/) and markets Mac and Windows audio software. Its [press kit](https://www.globaldelight.com/press/Boom3DPressKit.pdf) displays the orange/yellow Boom 3D symbol and wordmark; visual branding is not a package or signature check.

## Analyst notes

For chart ID 9PP81H1NCZS1, `Boom3D.exe` under `GlobalDelightTechnologies.Boom3D_` is a strong Store-presence lead. The binary name also exists in installer and Steam channels; the path guard prevents those from being silently attributed to the Store package. Check local package ID and signature before taking action. Audio processing, volume boosts, and virtual devices should be reviewed in the context of approved headset, accessibility, and communications workflows.

## TPRM intake considerations

**Potential risk.** A system-wide audio enhancer can alter output routing, install or use audio components, and affect call quality or accessibility. The integrated radio/player and account licensing can create external content and data flows. It is generally lower data sensitivity than a document editor, but audio-device permissions, patching, and startup persistence matter on managed endpoints.

**Questions and evidence to request.** Confirm approved distribution channel and license, necessity on corporate endpoints, audio driver/component inventory, software update owner, local administrator requirements, account and telemetry data, privacy policy and subprocessors, signing evidence for the deployed build, vulnerability response, removal procedure, and rollback behavior if sound fails after an update.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:22:23Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No report published within six months was verified as describing exploitation, malware abuse, or a security flaw in the exact Boom 3D Store application. Generic file-reputation pages and unsigned lookalikes do not establish a defect in the legitimate product.

## Sources

- [Vendor platform and product overview](https://www.globaldelight.com/) (First party)
- [Vendor Boom 3D press kit and Store distribution](https://www.globaldelight.com/press/Boom3DPressKit.pdf) (First party)
- [Vendor Windows user manual](https://d3jbf8nvvpx3fh.cloudfront.net/Boom3D-Web/manual/Boom3D-Win-Manual.pdf) (First party)
- [Exact Store ID tied to Boom3D.exe](https://www.file.net/process/boom3d.exe.html) (Third party)
- [Windows Store executable paths across versions](https://processchecker.com/file/Boom3D.exe.html) (Third party)
- [2026 Store package and process log](https://forum.viry.cz/viewtopic.php?t=160622) (Third party)
- [Vendor installer signing observation](https://pcwindows.tistory.com/594) (Third party; different channel)
- [Mac Steam executable bundle path](https://steamdb.info/patchnotes/16312203/) (Third party; different channel)
- [Mac installed-app process observation](https://forums.macg.co/threads/rapport-etrecheck.1365161/) (Third party)
- [Indian government company registration](https://www.mca.gov.in/Ministry/pdf/llpreg_2008.pdf) (Third party government record)
- [Vendor founder information](https://www.globaldelight.com/business/) (First party)
- [NVD exact product CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Boom%203D) (Third party; zero candidates at review)
