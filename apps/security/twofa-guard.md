---
title: 2FAGuard
slug: twofa-guard
category: security
summary: Windows desktop authenticator that stores, protects, imports, and exports time-based one-time password secrets.
vendor: Timo Kössler
website: https://2faguard.app/
chart_aliases:
- source_type: windows
  source_id: 9P6HR4GSZJRM
  name: 2FAGuard
  identity_source: https://www.microsoft.com/de-de/p/2faguard/9p6hr4gszjrm
  corroboration_source: https://github.com/timokoessler/2FAGuard/blob/main/SECURITY.md
  scope_note: Exact Windows Store package TimoKssler.2FAGuard_d615dpb13503t; source Package.appxmanifest matches catalog identity and names 2FAGuard.exe. Direct installers and portable builds use different paths and signatures.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Exact Microsoft Store desktop package for Windows 10 build 18362 or later and Windows 11; direct and portable Windows builds are separate channels.
  source: https://github.com/timokoessler/2FAGuard/blob/main/Guard.Package/Package.appxmanifest
  source_party: first-party
indicators:
  binaries:
  - value: 2FAGuard.exe
    role: Main packaged classic-app executable declared by the exact first-party Store manifest; require matching package image path
    source: https://github.com/timokoessler/2FAGuard/blob/main/Guard.Package/Package.appxmanifest
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\TimoKssler.2FAGuard_*__d615dpb13503t\2FAGuard.exe
    role: Default Store image pattern from catalog family and first-party packaged executable relative path; version, architecture, and package volume may differ
    source: https://github.com/timokoessler/2FAGuard/blob/main/Guard.Package/Package.appxmanifest
    source_party: first-party
  - value: C:\Users\<user>\AppData\Local\2FAGuard
    role: Developer-documented classic-install data root, not established for the Store package; context only
    source: https://github.com/timokoessler/2FAGuard
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# 2FAGuard

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=2FAGuard). NVD search did not establish an exact CPE for the reviewed 2FAGuard product. Similar names and other editions are excluded.

## Application brief

[The developer's repository](https://github.com/timokoessler/2FAGuard) describes a local Windows authenticator for time-based one-time passwords. Users can scan or import token secrets, view changing codes, organize entries, export backups, and use Windows Hello to unlock a protected vault. The project says it encrypts stored keys and account metadata with AEGIS-256 and derives a key with Argon2id. Those are vendor claims to validate in a security intake, especially for recovery, backup handling, and export controls. Its [security policy](https://github.com/timokoessler/2FAGuard/blob/main/SECURITY.md) explicitly lists the exact Microsoft Store ID as an official distribution channel.

## Operating system support

The reviewed Store package targets **Windows desktop**. Its [first-party manifest](https://github.com/timokoessler/2FAGuard/blob/main/Guard.Package/Package.appxmanifest) sets `Windows.Desktop` minimum build 18362, matching Windows 10 version 1903 and later. The vendor also offers classic installer and portable Windows builds. No native macOS or Linux edition was established for this exact application.

## Endpoint footprint

The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P6HR4GSZJRM?market=DE&languages=en-US) identifies package family `TimoKssler.2FAGuard_d615dpb13503t` and publisher certificate name `CN=F9CCA312-A05F-45A0-B7A8-E28C9DA26188`. The [upstream packaged-app manifest](https://github.com/timokoessler/2FAGuard/blob/main/Guard.Package/Package.appxmanifest) has the same package identity name and publisher CN, targets Windows desktop, and declares `Executable="2FAGuard.exe"`. Combining its relative executable with Microsoft's [default MSIX package-volume rule](https://learn.microsoft.com/en-us/windows/msix/desktop/desktop-to-uwp-behind-the-scenes) yields the version-tolerant `C:\Program Files\WindowsApps\TimoKssler.2FAGuard_*__d615dpb13503t\2FAGuard.exe` selector. This is a manifest-grounded path synthesis, not a sampled installed image; verify real image path and Store package inventory, especially if the package was moved to another volume. The same manifest allows an optional startup task and registers the `otpauth` protocol. The developer's `AppData\Local\2FAGuard` data root applies to classic installation and is context only here.

## Network telemetry

The [manifest](https://github.com/timokoessler/2FAGuard/blob/main/Guard.Package/Package.appxmanifest) grants `internetClient`; Store delivery and product update traffic may occur, but locally generated TOTP codes do not require a dedicated product hostname. No fixed domain was verified as an exclusive Store presence indicator. Correlate any flow with exact package image, installed version, and the user's import, export, or update activity.

## Signing certificates

The Store package's [publisher subject](https://github.com/timokoessler/2FAGuard/blob/main/Guard.Package/Package.appxmanifest) is the opaque `CN=F9CCA312-A05F-45A0-B7A8-E28C9DA26188`, matching the [catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P6HR4GSZJRM?market=DE&languages=en-US). The developer's [security policy](https://github.com/timokoessler/2FAGuard/blob/main/SECURITY.md) says its separate direct releases use **Open Source Developer, Timo Kössler** certificates issued by Certum, and explicitly excludes the Microsoft Store app from that statement. Do not apply those direct-release leaf fingerprints to this Store image. Its current image leaf signer, issuer, expiry, and fingerprint remain unverified.

## Company and iconography

The [Store catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P6HR4GSZJRM?market=DE&languages=en-US), [repository](https://github.com/timokoessler/2FAGuard), and [security policy](https://github.com/timokoessler/2FAGuard/blob/main/SECURITY.md) identify the publisher as **Timo Kössler**, an individual developer. No incorporated company, company founding year, or verified country of origin was established. The source project was active by 2024, which is a project timeline rather than a company founding claim. The Store and project use shield and authenticator-themed branding; iconography is a visual cue only.

## Analyst notes

An installed authenticator is a sensitive credential-adjacent application, but a process hit does not reveal which accounts or OTP secrets it holds. Inspect Store package family, actual image path, user, version, startup setting, and approved backup/export activity. An arbitrary `2FAGuard.exe` in Downloads or a classic installer directory does not satisfy this Store presence rule.

## TPRM intake considerations

**Potential risk.** The vault can contain second-factor secrets for multiple accounts. Device compromise, unprotected backups, unrestricted export, or weak recovery controls can undermine MFA. Windows Hello protects access only according to its configured policy and does not replace backup governance.

**Questions and evidence to request.** Ask how vault encryption and key derivation are implemented and audited, how Windows Hello and fallback passwords interact, whether exports can be restricted and logged, and how backups are secured and recovered. Request threat model, dependency and update process, Store package provenance, vulnerability disclosure terms, incident contact, data-retention policy, and end-user offboarding procedure. Verify the deployed Store image signature independently.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:44:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month threat or malware report was established as specifically involving this exact 2FAGuard Store package. General MFA bypass, TOTP phishing, or similarly named authenticator reports are separate from a product-specific finding.

## Sources

- [Exact ranked Store listing](https://www.microsoft.com/de-de/p/2faguard/9p6hr4gszjrm) (Store platform; product ID and branding; reviewed 2026-12-28T16:43:21Z)
- [Exact Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9P6HR4GSZJRM?market=DE&languages=en-US) (Store platform; package family, publisher and desktop target; reviewed 2026-12-28T16:43:21Z)
- [Developer source and product description](https://github.com/timokoessler/2FAGuard) (First party; purpose, platform, encryption and classic-data caveat; reviewed 2026-12-28T16:43:21Z)
- [First-party packaged application manifest](https://github.com/timokoessler/2FAGuard/blob/main/Guard.Package/Package.appxmanifest) (First party; exact Store identity, executable, startup task and network capability; reviewed 2026-12-28T16:43:21Z)
- [Developer security and distribution policy](https://github.com/timokoessler/2FAGuard/blob/main/SECURITY.md) (First party; exact Store link and direct-release signing distinction; reviewed 2026-12-28T16:43:21Z)
- [Microsoft MSIX package-volume behavior](https://learn.microsoft.com/en-us/windows/msix/desktop/desktop-to-uwp-behind-the-scenes) (First-party platform guidance; default image root and scope caveat; reviewed 2026-12-28T16:43:21Z)
