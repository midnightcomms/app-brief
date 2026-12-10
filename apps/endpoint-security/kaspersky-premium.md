---
title: Kaspersky Premium
slug: kaspersky-premium
category: endpoint-security
summary: Consumer security subscription with distinct Windows, macOS, and Linux endpoint applications and plan-dependent privacy features.
vendor: Kaspersky
website: https://www.kaspersky.com/premium
updated: '2026-12-10'
updated_utc: '2026-12-10T15:46:24Z'
supported_os:
- name: Windows
  scope: Kaspersky consumer Windows antivirus and security application under Premium; core executable overlaps Standard and Plus tiers.
  source: https://www.kaspersky.com/premium
  source_party: first-party
- name: macOS
  scope: Kaspersky consumer Mac protection installed through Premium; components and enabled features differ from Windows.
  source: https://www.kaspersky.com/premium
  source_party: first-party
- name: Linux
  scope: Kaspersky for Linux consumer 2.x under Premium; this is distinct from business Endpoint Security for Linux.
  source: https://www.kaspersky.com/linux-antivirus
  source_party: first-party
- name: Android
  scope: Separate mobile security application under the subscription.
  source: https://www.kaspersky.com/premium
  source_party: first-party
- name: iOS
  scope: Separate iOS application and feature set under the subscription.
  source: https://www.kaspersky.com/premium
  source_party: first-party
indicators:
  binaries:
  - value: avp.exe
    role: Windows consumer antivirus service observed in Kaspersky 21.26; the name also appears in business products, so use package and path context.
    source: https://analysepc.malekal.com/en/software/kaspersky/
    source_party: third-party
  paths:
  - value: 'C:\Program Files (x86)\Kaspersky Lab\Kaspersky 21.26\'
    role: Windows consumer 21.26 directory observed with avp.exe; later versions can use a different versioned directory.
    source: https://analysepc.malekal.com/en/software/kaspersky/
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  Linux:
    processes:
    - value: kfl
      role: Consumer Kaspersky for Linux executable documented in vendor SELinux guidance; distinguish from enterprise kesl.
      source: https://support.kaspersky.ru/help/Kaspersky/Linux2.0/en-US/284340.htm
      source_party: first-party
    paths:
    - value: /opt/kaspersky/kfl/libexec/kfl
      role: Vendor-documented Linux consumer engine path; versioned update copies may also exist under /var/opt.
      source: https://support.kaspersky.ru/help/Kaspersky/Linux2.0/en-US/284340.htm
      source_party: first-party
recent_research:
- title: AV-TEST home Windows evaluation — Kaspersky Premium 21.26
  url: https://www.av-test.org/en/antivirus/home-windows/manufacturer/kaspersky-lab/
  published_utc: '2026-10-01'
  scope_note: Independent 2026 Windows consumer product evaluation, not a vulnerability advisory.
---

# Kaspersky Premium

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kaspersky%20Premium). Premium is a cross-platform consumer subscription; no exact CPE was verified that covers its Windows, Mac and Linux applications together. Product-specific advisories must be scoped to the installed component.

## Application brief

[Kaspersky Premium](https://www.kaspersky.com/premium) is a consumer subscription that includes antivirus, phishing and network protection and plan-dependent VPN, identity, password and family features. It can install distinct apps on Windows, macOS, Linux, Android and iOS. [Kaspersky explains](https://www.kaspersky.com/blog/kaspersky-for-linux/54697/) that its consumer Linux protection is available under Standard, Plus and Premium; a Linux engine hit does not prove the Premium tier. [AV-TEST's 2026 cohort](https://www.av-test.org/en/antivirus/home-windows/) includes Premium 21.26 for Windows. Kaspersky Endpoint Security is a separate managed business product.

## Endpoint footprint

**Windows:** A [2026 endpoint inventory](https://analysepc.malekal.com/en/software/kaspersky/) records `avp.exe` under `C:\Program Files (x86)\Kaspersky Lab\Kaspersky 21.26\`. Kaspersky's [consumer command-line guide](https://support.kaspersky.com/help/Kaspersky/Win21.5/en-US/83989.htm) documents optional `avp.com` but that CLI is not itself a persistent service. Both names can occur in other Kaspersky editions; verify the installed consumer package, versioned path, signature and subscription status.

**Linux:** Kaspersky's [consumer 2.0 SELinux guidance](https://support.kaspersky.ru/help/Kaspersky/Linux2.0/en-US/284340.htm) identifies `kfl` at `/opt/kaspersky/kfl/libexec/kfl`, plus update-staged copies under `/var/opt/kaspersky/kfl/`. The [Linux product page](https://www.kaspersky.com/linux-antivirus) confirms Premium licensing for the consumer app. Do not confuse `kfl` with the business `kesl` agent.

**macOS:** The [Premium product page](https://www.kaspersky.com/premium) lists Mac support, but an exact current Mac process and path were not verified. Inspect the installed application bundle and local signing team before building a Mac presence rule.

## Operating system support

The [Premium page](https://www.kaspersky.com/premium) lists Windows, macOS, Linux, Android and iOS. The [Linux page](https://www.kaspersky.com/linux-antivirus) names supported distributions and notes feature differences. A subscription is not one binary replicated across all platforms.

## Network telemetry

The Premium feature set may contact update, cloud reputation, account, VPN, identity and password services. The [Linux product page](https://www.kaspersky.com/linux-antivirus) requires an account and Internet connectivity, and the [Windows application guide](https://support.kaspersky.com/help/Kaspersky/Win21.7/en-US/68825.htm) exposes per-process connection details. No fixed domain was verified as exclusive to the installed Premium antivirus component. Correlate network events with signed process path, package edition and feature state.

## Signing certificates

The [2026 Windows endpoint inventory](https://analysepc.malekal.com/software/kaspersky/) reports an observed signer **Kaspersky Labs GmbH** for its Kaspersky Antivirus sample. This is a signer-name lead for a Windows consumer build, not a certificate fingerprint or a signer assertion for Linux and Mac. Inspect the observed executable's chain, timestamp and file metadata before allowing it.

## Company and iconography

[Kaspersky's history](https://www.kaspersky.com/about) dates the company to **26 June 1997**; its [corporate material](https://media.kaspersky.com/en/business-security/take-10-minutes-insight-on-big-decisions-for-small-businesses.PDF) places its origin in **Moscow, Russia**. The official Premium page shows the current lowercase Kaspersky wordmark and green shield styling. Contracting and signing entities may differ by region. For U.S. deployment review, the [U.S. Commerce Bureau of Industry and Security](https://www.bis.gov/press-release/commerce-department-prohibits-russian-kaspersky-software-u.s.-customers) describes its prohibition on Kaspersky security product and update provision to U.S. persons; verify the current legal position for the relevant entity and geography.

## Analyst notes

`avp.exe` is shared with other Kaspersky products and a versioned path can change after an upgrade. `kfl` is a more specific Linux consumer identifier, but package identity and entitlement should still be checked. Distinguish installed protection from account activity and the enabled VPN, identity and password modules.

## TPRM intake considerations

**Potential risk:** privileged file and network inspection, cloud sample/reputation submissions, family-account administration, optional VPN and identity data flows, and jurisdiction-specific procurement restrictions. **Intake evidence:** request contracting entity and region, supported package versions by OS, update continuity, sample-submission choices, data residence and retention, subprocessors, MFA and account roles, remote support access, incident notification, exception policy, coexistence with corporate EDR, and uninstall/termination handling. For U.S. persons, review the [BIS final determination](https://www.bis.gov/kaspersky) as a procurement gate.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:46:24Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [AV-TEST home Windows evaluation — Kaspersky Premium 21.26](https://www.av-test.org/en/antivirus/home-windows/manufacturer/kaspersky-lab/) — October 2026; independent efficacy test, not an exploit report.

## Sources

- [Premium product and platform scope](https://www.kaspersky.com/premium) (First Party)
- [Kaspersky for Linux consumer product](https://www.kaspersky.com/linux-antivirus) (First Party)
- [Kaspersky for Linux 2.0 executable path](https://support.kaspersky.ru/help/Kaspersky/Linux2.0/en-US/284340.htm) (First Party)
- [Windows 21.26 endpoint process and signer observation](https://analysepc.malekal.com/en/software/kaspersky/) (Third Party)
- [Kaspersky company history](https://www.kaspersky.com/about) (First Party)
- [U.S. BIS Kaspersky determination](https://www.bis.gov/kaspersky) (Third Party, regulator)
