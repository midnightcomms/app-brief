---
title: 1Password
slug: onepassword
category: security
summary: Cross-platform encrypted credential vault with passkeys, browser integration, sharing, and enterprise identity controls.
vendor: AgileBits Inc. (1Password)
website: https://1password.com/
first_party_domains:
- 1password.community
updated: '2026-12-22'
updated_utc: '2026-12-22T20:14:11Z'
supported_os:
- name: Windows
  scope: 1Password 8 for Windows; Microsoft Store item 9NZWS5X28P0J maps to DC5C6510.2032887045529_2v019pwa6amcg. A distinct direct MSIX uses Agilebits.1Password; MSI is a separate channel.
  source: https://support.1password.com/system-requirements/
  source_party: first-party
- name: macOS
  scope: 1Password 8 native Mac app, separate from Windows Store package and Safari extension.
  source: https://support.1password.com/system-requirements/
  source_party: first-party
- name: Linux
  scope: 1Password 8 desktop packages for supported Linux distributions, separate from Windows Store package and CLI.
  source: https://support.1password.com/system-requirements/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: 1Password.exe
    role: Windows 1Password 8 MSIX main image; require observed package prefix and distinguish direct MSIX from exact Store channel
    source: https://www.1password.community/1password-at-home-31/windows-msixbundle-where-is-the-application-icon-23464
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Agilebits.1Password_
    role: Observed 1Password 8 MSIX package prefix; publisher also distributes this MSIX directly
    source: https://www.1password.community/1password-at-home-31/windows-msixbundle-where-is-the-application-icon-23464
    source_party: third-party
  - value: C:\Program Files\WindowsApps\DC5C6510.2032887045529_
    role: Microsoft catalog package identity for exact Store item 9NZWS5X28P0J, with 1Password.exe observed in that family by a Store user
    source: https://learn.microsoft.com/en-us/answers/questions/5679480/some-of-the-apps-installed-through-the-microsoft-s
    source_party: third-party
  domains:
  - value: 1password.com
    role: Publisher site and account platform, also reachable through browser without desktop installation
    detect: false
    source: https://1password.com/
    source_party: first-party
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: 1Password
      role: Main Mac desktop image in publisher's current management documentation
      source: https://support.1password.com/mobile-device-management/
      source_party: first-party
    paths:
    - value: /Applications/1Password.app/Contents/MacOS/1Password
      role: Publisher-documented Mac executable path; user-local app locations may differ
      source: https://support.1password.com/mobile-device-management/
      source_party: first-party
  Linux:
    processes:
    - value: 1password
      role: Main Linux desktop executable in a recent publisher-community autostart report
      source: https://www.1password.community/1password-at-home-31/linux-start-at-login-autostart-entry-omits-force-device-scale-factor-1-so-windows-scale-differently-at-login-26327
      source_party: third-party
    paths:
    - value: /opt/1Password/1password
      role: Observed Linux desktop executable in standard publisher package location
      source: https://www.1password.community/1password-at-home-31/linux-start-at-login-autostart-entry-omits-force-device-scale-factor-1-so-windows-scale-differently-at-login-26327
      source_party: third-party
recent_research:
- title: Update on a security incident involving 1Password's backend systems
  url: https://1password.com/blog/update-on-nov-2026-security-incident
  published_utc: '2026-11-25'
  scope_note: Employee GitHub account compromise reached source, CI/CD, and backend systems; 1Password says a subset of account records was copied but customer vaults and apps were unaffected.
- title: 1Password customer data stolen after employee GitHub account breach
  url: https://www.bleepingcomputer.com/news/security/1password-customer-data-stolen-after-employee-github-account-breach/
  published_utc: '2026-11-25'
  scope_note: Independent coverage of the November backend incident, not a Windows Store binary compromise.
---

# 1Password

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=1Password%208%20Windows). NVD has historical 1Password Windows CPEs but no exact current 1Password 8 Microsoft Store MSIX CPE was verified.

## Application brief

[1Password](https://1password.com/) manages encrypted passwords, passkeys, one-time codes, payment data, secure notes, and shared vaults. Desktop apps integrate with browser extensions and enterprise provisioning, SSO, and developer workflows. [Publisher system requirements](https://support.1password.com/system-requirements/) distinguish Windows, macOS, and Linux clients. The ranked [Windows Store item 9NZWS5X28P0J](https://apps.microsoft.com/detail/9nzws5x28p0j) is one distribution channel for 1Password 8. The [publisher's MSIX discussion](https://www.1password.community/1password-at-home-31/beta-release-new-msix-installer-for-1password-for-windows-21808/index2.html) confirms the Store rollout and a separate direct-download MSIX. Store browser visits and vault web use do not prove desktop installation.

## Operating system support

The [official requirements](https://support.1password.com/system-requirements/) specify 1Password 8 on macOS 12+, 64-bit Windows 10+ (Windows 10 20H1+ for MSIX), and supported Linux distributions with glibc 2.31+. Mobile and browser editions exist but are outside the ranked Windows desktop identity. The Mac and Linux paths below are separately sourced and should never be treated as Windows Store package paths.

## Endpoint footprint

A [1Password community report](https://www.1password.community/1password-at-home-31/windows-msixbundle-where-is-the-application-icon-23464) observes `C:\Program Files\WindowsApps\Agilebits.1Password_8.11.18.36_x64__amwd9z03whsfe\1Password.exe` for the direct MSIX channel. The [Microsoft catalog record for Store item 9NZWS5X28P0J](https://displaycatalog.mp.microsoft.com/v7.0/products/9NZWS5X28P0J?market=US&languages=en-US), reviewed 2026-12-22 UTC, identifies package family `DC5C6510.2032887045529_2v019pwa6amcg`; an independent [Store-install report](https://learn.microsoft.com/en-us/answers/questions/5679480/some-of-the-apps-installed-through-the-microsoft-s) observes `1Password.exe` under that same family at version 8.11.23.0. Generated Windows hunts use the process name and either product-specific package prefix; corroborate the family to distinguish the Store and direct MSIX channels. The [publisher's Mac management guide](https://support.1password.com/mobile-device-management/) identifies `/Applications/1Password.app/Contents/MacOS/1Password`; a recent [publisher-community Linux report](https://www.1password.community/1password-at-home-31/linux-start-at-login-autostart-entry-omits-force-device-scale-factor-1-so-windows-scale-differently-at-login-26327) identifies `/opt/1Password/1password`. Browser-support helpers, extensions, CLI, and older 1Password 7 installers have additional footprints and require separate baselines.

## Network telemetry

1Password clients contact account and sync services; the `1password.com` site is also used by ordinary browsers, so it is context only. The exact account region, tenant, endpoint, protocol, and client process must be verified on a reference installation. The [November 2026 incident disclosure](https://1password.com/blog/update-on-nov-2026-security-incident) concerns backend services, not an observed client-specific malicious destination. Do not infer vault compromise from a generic 1Password network hit.

## Signing certificates

The Store publisher **AgileBits Inc.** and [catalog package publisher identity](https://displaycatalog.mp.microsoft.com/v7.0/products/9NZWS5X28P0J?market=US&languages=en-US) `CN=B16D82CC-781C-4906-B406-E2CDC1C2EA83` do not identify the leaf certificate currently signing `1Password.exe`. A [2026 installed-package inventory](https://www.trojaner-board.de/218390-win-11-sicherheitscenter-erreichbar-andere-warnungen.html) labels a 1Password package as AgileBits Inc., but does not provide a certificate fingerprint or chain. Verify package identity and executable signature locally before signer-based policy. Mac and Linux signing or package verification are separate checks.

## Company and iconography

A [1Password corporate statement](https://1password.com/files/modern-slavery-transparency-statement.pdf) says **AgileBits Inc.** was established in **2005** and has its registered office in **Toronto, Canada**. This supports Canada as its origin and current parent identity. The [official product site](https://1password.com/) displays the keyhole and lock brand; similar symbols are common among password managers and are not presence evidence.

## Analyst notes

A guarded process hit can identify a client instance, but not whether a vault was unlocked, which account was used, or which credential was accessed. Pair it with package manifest, tenant configuration, extension state, sign-in records, and deployment channel. The November 2026 event is a vendor backend incident; [1Password says](https://1password.com/blog/update-on-nov-2026-security-incident) customer vault contents and apps were not affected. Avoid conflating incident communications with endpoint compromise.

## TPRM intake considerations

**Potential risk.** The service centralizes workforce secrets, passkeys, recovery material, shared vaults, and developer credentials. Browser extensions and desktop integration increase credential-handling surfaces. A [November 2026 GitHub and backend compromise](https://1password.com/blog/update-on-nov-2026-security-incident) exposed a subset of customer account metadata, including some invitation or recovery-link tokens; the vendor reports no vault-content exposure. This requires updated vendor incident evidence and phishing response even if no local client compromise is indicated.

**Questions and evidence to request.** Obtain the incident root-cause analysis, affected-customer notice status, CI/CD and credential-rotation evidence, third-party assessment, breach-notice terms, data residency and retention, vault encryption and key-custody design, SSO/SCIM recovery controls, phishing hardening, extension and developer integration permissions, package signing, supported update channels, and offboarding/export controls. Confirm the organization’s tenant and Store/MSIX deployment identity.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:42:49Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Update on a security incident involving 1Password's backend systems](https://1password.com/blog/update-on-nov-2026-security-incident) (First party, 2026-11-25). 1Password reports an employee GitHub account compromise, copied source and some customer account data, and backend code access; it says vault contents and apps were unaffected.
- [1Password customer data stolen after employee GitHub account breach](https://www.bleepingcomputer.com/news/security/1password-customer-data-stolen-after-employee-github-account-breach/) (Third party, 2026-11-25). Independent reporting of the same vendor incident; no independent finding about the Windows Store binary.

## Sources

- [1Password product site](https://1password.com/) (First party; function and iconography)
- [Windows Store item 9NZWS5X28P0J](https://apps.microsoft.com/detail/9nzws5x28p0j) (Third party; ranked identity)
- [Microsoft catalog package record for 9NZWS5X28P0J](https://displaycatalog.mp.microsoft.com/v7.0/products/9NZWS5X28P0J?market=US&languages=en-US) (Third-party platform record; exact Store ID, package family, package publisher identity; reviewed 2026-12-22 UTC)
- [Publisher Windows MSIX and Store rollout discussion](https://www.1password.community/1password-at-home-31/beta-release-new-msix-installer-for-1password-for-windows-21808/index2.html) (First party and user comments; channel distinction)
- [Publisher system requirements](https://support.1password.com/system-requirements/) (First party; Windows, Mac, Linux)
- [Observed Agilebits.1Password WindowsApps image](https://www.1password.community/1password-at-home-31/windows-msixbundle-where-is-the-application-icon-23464) (Third party user report)
- [Observed alternate Windows Store family and image](https://learn.microsoft.com/en-us/answers/questions/5679480/some-of-the-apps-installed-through-the-microsoft-s) (Third party user report)
- [Publisher Mac executable path](https://support.1password.com/mobile-device-management/) (First party)
- [Recent Linux executable path](https://www.1password.community/1password-at-home-31/linux-start-at-login-autostart-entry-omits-force-device-scale-factor-1-so-windows-scale-differently-at-login-26327) (Third party user report)
- [1Password corporate statement](https://1password.com/files/modern-slavery-transparency-statement.pdf) (First party; founded 2005, Canada)
- [November 2026 incident disclosure](https://1password.com/blog/update-on-nov-2026-security-incident) (First party; incident scope)
- [BleepingComputer incident report](https://www.bleepingcomputer.com/news/security/1password-customer-data-stolen-after-employee-github-account-breach/) (Third party)
- [Historical 1Password Windows CPE](https://nvd.nist.gov/products/cpe/detail/676001) (Third party; older scope)
