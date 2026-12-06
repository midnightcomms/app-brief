---
title: Opera GX
slug: opera-gx
category: browsers
summary: Gaming-focused Chromium browser with resource controls, GX Mods, and integrated services.
vendor: Opera Limited
website: https://www.opera.com/gx/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:09Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://www.opera.com/download
  source_party: first-party
- name: macOS
  scope: Official desktop availability; a current native executable name remains unverified.
  source: https://www.opera.com/download
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.opera.opera-gx
  source_party: third-party
- name: Android
  scope: Official platform availability; endpoint indicators for this OS were not reviewed here.
  source: https://www.opera.com/download
  source_party: first-party
- name: iOS
  scope: Official platform availability; endpoint indicators for this OS were not reviewed here.
  source: https://www.opera.com/download
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: opera-gx
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.opera.opera-gx/blob/master/com.opera.opera-gx.yaml
      source_party: third-party
    paths:
    - value: /app/opera-gx/opera-gx
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.opera.opera-gx/blob/master/com.opera.opera-gx.yaml
      source_party: third-party
    - source_party: third-party
      value: /app/bin/opera-gx
      detect: false
      source: https://github.com/flathub/com.opera.opera-gx/blob/master/opera.sh
      role: Shell policy-import and cobalt-launch wrapper, not the native browser image.
    - value: ~/.var/app/com.opera.opera-gx/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: Opera
      role: Generic native executable name in an older Opera GX bundle metadata sample; context only
      source: https://doesitarm.com/app/opera-web-browser
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Opera GX.app
      role: Current Homebrew cask Mac app bundle location; native image path not established
      source: https://formulae.brew.sh/cask/opera-gx
      source_party: third-party
      detect: false
recent_research:
- title: 'One trigram at a time: XSLeak via Universal CSS Injection and DoS in Opera (GX)'
  url: https://zhero-web-sec.github.io/research-and-things/one-trigram-at-a-time-xsleak-via-universal-css-injection-and-dos-in-opera-%28gx%29
  published_utc: '2026-07-03'
  scope_note: Third-party original research on forced GX Mod installation and CSS-based cross-site
    data leakage. Opera says the issue was fixed in GX 130.0.5847.89; no product CVE was verified.
- title: 'Security fix: Addressing a GX mods vulnerability'
  url: https://blogs.opera.com/security/2026/07/security-fix-gx-mods-vulnerability/
  published_utc: '2026-07-03'
  scope_note: First-party confirmation of the GX Mods flaw and fixed version 130.0.5847.89; the
    reviewed Linux Flatpak 140.0.6074.48 is later.
- title: 'Update your browser: Security fix for Chrome zero-day CVE-2026-85046'
  url: https://blogs.opera.com/security/2026/09/update-your-browser-security-fix-for-chrome-zero-day-cve-2026-85046/
  published_utc: '2026-09-08'
  scope_note: Opera explicitly names Opera GX 135.0.5973.94 as a fixed browser release for an
    inherited Chromium V8 flaw. NVD records a Google Chrome CVE, not an Opera GX CPE.
- title: 'Update your browser: Security fix for Chrome zero-day CVE-2026-125350'
  url: https://blogs.opera.com/security/2026/11/update-your-browser-security-fix-for-chrome-zero-day-cve-2026-125350/
  published_utc: '2026-11-12'
  scope_note: Opera explicitly names Opera GX 139.0.6053.63 as a fixed browser release for an
    inherited Chromium XML flaw. NVD records a Google Chrome CVE, not an Opera GX CPE.
---

# Opera GX

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Opera+GX). No exact current NVD CPE was returned for the reviewed Opera GX product search; similar names and dependencies are excluded. No exact Opera GX NVD CPE was returned. Do not substitute the standard Opera browser family, Yokogawa GX recorders, or all Chromium CVEs. Two Chromium CVEs below have first-party Opera GX fixed-version confirmation.

## Application brief

Opera GX is Opera’s gaming-focused browser with CPU/RAM/network resource controls, browser customization through GX Mods, extension support, built-in social and streaming sidebars, and optional Opera services. The reviewed com.opera.opera-gx Linux Flatpak unpacks Opera’s vendor .deb version 140.0.6074.48, pins the archive hash, and renames its native browser image to /app/opera-gx/opera-gx. /app/bin/opera-gx is a shell wrapper that merges host enterprise-policy JSON files and execs the Chromium Flatpak cobalt launcher; it is not the browser image. Chromium renderer/GPU/utility child processes may share the browser executable and require command-line/parent context, not a separate generic helper name. [Official product](https://www.opera.com/gx/) (First party); [exact Flathub listing](https://flathub.org/apps/com.opera.opera-gx) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://www.opera.com/download) (first-party).
- **macOS:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://www.opera.com/download) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.opera.opera-gx) (third-party).
- **Android:** Official platform availability; endpoint indicators for this OS were not reviewed here. [Source](https://www.opera.com/download) (first-party).
- **iOS:** Official platform availability; endpoint indicators for this OS were not reviewed here. [Source](https://www.opera.com/download) (first-party).

## Endpoint footprint

Opera [offers Opera GX for macOS](https://www.opera.com/download) (first-party). The [Homebrew cask](https://formulae.brew.sh/cask/opera-gx) installs `Opera GX.app` under `/Applications`, while an [older bundle metadata sample](https://doesitarm.com/app/opera-web-browser) identifies bundle ID `com.operasoftware.OperaGX` and a generic `Opera` executable (third-party; reviewed 2026-12-06T21:22:09Z). A [macOS user report](https://www.reddit.com/r/OperaGX/comments/1p9uih0/opera_gx_showing_a_blank_screen_on_startup/) says a proposed `Opera GX` executable path did not exist on their build. Because a current product-scoped native executable is unverified, these names and the app bundle are context only; no Mac process rule is generated. Verify `CFBundleExecutable`, bundle ID, and the observed image on an installed current build.

The reviewed [Flatpak manifest](https://github.com/flathub/com.opera.opera-gx/blob/master/com.opera.opera-gx.yaml) declares `opera-gx` as its launch command. The Linux process inventory includes `opera-gx`, with executable path `/app/opera-gx/opera-gx`. The Flatpak per-app data and configuration root is `~/.var/app/com.opera.opera-gx/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The browser can connect to arbitrary sites selected by users and extensions, so ordinary destinations do not prove Opera GX infrastructure. Product-related flows can include Opera account or sync, browser and Chromium security updates, GX Store mods, optional VPN/proxy, browser sidebar integrations, and optional telemetry or advertising. Attribute connections using the native /app/opera-gx/opera-gx process, exact Flatpak ID, user profile, and feature settings. The manifest grants network, downloads access, smart-card and printing sockets, Secret Service/KWallet communication, and all devices; a visit to opera.com alone is not installation evidence.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Opera** [on the package listing](https://flathub.org/apps/com.opera.opera-gx) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Opera is a browser company founded in Oslo, Norway, in 1995. Opera Limited describes its Oslo headquarters and international operations; Opera GX is the gaming browser brand introduced in 2019. Its official site and exact Flathub listing show the red GX ring mark, distinct from the standard Opera browser icon. The Flathub package is com.opera.opera-gx, not com.opera.Opera; logos and publisher display names do not establish a binary-signing certificate. [History source](https://jobs.opera.com/locations/oslo) (First Party). [Flathub package and icon](https://flathub.org/apps/com.opera.opera-gx) (Third party).

## Analyst notes

Opera was founded in Oslo in 1995 and remains headquartered there; the current listed parent Opera Limited has a different legal domicile, so Norway denotes company origin, not every current corporate jurisdiction. Opera GX launched in 2019, while the top-level year describes the publisher. The reviewed Linux Flatpak pins 140.0.6074.48; Windows, macOS, and mobile builds use different executable paths. No verified signing certificate for this Linux Flatpak was established. NVD has no exact Opera GX CPE. Its keyword search returned an unrelated Yokogawa GX recorder CVE; do not assign that record. Two Chromium CVEs are included only because Opera explicitly names fixed Opera GX versions; NVD describes Google Chrome/V8/XML rather than Opera GX and does not supply GX CPE mapping. The July GX Mods flaw has no verified CVE in the reviewed NVD results. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review browser policy enforcement, extension and GX Mod approval, password/session data, sync or account use, optional VPN routing, third-party sidebar sign-ins, advertising and privacy terms, and incident response for browser zero-days. The Flatpak wrapper imports managed/recommended/enrollment policies from the host, so inspect effective policy after installation. The exact build bundles a separately sourced FFmpeg codec package and broad device/secret-store permissions. Opera disclosed a GX Mods auto-install and data-leak flaw fixed in 130.0.5847.89, and confirmed two later Chromium zero-day fixes in GX releases; validate the installed version and channel against those release notes.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Vendor-confirmed inherited-component CVEs: at least 2.** These NVD CVEs were published from 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:20:13Z. The publisher's linked release notes document fixes in this application, while NVD names the shared component rather than mapping the CVEs to this product. Verify the affected application and component versions before treating an installed build as vulnerable. This is a minimum observed list, not an exhaustive product CVE count.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-125350](https://nvd.nist.gov/vuln/detail/CVE-2026-125350) | 2026-11-10 | Chromium XML use-after-free reachable by crafted web content; Opera confirms Opera GX was updated in 139.0.6053.63. The reviewed Linux Flatpak 140.0.6074.48 is later. NVD describes Google Chrome, not a GX CPE. [Vendor confirmation](https://blogs.opera.com/security/2026/11/update-your-browser-security-fix-for-chrome-zero-day-cve-2026-125350/) | 8.8 (v3.1, HIGH) |
| [CVE-2026-85046](https://nvd.nist.gov/vuln/detail/CVE-2026-85046) | 2026-09-03 | Chromium V8 type confusion reachable by crafted web content; Opera confirms Opera GX was updated in 135.0.5973.94. The reviewed Linux Flatpak 140.0.6074.48 is later. NVD describes Google Chrome, not a GX CPE. [Vendor confirmation](https://blogs.opera.com/security/2026/09/update-your-browser-security-fix-for-chrome-zero-day-cve-2026-85046/) | 8.8 (v3.1, HIGH) |

## Threat intelligence and security research

- [One trigram at a time: XSLeak via Universal CSS Injection and DoS in Opera (GX)](https://zhero-web-sec.github.io/research-and-things/one-trigram-at-a-time-xsleak-via-universal-css-injection-and-dos-in-opera-%28gx%29) (2026-07-03 UTC): Third-party original research on forced GX Mod installation and CSS-based cross-site data leakage. Opera says the issue was fixed in GX 130.0.5847.89; no product CVE was verified.
- [Security fix: Addressing a GX mods vulnerability](https://blogs.opera.com/security/2026/07/security-fix-gx-mods-vulnerability/) (2026-07-03 UTC): First-party confirmation of the GX Mods flaw and fixed version 130.0.5847.89; the reviewed Linux Flatpak 140.0.6074.48 is later.
- [Update your browser: Security fix for Chrome zero-day CVE-2026-85046](https://blogs.opera.com/security/2026/09/update-your-browser-security-fix-for-chrome-zero-day-cve-2026-85046/) (2026-09-08 UTC): Opera explicitly names Opera GX 135.0.5973.94 as a fixed browser release for an inherited Chromium V8 flaw. NVD records a Google Chrome CVE, not an Opera GX CPE.
- [Update your browser: Security fix for Chrome zero-day CVE-2026-125350](https://blogs.opera.com/security/2026/11/update-your-browser-security-fix-for-chrome-zero-day-cve-2026-125350/) (2026-11-12 UTC): Opera explicitly names Opera GX 139.0.6053.63 as a fixed browser release for an inherited Chromium XML flaw. NVD records a Google Chrome CVE, not an Opera GX CPE.

## Sources

- [Opera GX Flathub package and icon](https://flathub.org/apps/com.opera.opera-gx) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.opera.opera-gx/blob/master/com.opera.opera-gx.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.opera.opera-gx/blob/master/com.opera.opera-gx.yaml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://www.opera.com/download) (First party)
- [Publisher or project history](https://jobs.opera.com/locations/oslo) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Opera+GX) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
