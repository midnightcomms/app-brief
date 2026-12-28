---
title: Keeper Password Manager
slug: keeper-password-manager
category: password-managers
summary: Keeper encrypted credential and passkey vault client with autofill and account synchronization.
vendor: Keeper Security, Inc.
website: https://www.keepersecurity.com/windows-password-manager.html
chart_aliases:
- source_type: windows
  source_id: 9N040SRQ0S8C
  name: Keeper® Password Manager
  identity_source: https://www.microsoft.com/en-us/p/keeper-password-manager/9n040srq0s8c
  corroboration_source: https://www.keepersecurity.com/windows-password-manager.html
  scope_note: Exact Microsoft Store Keeper Password Manager desktop package, family KeeperSecurityInc.KeeperPasswordManager_kejf07qmg0jnm;
    direct Electron installers, browser extensions and macOS/Linux clients use other paths.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Exact Microsoft Store desktop package; other Windows distribution channels are excluded from its path
    detector.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9N040SRQ0S8C?market=US&languages=en-US
  source_party: third-party
- name: macOS
  scope: Publisher offers a separate desktop application; executable and package paths not reviewed here.
  source: https://www.keepersecurity.com/download.html
  source_party: first-party
- name: Linux
  scope: Publisher download page offers a separate Linux desktop build with stated runtime requirements; executable
    and package paths not reviewed here.
  source: https://www.keepersecurity.com/download.html
  source_party: first-party
indicators:
  binaries:
  - value: keeperpasswordmanager.exe
    role: Store package main image observed in Elastic’s product-scoped allowlist; require exact package image
      path
    source: https://raw.githubusercontent.com/elastic/protections-artifacts/main/behavior/rules/windows/credential_access_access_to_windows_passwords_vault_via_powershell.toml
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\KeeperSecurityInc.KeeperPasswordManager_*\app\keeperpasswordmanager.exe
    role: Store package executable image pattern observed in Elastic’s Windows credential-vault detection
    source: https://raw.githubusercontent.com/elastic/protections-artifacts/main/behavior/rules/windows/credential_access_access_to_windows_passwords_vault_via_powershell.toml
    source_party: third-party
  - value: C:\Program Files (x86)\WindowsApps\KeeperSecurityInc.KeeperPasswordManager_*\app\keeperpasswordmanager.exe
    role: Alternate x86 package-volume image pattern in the same Elastic product-scoped observation
    source: https://raw.githubusercontent.com/elastic/protections-artifacts/main/behavior/rules/windows/credential_access_access_to_windows_passwords_vault_via_powershell.toml
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Keeper Password Manager

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Keeper+Password+Manager). NVD search did not establish an exact CPE for the reviewed Keeper Password Manager product. Similar names and other editions are excluded.

## Application brief

[Keeper’s Windows product page](https://www.keepersecurity.com/windows-password-manager.html) describes a password manager for storing logins, passkeys, payment details and other private records, with desktop access and autofill. The publisher offers account synchronization and sharing across devices. The same page links the Microsoft Store channel, while the [download page](https://www.keepersecurity.com/download.html) lists separate Mac and Linux desktop builds. The reviewed selector is for the Store Windows package, not web vault use or a browser extension.

## Operating system support

Keeper documents **Windows, macOS and Linux** desktop availability. Only the exact Windows Store build has reviewed process and path indicators here. For macOS and Linux, package identity, executable, image path and signer remain unverified in this card and no detections are generated.

## Endpoint footprint

The [catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9N040SRQ0S8C?market=US&languages=en-US) identifies package family `KeeperSecurityInc.KeeperPasswordManager_kejf07qmg0jnm` and a Windows desktop package. An [Elastic detection rule](https://raw.githubusercontent.com/elastic/protections-artifacts/main/behavior/rules/windows/credential_access_access_to_windows_passwords_vault_via_powershell.toml) names `keeperpasswordmanager.exe` under `C:\Program Files\WindowsApps\KeeperSecurityInc.KeeperPasswordManager_*\app` and an alternate `(x86)` package volume; it also names a trusted `Keeper Security Inc.` code-signature subject. These third-party, product-scoped image observations are paired with the exact catalog identity. Version and volume can change; verify the installed package, process image and signer. A same-name Electron direct installer outside this family is not a Store hit.

The separately distributed macOS edition has no reviewed process and installed image path in this package-scoped brief.

## Network telemetry

Vault sign-in, synchronization, sharing, account recovery and policy traffic use Keeper services, but a generic Keeper hostname does not establish this local Store edition; a browser or mobile client can generate the same traffic. This card intentionally has no standalone network-domain detector. Correlate service access with the exact package image, signed-in user, tenant region, and approved vault activity.

## Signing certificates

The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9N040SRQ0S8C?market=US&languages=en-US) lists an opaque package publisher certificate name `CN=D850BDB3-9EE5-4268-B3AC-9B9BCBE8ED54`. The [Elastic rule](https://raw.githubusercontent.com/elastic/protections-artifacts/main/behavior/rules/windows/credential_access_access_to_windows_passwords_vault_via_powershell.toml) treats **Keeper Security Inc.** as a trusted process code-signature subject for its observed Store path. Neither source supplies a reviewed leaf issuer, serial, expiry, and SHA-256 fingerprint for the current package; validate those locally before using a certificate-specific exclusion.

## Company and iconography

[Keeper’s company article](https://www.keepersecurity.com/blog/2026/11/19/what-is-keeper-security/) says Keeper Security, Inc. was co-founded in **2011** by Darren Guccione and Craig Lurey; its [about page](https://www.keepersecurity.com/company/about/) lists Chicago, Illinois as global headquarters, supporting United States company origin. The [Store listing](https://www.microsoft.com/en-us/p/keeper-password-manager/9n040srq0s8c) uses Keeper’s shield/vault branding. A copied icon or title is weak identity evidence next to package family and signer.

## Analyst notes

The detected image is a presence lead; it does not show which vault items were opened, exported, autofilled, or shared. Compare installed package version, signer, login events, MFA policy, vault access logs, and outbound traffic. The opaque Store package certificate CN and human-readable executable signer subject are different fields and should not be conflated.

## TPRM intake considerations

**Potential risk.** The vault may hold privileged credentials, passkeys, notes, payment details and recovery material. Account compromise, weak sharing controls, or improper offboarding can expose many systems at once. Browser extensions, desktop apps and cloud services form separate attack and administration surfaces.

**Questions and evidence to request.** What encryption, key management, MFA, SSO, recovery and device-enrollment controls apply? Which vault items and sharing policies are allowed, and can administrators audit exports and access? Request data residency, subprocessors, incident notification, penetration-test summary, vulnerability process, retention/deletion, user offboarding, and the approved desktop distribution channel. Validate package and image signatures before rollout.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:23:49Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month story was established as a compromise of this exact Store package. Generic credential-theft reporting or attacks on other password managers do not identify this application build.

## Sources

- [Exact Store listing](https://www.microsoft.com/en-us/p/keeper-password-manager/9n040srq0s8c) (Store platform; ranked identity and icon; reviewed 2026-12-28T16:22:19Z)
- [Exact Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9N040SRQ0S8C?market=US&languages=en-US) (Store platform; package family, publisher and Windows desktop target; reviewed 2026-12-28T16:22:19Z)
- [Keeper Windows product page](https://www.keepersecurity.com/windows-password-manager.html) (First party; product purpose and Store channel; reviewed 2026-12-28T16:22:19Z)
- [Keeper download page](https://www.keepersecurity.com/download.html) (First party; macOS and Linux availability; reviewed 2026-12-28T16:22:19Z)
- [Elastic product-scoped image and signer observation](https://raw.githubusercontent.com/elastic/protections-artifacts/main/behavior/rules/windows/credential_access_access_to_windows_passwords_vault_via_powershell.toml) (Third party; Store image patterns and human-readable signer subject; reviewed 2026-12-28T16:22:19Z)
- [Keeper company article](https://www.keepersecurity.com/blog/2026/11/19/what-is-keeper-security/) (First party; 2011 co-founding; reviewed 2026-12-28T16:22:19Z)
- [Keeper about page](https://www.keepersecurity.com/company/about/) (First party; Chicago US headquarters; reviewed 2026-12-28T16:22:19Z)
