---
title: ASUS GlideX
slug: asus-glidex
category: remote-access
summary: ASUS cross-device screen sharing, file transfer, and remote access client.
vendor: ASUSTeK COMPUTER INC.
website: https://www.asus.com/content/glidex/
chart_aliases:
- source_type: windows
  source_id: 9PLH2SV1DVK5
  name: ASUS GlideX
  identity_source: https://www.microsoft.com/en-us/p/asus-glidex/9plh2sv1dvk5
  corroboration_source: https://www.processchecker.com/file/GlideX.exe.html
  scope_note: ASUS links this exact Store ID from its mobile listing. Historical endpoint samples pair GlideX.exe with the B9ECED6F.Glidex_ WindowsApps package; the separately installed GlideX services do not establish Store-app presence.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Windows
  scope: Windows 10 or 11 64-bit, version 1909 or later, for the reviewed Microsoft Store app; the endpoint selectors below are Store-package scoped.
  source: https://www.asus.com/us/support/faq/1050468/
  source_party: first-party
- name: macOS
  scope: ASUS offers a Mac client, but its local process and bundle path have not been verified for this card; only Extend and Unify Control are listed for Mac.
  source: https://www.asus.com/uk/content/glidex/
  source_party: first-party
indicators:
  binaries:
  - value: GlideX.exe
    role: Windows Store app executable observed in historical GlideX package versions 1.0.17.0 and 2.0.3.0; pair with the package path.
    source: https://www.processchecker.com/file/GlideX.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\B9ECED6F.Glidex_
    role: Version-independent prefix of observed Windows Store GlideX package paths; a process hit should resolve inside this package.
    source: https://www.processchecker.com/file/GlideX.exe.html
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /Applications/GlideX.app
      role: Application bundle location shown in ASUS's Mac DMG installation instructions; the inner executable remains unverified, so this is context only.
      source: https://www.asus.com/au/support/faq/1049559/
      source_party: first-party
      detect: false
recent_research:
- title: 'ASUS GlideX: What It Runs and Should You Remove It?'
  url: https://techonramen.com/asus-glidex/
  published_utc: '2026-10-25'
  scope_note: Independent single-device review of the separate GlideX Service Installer, residual firewall rules, and services; its device did not have the Store app installed during testing.
windows_process_path_guard: true
---

# ASUS GlideX

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ASUS+GlideX). The reviewed NVD search returned no exact current CPE for ASUS GlideX scoped to this windows package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[ASUS GlideX](https://www.asus.com/content/glidex/) links Windows PCs, Macs, and mobile devices for screen mirroring, extended displays, shared keyboard and mouse control, file and URL transfer, and mobile-camera use. ASUS also describes remote file access and remote desktop, so an enabled installation can expose business files or interactive control across devices. A mobile listing published by ASUS [links the exact Windows Store product `9PLH2SV1DVK5`](https://apps.apple.com/us/app/asus-glidex/id1574809969?platform=ipad). The Store client is distinct from a separately installed Windows companion service set; observing only those services does not prove that this app is installed.

## Operating system support

- **Windows:** ASUS specifies Windows 10/11 64-bit, version 1909 or later, excluding S mode. This card's process and path selectors refer to the Store client. [ASUS support requirements](https://www.asus.com/us/support/faq/1050468/) (First party).
- **macOS:** ASUS lists a Mac client, but limits its features to Extend and Unify Control. Its [installation guide](https://www.asus.com/au/support/faq/1049559/) directs users to drag `GlideX` into Applications, establishing `/Applications/GlideX.app` as an expected user-selected bundle location. The inner executable and bundle ID are not verified, so no Mac process selector is generated. [ASUS feature matrix](https://www.asus.com/uk/content/glidex/) (First party).
- **iOS and Android:** ASUS provides mobile companion clients. They are connection peers, outside this desktop endpoint profile. [ASUS product page](https://www.asus.com/content/glidex/) (First party).

## Endpoint footprint

A [third-party process inventory](https://www.processchecker.com/file/GlideX.exe.html) lists `GlideX.exe` under `C:\Program Files\WindowsApps\B9ECED6F.Glidex_1.0.17.0_x64__qmba6cd70vzyy\GlideX\` and under the same family at version 2.0.3.0. A later [endpoint package inventory](https://www.bleepingcomputer.com/forums/t/815962/possible-renpyinfo-stealer-april-incident-requesting-log-check/page-2) records `B9ECED6F.Glidex_4.1.3.0_x64__qmba6cd70vzyy`, showing that this Store family persisted into newer versions; it does not show the newer executable layout. The detector therefore pairs `GlideX.exe` with the version-independent package prefix and requires local package/signature confirmation.

An [independent device review](https://techonramen.com/asus-glidex/) found four `GlideX` background services from a separate **GlideX Service Installer** under `C:\Program Files\ASUS\GlideX` while the Store app was absent. It also observed service and firewall artifacts after uninstall. These paths and service names are **not Store-client presence selectors** and are excluded from generated indicators. Hunt those components as an independent inventory question.

The macOS GlideX client is a separate distribution. Its current bundle executable and installed path remain a research gap for this Windows Store package review.

## Network telemetry

ASUS documents Wi-Fi and wired device connections, account-based remote access, and file transfer. Its [support guide](https://www.asus.com/support/faq/1046840/) says remote access must be enabled on the PC, both sides sign in to the same ASUS account, and an activation email is required. No stable GlideX-only destination or port was verified for a domain rule. Examine connections owned by a verified GlideX process, the peer device, local versus internet route, account use, and transfer activity. A visit to `asus.com` by a browser is not evidence of app presence.

## Signing certificates

The historical [process inventory](https://www.processchecker.com/file/GlideX.exe.html) attributes the sampled Store executable to **ASUSTeK Computer INC.** as product vendor; this is **not** a validated Authenticode leaf subject. The [independent device review](https://techonramen.com/asus-glidex/) validated signatures on its separate GlideX services, not on the Store `GlideX.exe`. No current Store-client certificate serial, fingerprint, or signing chain was established. Confirm the installed EXE and package signatures locally before signer-based allow or deny rules.

## Company and iconography

[ASUS's history](https://www.asus.com/content/about_asus_history/) dates its establishment to **1989**; its [pressroom](https://press.asus.com/blog/asus-empowers-future-commitment-continuous-innovation) locates that founding in **Taipei, Taiwan**. The corporate entity is **ASUSTeK COMPUTER INC.** The [official GlideX page](https://www.asus.com/content/glidex/) and [Store listing](https://apps.microsoft.com/detail/9plh2sv1dvk5) show current GlideX naming and circular connection iconography. Treat the icon as visual context, not identity proof.

## Analyst notes

This is a dual-use remote access capability. Check whether the feature was enabled and used before drawing conclusions from installation. On an endpoint, verify `GlideX.exe` under the observed package family, package registration, signed publisher, user account, and version. Investigate companion services separately: they can survive absence of the Store client, and a service-only hit must not complete the chart identity.

## TPRM intake considerations

**Potential risk.** Remote desktop and remote file access can expose endpoint content and interactive sessions. File transfer, shared clipboard, phone camera, and screen mirroring can move sensitive data to mobile or unmanaged devices. Account takeover or permissive companion-service firewall rules may change the exposure.

**Questions and evidence to request.** Confirm the approved Store package and companion-service installer, device enrollment and pairing, authentication and account recovery, remote-access enablement, transfer audit events, network path and encryption, data retention, mobile-device controls, firewall rules, update ownership, signed publisher, vulnerability reporting, and offboarding. Test whether disabling or uninstalling the client removes remote-access capability and residual services on the managed hardware.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [ASUS GlideX: What It Runs and Should You Remove It?](https://techonramen.com/asus-glidex/) (2026-10-25, Third party): a single-device inspection of the **GlideX Service Installer** reported four services and residual inbound firewall rules. The author explicitly states that the Store app was not installed during the test. This is configuration and attack-surface research, not evidence of exploitation of GlideX or a finding that all ASUS systems expose the same listeners.

No six-month malware or exploit report was verified as specific to the Store GlideX client. ASUS router and Armoury Crate stories are outside this product scope.

## Sources

- [ASUS GlideX product and feature descriptions](https://www.asus.com/content/glidex/) (First party)
- [ASUS support, OS requirements and pairing](https://www.asus.com/us/support/faq/1050468/) (First party)
- [ASUS macOS DMG installation and Applications bundle](https://www.asus.com/au/support/faq/1049559/) (First party)
- [ASUS remote-access account and email activation](https://www.asus.com/support/faq/1046840/) (First party)
- [ASUS GlideX mobile listing linking exact Windows Store ID](https://apps.apple.com/us/app/asus-glidex/id1574809969?platform=ipad) (First-party app text on Apple platform)
- [Microsoft Store product `9PLH2SV1DVK5`](https://apps.microsoft.com/detail/9plh2sv1dvk5) (Store identity)
- [Observed GlideX Store executable paths](https://www.processchecker.com/file/GlideX.exe.html) (Third party; historical versions)
- [Later Store package family inventory](https://www.bleepingcomputer.com/forums/t/815962/possible-renpyinfo-stealer-april-incident-requesting-log-check/page-2) (Third party; package version only)
- [Independent companion-service and firewall review](https://techonramen.com/asus-glidex/) (Third party; separate installer, not Store-client observation)
- [ASUS company history](https://www.asus.com/content/about_asus_history/) and [Taipei founding](https://press.asus.com/blog/asus-empowers-future-commitment-continuous-innovation) (First party)
