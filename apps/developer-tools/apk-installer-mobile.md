---
title: App Installer (Mobile) - WinUI 3
slug: apk-installer-mobile
category: developer-tools
summary: Windows desktop utility for inspecting and installing Android APK and split-package files on a connected device or Windows Subsystem for Android.
vendor: wherewhere / Paving-Base
website: https://github.com/Paving-Base/APK-Installer
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Microsoft Store item 9P2JFQ43FPPG, package 18184wherewhere.AndroidAppInstaller; Windows 10 build 17763 or later and Windows 11.
  source: https://raw.githubusercontent.com/Paving-Base/APK-Installer/main/README.en-US.md
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: APKInstaller.exe
    role: Store-packaged main image observed with the product-specific WindowsApps family; pair with the package path
    source: https://github.com/Paving-Base/APK-Installer/issues/335
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\18184wherewhere.AndroidAppInstaller_
    role: Version-independent prefix of an observed installed Store package containing APKInstaller.exe
    source: https://github.com/Paving-Base/APK-Installer/issues/335
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# App Installer (Mobile) - WinUI 3

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Paving-Base%20APK%20Installer). No exact CPE verified for Paving-Base APK Installer Microsoft Store item 9P2JFQ43FPPG; do not conflate Microsoft App Installer or other APK installers.

## Application brief

[Paving-Base's APK Installer](https://github.com/Paving-Base/APK-Installer) is a Windows front end for inspecting and installing Android APK and split-package files. It can communicate with Android devices or Windows Subsystem for Android through ADB; the [publisher's dependency list](https://raw.githubusercontent.com/Paving-Base/APK-Installer/main/README.en-US.md) includes Advanced Sharp ADB Client, AAPTForNet, Zeroconf, and archive parsing libraries. The publisher directly links [Microsoft Store item 9P2JFQ43FPPG](https://apps.microsoft.com/detail/9p2jfq43fppg) from that README. The [package manifest](https://github.com/Paving-Base/APK-Installer/blob/main/APKInstaller/APKInstaller/Package.appxmanifest) declares Windows desktop support, `.apk`, `.apks`, `.apkm`, and `.xapk` associations, the `apkinstaller` protocol, network capability, and `runFullTrust`. It is an installer for Android apps, not Microsoft's own Windows App Installer.

## Operating system support

The [publisher's requirements](https://raw.githubusercontent.com/Paving-Base/APK-Installer/main/README.en-US.md) specify Windows 10 build 17763 or newer on ARM64, x86, or x64. Windows 11 is also supported. The tool may control an Android device, but Android is its **target**, not a host OS for this charted desktop package. The publisher separately maintains UWP and Classic repositories; do not merge their binaries or package identities into this Store edition.

## Endpoint footprint

A [user issue in the publisher repository](https://github.com/Paving-Base/APK-Installer/issues/335) records `C:\Program Files\WindowsApps\18184wherewhere.AndroidAppInstaller_0.1.25.0_x64__4v4sx105x6y4r\APKInstaller.exe` on Windows 11. The [current source manifest](https://github.com/Paving-Base/APK-Installer/blob/main/APKInstaller/APKInstaller/Package.appxmanifest) retains package identity `18184wherewhere.AndroidAppInstaller`, and the [publisher README](https://raw.githubusercontent.com/Paving-Base/APK-Installer/main/README.en-US.md) links the exact Store product. Generated searches require both `APKInstaller.exe` and that package prefix; this avoids generic APK installer programs and local development builds. The observed version is historical, so verify the current package family suffix, architecture, executable, and signature on a reference device.

## Network telemetry

The [manifest](https://github.com/Paving-Base/APK-Installer/blob/main/APKInstaller/APKInstaller/Package.appxmanifest) requests `internetClient`, and the [published modules](https://raw.githubusercontent.com/Paving-Base/APK-Installer/main/README.en-US.md) include Zeroconf, Downloader, and ADB support. These explain possible local device discovery, USB or network ADB, and package acquisition, but they do not prove a specific external hostname or port in the Store build. No domain is emitted as an installation indicator. Review process-bound network events, destination address, and user action before attributing traffic.

## Signing certificates

The [source manifest](https://github.com/Paving-Base/APK-Installer/blob/main/APKInstaller/APKInstaller/Package.appxmanifest) declares package publisher `CN=2C3A37C0-35FC-4839-B08C-751C1C1AFBF5` and display name `wherewhere`. This identifies the source package identity but is **not** a verified current leaf certificate or fingerprint for an installed Store file. The [README's historical test-package instructions](https://raw.githubusercontent.com/Paving-Base/APK-Installer/main/README.en-US.md) mention manually importing a certificate into a trusted root store; that applies to a separate sideloaded test bundle and should not be treated as a step for using the Store package. Obtain the installed MSIX and executable signatures before signer-based allowlisting.

## Company and iconography

The [Paving-Base developer organization](https://github.com/Paving-Base) describes itself as based in **China** and lists APK Installer among its projects. The maintainer [wherewhere](https://github.com/wherewhere) lists Wuhu, Anhui, China. No legal entity, incorporation date, or verified founding year was established; a repository creation date would not establish company founding. The [project logo](https://github.com/Paving-Base/APK-Installer/blob/main/logo.png) and Store icon are user-facing identifiers, not binary provenance evidence.

## Analyst notes

A guarded `APKInstaller.exe` hit establishes that this Windows app image ran from a plausible Store package path. It does **not** establish which APK was installed, whether a target device was connected, or whether a destination app is safe. Review the APK file path and hash, ADB target, package name, user context, and device-management policy. Distinguish the product's Store package from the developer's sideloaded test bundle and unrelated tools with the same generic name.

## TPRM intake considerations

**Potential risk.** The app can parse untrusted APK archives and, with an authorized ADB session, install code on a connected Android environment. Its file associations and `apkinstaller` protocol can expose it to untrusted file or link inputs. The source manifest grants full trust and network access on Windows. A separate development-bundle workflow describes installing a certificate into a machine trust store, which warrants explicit enterprise controls if anyone uses that channel.

**Questions and evidence to request.** Confirm approved use cases and target devices, Store versus sideloaded distribution, package manifest and leaf-signature baseline, APK origin and scanning policy, ADB pairing and authorization controls, LAN discovery behavior, update cadence, dependency review, vulnerability contact, logging of installed package names, and uninstall procedure. Check that teams cannot treat an Android APK's presence as approval to install it.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:48:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No verified product-specific security or malware research in the reviewed six-month window was tied to the exact Store package. General Android sideloading risk and Microsoft App Installer advisories should not be assigned to this product without affected-version evidence.

## Sources

- [Publisher repository and Store link](https://raw.githubusercontent.com/Paving-Base/APK-Installer/main/README.en-US.md) (First party; identity, requirements, modules, distribution)
- [Publisher package manifest](https://github.com/Paving-Base/APK-Installer/blob/main/APKInstaller/APKInstaller/Package.appxmanifest) (First party; package ID, capabilities, file types, publisher display)
- [Observed installed image and path](https://github.com/Paving-Base/APK-Installer/issues/335) (Third party; product-specific WindowsApps path and process)
- [Publisher organization](https://github.com/Paving-Base) (First party; developer location and project)
- [Maintainer profile](https://github.com/wherewhere) (First party; developer location)
- [NVD product CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Paving-Base%20APK%20Installer) (Third party; CPE review)
