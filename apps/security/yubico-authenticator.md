---
title: Yubico Authenticator
slug: yubico-authenticator
category: security
summary: Desktop companion for YubiKeys that manages hardware-backed one-time passwords, passkeys, PIV credentials, and key settings.
vendor: Yubico AB
website: https://www.yubico.com/products/yubico-authenticator/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:32:17Z'
supported_os:
- name: macOS
  scope: Official Mac App Store product 1497506650; researched process image is from a 6.x-era user report and an independently observed 7.2.3 build, so current 7.5.x path needs tenant confirmation.
  source: https://docs.yubico.com/software/yubikey/tools/authenticator/auth-guide/ykauth-download.html
  source_party: first-party
- name: Windows
  scope: Microsoft Store item 9NFNG39387K0 is package YubicoAB.YubicoAuthenticator; the Store executable/path observation is from version 6.0.2 and needs current-version verification.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9NFNG39387K0?market=US&languages=en-US
  source_party: third-party
- name: Linux
  scope: Official Linux desktop direct-download build; no Linux executable path is asserted by this Mac-focused brief.
  source: https://docs.yubico.com/software/yubikey/tools/authenticator/auth-guide/ykauth-download.html
  source_party: first-party
indicators:
  binaries:
  - value: authenticator.exe
    role: Yubico Authenticator 6.0.2 Windows Store main image; guard with exact package-family prefix because this basename is shared
    source: https://www.processchecker.com/file/Authenticator.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\YubicoAB.YubicoAuthenticator_
    role: Version-independent prefix of the Store package containing observed authenticator.exe under its VFS tree
    source: https://www.processchecker.com/file/Authenticator.exe.html
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: Yubico Authenticator
      role: Main app image observed in a 6.x-era Yubico project report and an independent 7.2.3 Mac file inspection; require the full bundle image path.
      image_path_guard: /Applications/Yubico Authenticator.app/Contents/MacOS/Yubico Authenticator
      source: https://github.com/Yubico/yubioath-flutter/issues/764
      source_party: third-party
    - value: authenticator-helper
      role: Helper image reported for the 6.x Mac bundle; context only because architecture and version can change.
      source: https://github.com/Yubico/yubioath-flutter/issues/764
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Yubico Authenticator.app/Contents/MacOS/Yubico Authenticator
      role: Full main image in a 6.x user log, corroborated by an independent 7.2.3 Mach-O inspection; standard Applications install location.
      source: https://github.com/Yubico/yubioath-flutter/issues/764
      source_party: third-party
      detect: false
    - value: /Applications/Yubico Authenticator.app/Contents/Resources/helper-arm64/authenticator-helper
      role: Architecture-specific 6.x helper image; contextual, not a durable selector.
      source: https://github.com/Yubico/yubioath-flutter/issues/764
      source_party: third-party
      detect: false
recent_research: []
---

# Yubico Authenticator

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Yubico+Authenticator). The reviewed NVD keyword search for Yubico Authenticator returned no exact current application CPE. Similar names, distribution wrappers, and dependencies are excluded.

## Application brief

[Yubico Authenticator](https://www.yubico.com/products/yubico-authenticator/) is Yubico's companion client for USB and NFC YubiKeys. The [Mac App Store listing](https://apps.apple.com/us/app/yubico-authenticator/id1497506650) describes viewing and managing OATH one-time passwords, configuring passkeys/FIDO and PIV credentials, device PINs, firmware information, and key settings. Credentials can remain hardware backed on the YubiKey; the app also exposes administrative functions such as factory reset. A process hit alone says the client ran, not that a specific account or key was accessed.

## Operating system support

The [vendor download guide](https://docs.yubico.com/software/yubikey/tools/authenticator/auth-guide/ykauth-download.html) lists Windows, macOS, and Linux desktop editions. Its Mac App Store link resolves to exact product **1497506650**, which Apple classifies as Mac only. The Windows [Store item 9NFNG39387K0](https://displaycatalog.mp.microsoft.com/v7.0/products/9NFNG39387K0?market=US&languages=en-US) lists `YubicoAB.YubicoAuthenticator_pjam772p9bs2g`; the Store process observation below is historical. The Linux release channel still requires separate process and package review.

## Endpoint footprint

A [Yubico project issue with a user-supplied 6.x log](https://github.com/Yubico/yubioath-flutter/issues/764) records `/Applications/Yubico Authenticator.app/Contents/MacOS/Yubico Authenticator` as the main image and an architecture-specific `authenticator-helper` under the bundle's Resources directory. An [independent 7.2.3 Mach-O inspection](https://www.auul.pri.ee/wiki/Mac_OS_X_operatsioonis%C3%BCsteemi_kasutamine_f%C3%BC%C3%BCsilise_MacBook_Air_M4_arvutiga) corroborates the same main image name and path. The App Store currently lists 7.5.x, so validate the installed receipt, app version, bundle ID, and main image path before relying on this older observation. The helper path is context only because its architecture and packaging can vary. [Yubico's user guide](https://docs.yubico.com/software/yubikey/tools/authenticator/auth-guide/webdocs.pdf) names `~/Library/Containers/com.yubico.yubioath/Data/` as a sandboxed log-data area; it is not a live-installation indicator.

A [third-party file observation](https://www.processchecker.com/file/Authenticator.exe.html) records `authenticator.exe` under `C:\Program Files\WindowsApps\YubicoAB.YubicoAuthenticator_6.0.2.0_x64__pjam772p9bs2g\VFS\ProgramFilesX64\Yubico\Yubico Authenticator\`. Microsoft's [current catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9NFNG39387K0?market=US&languages=en-US) independently assigns the same package family to the ranked Windows item. The Windows detection requires the package-family prefix because `authenticator.exe` is shared by unrelated products. Version 6.0.2 is historical; compare the current Store package, installed image, and signature before concluding that a hit belongs to a newer Yubico build.

## Network telemetry

The [Mac App Store product description](https://apps.apple.com/us/app/yubico-authenticator/id1497506650) states that core key interaction needs no connectivity. Other account workflows, documentation links, platform updates, or telemetry may still produce traffic, but no stable app-exclusive remote hostname was verified. Correlate network events with the guarded process and user activity; a Yubico website visit does not prove this app is installed.

## Signing certificates

Apple lists **Yubico** as developer for exact Mac App Store ID 1497506650, and the [vendor guide](https://docs.yubico.com/software/yubikey/tools/authenticator/auth-guide/ykauth-download.html) links that Store listing. These establish publisher identity, not the current leaf signing certificate on an installed bundle. No certificate subject, issuer, serial, or fingerprint is asserted; collect a current App Store receipt and `codesign` details from a known-good managed Mac.

## Company and iconography

[Yubico's investor profile](https://investors.yubico.com/en/about-yubico/) says the company was founded in **2007 in Stockholm, Sweden** and now has regional headquarters in Stockholm, Silicon Valley, and Singapore. The [App Store artwork](https://apps.apple.com/us/app/yubico-authenticator/id1497506650) uses Yubico's security-key branding; its visual appearance is an orientation cue, not identity evidence.

## Analyst notes

The application can be legitimate on a managed endpoint yet have sensitive administrative capability over attached YubiKeys. Distinguish the 6.x-plus Flutter application from older `yubioath-desktop` binaries and from `ykman` CLI. On Windows, the `authenticator.exe` name alone is not unique; check the Store package-family path. Inspect installed app version, bundle receipt, code signature, and user session before interpreting a process hit or a key-management event.

## TPRM intake considerations

**Potential risk.** The client can display or change key-linked credentials and PIN/PIV configuration, and can reset key data. Mac input monitoring and screen recording permissions may be requested for specific features; the [installation guide](https://docs.yubico.com/software/yubikey/tools/authenticator/auth-guide/installation.html) describes those permissions. A lost, reset, or mismanaged key can disrupt access to protected systems.

**Questions and evidence to request.** Confirm the approved Mac App Store channel, supported YubiKey models and firmware, ownership of key enrollment and recovery, local permissions, credential backup policy, update and incident process, logging and privacy claims, administrative-function restrictions, and secure offboarding or key transfer. Capture a current signed bundle and receipt for the deployed version.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-25 through 2026-12-25 UTC; checked 2026-12-25T16:29:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware or security article was verified as specifically assessing this Mac App Store client. YubiKey firmware, WebAuthn library, and other authenticator advisories are separate product scopes.

## Sources

- [Yubico Authenticator download guide](https://docs.yubico.com/software/yubikey/tools/authenticator/auth-guide/ykauth-download.html) (First party; supported desktop OS and exact Mac App Store link; GET reviewed 2026-12-25 UTC)
- [Mac App Store ID 1497506650](https://apps.apple.com/us/app/yubico-authenticator/id1497506650) (Third-party platform; exact Mac product, capabilities, publisher and current version; GET reviewed 2026-12-25 UTC)
- [Yubico project issue with 6.x Mac image](https://github.com/Yubico/yubioath-flutter/issues/764) (Third-party user observation on first-party tracker; main and helper paths; GET reviewed 2026-12-25 UTC)
- [Independent 7.2.3 Mach-O inspection](https://www.auul.pri.ee/wiki/Mac_OS_X_operatsioonis%C3%BCsteemi_kasutamine_f%C3%BC%C3%BCsilise_MacBook_Air_M4_arvutiga) (Third party; later main-image corroboration; GET reviewed 2026-12-25 UTC)
- [Yubico investor company profile](https://investors.yubico.com/en/about-yubico/) (First party; founding and headquarters; GET reviewed 2026-12-25 UTC)
- [Yubico installation guide](https://docs.yubico.com/software/yubikey/tools/authenticator/auth-guide/installation.html) (First party; permissions and package channel; GET reviewed 2026-12-25 UTC)
- [Microsoft Store catalog for Windows item 9NFNG39387K0](https://displaycatalog.mp.microsoft.com/v7.0/products/9NFNG39387K0?market=US&languages=en-US) (Third party; exact Windows package identity; GET reviewed 2026-12-29 UTC)
- [Observed 6.0.2 Windows Store executable under the package VFS tree](https://www.processchecker.com/file/Authenticator.exe.html) (Third party; historical image and path; GET reviewed 2026-12-29 UTC)
